# Advanced Todo App using Flask

## 📝 Introduction

The **Advanced Todo App using Flask** is a full-featured web application built with the Flask framework. It allows users to register, log in, and manage their personal tasks in a simple yet powerful to-do list system. The app utilizes secure authentication, form validation, task tracking, and database integration to provide a smooth and efficient user experience.

---

## 🚀 Features

* 🧾 **User Registration and Login System**
  Users can create an account and securely log in to manage their tasks.

* 🔐 **Authentication & Authorization**
  Access control is implemented using Flask-Login to protect user data.

* 🧠 **Task Management**

  * Add new tasks
  * View all tasks
  * Update task status to "Working" or "Done"

* 🌐 **Blueprint Structure**
  Clean and modular structure using Flask Blueprints for better scalability.

* 💡 **Flash Messaging System**
  Instant feedback for user actions (e.g., login errors, task updates, etc.)

* 🖌️ **Responsive UI**
  Built using Bootstrap for a modern and responsive design.

* ✅ **Form Validation**
  Forms are securely validated using Flask-WTF with CSRF protection.

---

## 🧰 Technologies and Libraries Used

### 💻 **Backend**

* [Flask](https://flask.palletsprojects.com/) – Micro web framework
* [Flask-SQLAlchemy](https://flask-sqlalchemy.palletsprojects.com/) – ORM for database interactions
* [Flask-WTF](https://flask-wtf.readthedocs.io/) – Secure forms and CSRF protection
* [Flask-Login](https://flask-login.readthedocs.io/) – User session management
* [Werkzeug Security](https://werkzeug.palletsprojects.com/) – Password hashing and checking

### 🗄️ **Database**

* SQLite – Lightweight file-based database

### 🎨 **Frontend**

* [Bootstrap 5](https://getbootstrap.com/) – For responsive UI
* Jinja2 – Templating engine for rendering HTML pages

---

## 🔄 Application Workflow

1. **App Initialization**

   * Application instance is created using the Flask App Factory pattern.
   * Necessary configurations are applied (e.g., secret key, database URI).
   * Database and extensions (SQLAlchemy, CSRF, LoginManager) are initialized.

2. **Routing**

   * Routes are organized using Blueprints for modularity.
   * Separate routes for registration, login, logout, home (task page), and task update.

3. **User Registration**

   * Form validation is performed.
   * Password is hashed before storing.
   * User is redirected to the login page upon successful registration.

4. **Login and Authentication**

   * User credentials are validated.
   * Session is created using Flask-Login.

5. **Task Management**

   * Authenticated users can add new tasks.
   * Tasks are displayed in reverse chronological order.
   * Users can change task status by clicking status buttons.

6. **Logout**

   * Ends the user session and redirects to login.

---

## 📁 Project Structure (Simplified)

```
Advanced-Todo-App-Using-Flask/
│
├── app/
│   ├── __init__.py             # App Factory
│   ├── models/
│   │   └── models.py           # User and Task models
│   └── routes/
│       └── routes.py           # All application routes
│
├── static/
│   └── css/
│       └── style.css           # Custom styles
│
├── templates/
│   ├── base.html               # Base layout
│   ├── home.html               # Task dashboard
│   ├── login.html              # Login page
│   └── register.html           # Registration page
│
├── main.py                     # Entry point
└── README.md                   # Project documentation
```

---

## 📌 Notes

* Make sure Python and pip are installed on your machine.
* Install required packages via `pip install -r requirements.txt` (create this if needed).
* Run the app using `python main.py`.

