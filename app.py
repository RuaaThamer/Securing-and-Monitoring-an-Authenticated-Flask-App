import asyncio
import json
import logging
import os
from datetime import datetime
from dotenv import load_dotenv
from flask import Flask, redirect, render_template, request, url_for, g
from auth0_server_python.auth_types import LogoutOptions
from auth import auth0

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('AUTH0_SECRET')

# Configure session for Auth0
app.config.update(
    SESSION_COOKIE_SECURE=False,  # Set to True in production with HTTPS
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE='Lax',
)

# -------------------------------------------------------------
# 1. Configure Standard JSON Logging for Azure Log Analytics
# -------------------------------------------------------------
logging.basicConfig(level=logging.INFO)

def log_event(event_name, details, level="info"):
    payload = {
        "event": event_name,
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "details": details
    }
    log_msg = json.dumps(payload)
    
    if level == "warning":
        app.logger.warning(log_msg)
    else:
        app.logger.info(log_msg)

# -------------------------------------------------------------
# 2. Routes
# -------------------------------------------------------------
@app.before_request
def store_request_response():
    """Make request/response available for Auth0 SDK"""
    g.store_options = {"request": request}

@app.route('/')
async def index():
    """Home page - shows login button or user profile"""
    user = await auth0.get_user(g.store_options)
    return render_template('index.html', user=user)

@app.route('/login')
async def login():
    """Redirect to Auth0 login"""
    authorization_url = await auth0.start_interactive_login({}, g.store_options)
    return redirect(authorization_url)

@app.route('/callback')
async def callback():
    """Handle Auth0 callback after login"""
    try:
        result = await auth0.complete_interactive_login(str(request.url), g.store_options)
        
        # Get user details for logging
        user = await auth0.get_user(g.store_options)
        
        # LOG EVENT 1: Every Successful Login
        if user:
            log_event(
                event_name="USER_LOGIN",
                details={
                    "user_id": user.get("sub") or user.get("user_id"),
                    "email": user.get("email")
                }
            )
            
        return redirect(url_for('index'))
    except Exception as e:
        return f"Authentication error: {str(e)}", 400

@app.route('/profile')
async def profile():
    """Protected route - shows user profile"""
    user = await auth0.get_user(g.store_options)
    
    if not user:
        return redirect(url_for('login'))
    
    return render_template('profile.html', user=user)

@app.route('/logout')
async def logout():
    """Logout and redirect to Auth0 logout"""
    options = LogoutOptions(return_to=url_for("index", _external=True))
    logout_url = await auth0.logout(options, g.store_options)
    return redirect(logout_url)

@app.route("/protected")
async def protected():
    user = await auth0.get_user(g.store_options)

    # LOG EVENT 2: Unauthorized Access Attempt
    if not user:
        log_event(
            event_name="UNAUTHORIZED_ACCESS_ATTEMPT",
            details={
                "route": "/protected",
                "status": "denied",
                "reason": "Unauthenticated user"
            },
            level="warning"
        )
        return redirect(url_for("login"))

    # LOG EVENT 3: Access to /protected route
    user_id = user.get("sub") or user.get("user_id")
    email = user.get("email")
    
    log_event(
        event_name="PROTECTED_ROUTE_ACCESS",
        details={
            "user_id": user_id,
            "email": email,
            "route": "/protected"
        }
    )

    return f"<h1>Protected Page</h1><p>Welcome, {email or user_id}!</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)