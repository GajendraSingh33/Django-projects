# Django Authentication Learning Project

A robust starting point for mastering user authentication in Django. This project demonstrates a complete implementation of user login, logout, and route protection mechanisms using Django's built-in authentication system, coupled with a modern Bootstrap 5 interface.

## 🚀 Features

-   **Secure Authentication**: Standard Django secure login implementation.
-   **Protected Routes**: The home page (`/`) is strictly for authenticated users. Anonymous users are automatically redirected to login.
-   **Modern UI**: A clean, responsive login page styled with **Bootstrap 5.3**.
-   **Error Feedback**: Clear error messages for invalid login attempts.
-   **User Session Management**: Persistent sessions with "Remember me" functionality (UI ready).
-   **Logout Capability**: Secure way to end user sessions.

## 🛠️ Tech Stack

-   **Backend**: Python, Django 5.x
-   **Frontend**: HTML5, Bootstrap 5.3, CSS
-   **Database**: SQLite (Default Django DB)

## 📂 Project Structure

```
userproject/
├── home/               # Main application logic
│   ├── views.py        # Login, Logout, and Index views
│   └── urls.py         # App-specific routes
├── templates/          # Global templates
│   ├── login.html      # Bootstrap styled login page
│   └── index.html      # Protected home page
├── static/             # Static files (CSS, JS, Images)
├── manage.py           # Django command-line utility
└── db.sqlite3          # Database file
```

## ⚡ Getting Started

Follow these steps to get the project running on your local machine.

### Prerequisites

-   Python 3.8 or higher installed.

### Installation

1.  **Clone the repository** (or navigate to the project folder):
    ```bash
    cd "Django projects/userproject"
    ```

2.  **Create a Virtual Environment** (Optional but recommended):
    ```bash
    # macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    
    # Windows
    python -m venv venv
    venv\Scripts\activate
    ```

3.  **Install Django**:
    ```bash
    pip install django
    ```

4.  **Apply Database Migrations**:
    ```bash
    python manage.py migrate
    ```

5.  **Run the Server**:
    ```bash
    python manage.py runserver
    ```

6.  **Access the Application**:
    Open your browser and go to `http://127.0.0.1:8000/`. You will be redirected to the login page.

## 👥 Usage & Test Credentials

The project comes with pre-configured users for testing purposes.

| Role | Username | Password |
|------|----------|----------|
| **Superuser** | `gajendra` | `gajendra` |
| **Test User** | `gajju` | `gajju!!!@@@` |

> **Note**: You can also create your own superuser by running:
> `python manage.py createsuperuser`

## 📝 Key Concepts Covered

-   `authenticate()`: Verifying user credentials.
-   `login()` / `logout()`: Managing user sessions.
-   `@login_required` / Manual checks: Protecting views from anonymous access.
-   `CSRF Protection`: Ensuring secure form submissions.
-   `Template Inheritance`: Using base layouts (implied).

---
*Happy Coding! 🚀*
