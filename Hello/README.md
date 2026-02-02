# IceyDelights - Django Learning Project

Welcome to **IceyDelights**, a dynamic web application built with Django that serves as a comprehensive project for learning modern web development concepts. This project demonstrates a fully functional ice cream shop website featuring a responsive design, database integration, and a structured template system.

## 🚀 Project Overview

IceyDelights is an ice cream parlor website that allows users to explore various flavors, services, and special offerings. The project was built to master the core concepts of the Django framework, including MVT (Model-View-Template) architecture, ORM (Object-Relational Mapping), and static file management.

## 🛠️ Tech Stack

This project uses the following technologies:

- **Backend**: [Django](https://www.djangoproject.com/) (Python)
- **Frontend**: HTML5, CSS3 (Custom Variables & Flexbox), [Bootstrap 5](https://getbootstrap.com/)
- **Database**: SQLite (Default Django Configuration)
- **Design**: Custom "IceyDelights" Design System (Pink/Cream/Brown Palette)

## ✨ Key Features

- **Dynamic Routing**: URL handling for multiple pages (Home, About, Services, Contact).
- **Template Inheritance**: Efficient use of `base.html` for consistent Layouts (Navbar, Footer).
- **Database Models**: A `Contact` model to store user inquiries directly in the database.
- **Form Handling**: Integrated forms with CSRF protection to capture user data securely.
- **Responsive Design**: Mobile-friendly UI using Bootstrap grid and custom media queries.
- **Service Categories**: Dedicated pages for Kulfi, Softy, and Specials with rich UI cards.
- **Admin Interface**: Default Django Admin to manage contact form submissions.

## 📂 Project Structure

```bash
Hello/
├── db.sqlite3          # Database file
├── manage.py           # Django command-line utility
├── Hello/              # Project configuration directory
├── home/               # Main application app
│   ├── models.py       # database schema (Contact model)
│   ├── views.py        # Logic for handling requests
│   └── urls.py         # App-level routing
├── static/             # Static assets (CSS, Images)
└── templates/          # HTML Templates
    ├── base.html       # Base layout
    ├── index.html      # Home page
    ├── services.html   # Services landing page
    └── ...
```

## 🔧 How to Run Locally

1.  **Clone the repository** (if applicable):
    ```bash
    git clone https://github.com/GajendraSingh33/DataAnalysis-UIDAI.git
    cd "Django projects/Hello"
    ```

2.  **Install Dependencies**:
    Ensure you have Python installed. Install Django if you haven't already:
    ```bash
    pip install django
    ```

3.  **Run Migrations**:
    Apply database migrations to set up the SQLite database:
    ```bash
    python manage.py migrate
    ```

4.  **Start the Server**:
    Launch the development server:
    ```bash
    python manage.py runserver
    ```

5.  **Access the App**:
    Open your browser and navigate to `http://127.0.0.1:8000/`.

## 📝 Learning Outcomes

Through this project, the following Django concepts were mastered:
- **Project & App Creation**: initializing Django projects and apps.
- **URL Dispatching**: Mapping URLs to views.
- **Views & Responses**: Returning HTML templates and HTTP responses.
- **Models & Migrations**: Defining database schemas and applying changes.
- **Static Files**: Configuring and using CSS/Images in Django.
- **Template Tags**: Using `{% block %}`, `{% extends %}`, and `{% load static %}`.
- **Context Processors**: Passing data to templates.

## 👤 Author

**Gajendra Singh**
- [LinkedIn](https://www.linkedin.com/in/gajendrasingh33/)
- [GitHub](https://github.com/GajendraSingh33)

---
*Made with 🍦 and Django.*
