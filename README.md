
# Flask Auth0 Authentication App

## Project Overview

This project is a Flask-based web application that integrates Auth0 for secure user authentication and authorization. Users can log in, view their profile information, access protected resources, and securely log out of the application.

The project demonstrates how to implement OAuth-based authentication using Auth0 as an Identity Provider (IdP) while Flask serves as the Service Provider (SP).

---

## Authentication Concepts

### Identity Provider (IdP)

Auth0 acts as the Identity Provider responsible for:

* Authenticating users
* Managing credentials securely
* Issuing authentication tokens

### Service Provider (SP)

This Flask application serves as the Service Provider by:

* Requesting authentication from Auth0
* Receiving authentication tokens
* Restricting access to protected resources

---

## Technologies Used

* Python
* Flask
* Auth0
* HTML/CSS
* python-dotenv

---

## Features

* Secure user authentication through Auth0
* User profile display after successful login
* Session-based authentication management
* Protected routes requiring authentication
* Automatic redirection for unauthorized users
* Secure logout and session cleanup

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/RuaaThamer/CST8919-Lab-1-Auth0-Python-Web-App-Integration
cd auth0-flask-app
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**macOS/Linux**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Auth0

1. Log in to your Auth0 Dashboard.
2. Create a **Regular Web Application**.
3. Configure the following settings:

| Setting               | Value                            |
| --------------------- | -------------------------------- |
| Allowed Callback URLs | `http://localhost:5000/callback` |
| Allowed Logout URLs   | `http://localhost:5000`          |
| Allowed Web Origins   | `http://localhost:5000`          |

### 5. Set Environment Variables

Create a `.env` file in the project root directory:

```env
AUTH0_DOMAIN=your-domain.auth0.com
AUTH0_CLIENT_ID=your-client-id
AUTH0_CLIENT_SECRET=your-client-secret
AUTH0_SECRET=supersecretkey123
AUTH0_REDIRECT_URI=http://localhost:5000/callback
```

### 6. Run the Application

Start the Flask server:

```bash
python app.py
```

Open your browser and navigate to:

```text
http://localhost:5000
```

---

## Protected Route

The `/protected` route is accessible only to authenticated users.

### Behavior

* Authenticated users are granted access.
* Unauthenticated users are redirected to the login page.

### Example Implementation

```python
@app.route("/protected")
async def protected():
    user = await auth0.get_user()

    if not user:
        return redirect(url_for("login"))

    return "<h1>Protected Page</h1><p>You are logged in!</p>"
```

---

## How It Works

1. **User Clicks Login**

   * The user selects the login option within the Flask application.

2. **Redirect to Auth0**

   * The application redirects the user to Auth0 for authentication.

3. **User Authentication**

   * Auth0 validates the user's credentials.

4. **Callback Processing**

   * Auth0 redirects the user back to the Flask application with an authentication token.

5. **Access Granted**

   * The application establishes a user session and allows access to protected resources.

6. **Logout**

   * The session is cleared and the user is logged out securely.

---

## Demo Video

Watch the project walkthrough:

```text
https://youtu.be/PxN0Inrz-E0
```

---

## What I Learned

Through this project, I gained experience with:

* OAuth-based authentication workflows
* Identity Provider (IdP) vs. Service Provider (SP) architecture
* Integrating Auth0 with a Python Flask backend
* Protecting routes using session authentication
* Managing user session state securely
* Implementing secure login and logout functionality

---
