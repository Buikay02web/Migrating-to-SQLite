# Task Manager API – Migrating to SQLite

A RESTful Task Manager API built with Python and Flask, using Flask-SQLAlchemy and SQLite for database management.

## Project Overview

This project is a backend API designed to manage tasks and user records. It demonstrates how to build a Flask application, organize code into separate modules, connect to a relational database, and implement reusable response utilities and validation functions.

The project is part of my journey in learning backend development with Python and Flask.

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- SQLAlchemy
- SQLite
- Git and GitHub

## Project Structure

```text
task_manager_API/
│
├── database/
│   ├── __init__.py
│   └── database.py
│
├── models/
│   ├── __init__.py
│   └── user.py
│
├── utils/
│   ├── __init__.py
│   ├── response.py
│   └── validators.py
│
├── task_managerAPP.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Features and Components

### 1. Flask Application
The main application is configured in `task_managerAPP.py`.

### 2. Database Management
The `database/` directory contains the database initialization and configuration logic.

### 3. User Model
The `models/` directory contains the SQLAlchemy user model.

### 4. Response Utilities
The `utils/response.py` module provides reusable API response functions.

### 5. Validation Utilities
The `utils/validators.py` module contains reusable validation logic, including checking for duplicate field values.

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Visual Studio Code (recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/Buikay02web/Migrating-to-SQLite.git
```

### Step 2: Navigate into the Project

```bash
cd Migrating-to-SQLite
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python -m flask --app task_managerAPP --debug run
```

The application will normally be available at:

```text
http://127.0.0.1:5000
```

## Development

This project uses a modular structure to make the application easier to maintain, test, and expand.

Future improvements may include:

- Complete CRUD operations for tasks.
- User registration and authentication.
- Additional API endpoints.
- Improved error handling.
- Automated testing with pytest.
- API documentation.

## Version Control

This project is managed using Git and hosted on GitHub.

Repository: https://github.com/Buikay02web/Migrating-to-SQLite

## Author

**Okechukwu Goodluck Chibuike**

Python Developer | Aspiring Backend Developer

GitHub: https://github.com/Buikay02web

---

*Built as part of my practical journey into Python backend development.* 