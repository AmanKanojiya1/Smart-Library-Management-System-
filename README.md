# Smart Library Management System

A complete full-stack library management system built with Django, Bootstrap 5, and SQLite.

## Features
- User registration, login, logout
- Role-based dashboards for Admin, Librarian, and Student
- Book CRUD management
- Issue and return workflow with due date tracking
- Automatic fine calculation for overdue books
- Online reservation and reservation queue
- Search, filters, and responsive UI
- Profile management and media upload

## Project Structure
- `smart_library/` - Django project settings and URLs
- `users/` - Custom user model, authentication, dashboards
- `books/` - Book management and search
- `transactions/` - Issue/return and fine models
- `reservations/` - Reservation system
- `templates/` - Django templates
- `static/` - Custom CSS and JS assets

## Setup Instructions

1. Create a Python virtual environment and activate it.

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Install dependencies.

```powershell
pip install -r requirements.txt
```

3. Apply migrations.

```powershell
python manage.py makemigrations
python manage.py migrate
```

4. Create a superuser.

```powershell
python manage.py createsuperuser
```

5. (Optional) Load sample data.

```powershell
python sample_data.py
```

6. Run the development server.

```powershell
python manage.py runserver
```

7. Open http://127.0.0.1:8000 in your browser.

## Notes
- Media files are served during development from `/media/`.
- Use the Django admin at `/admin/` for advanced management.
- If you plan to deploy, set `DEBUG = False` and secure `SECRET_KEY`.
