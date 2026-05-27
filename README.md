# Fitness Tracker App (Django)

A beginner-friendly fitness tracking web application built using Python and Django.  
The project allows users to track workouts, calories, fitness activities, and health-related information through a simple web interface.

This project is based on the freeCodeCamp tutorial:
https://www.freecodecamp.org/news/build-and-deploy-a-fitness-tracker-using-python-django-and-pythonanywhere/

---

# Features

- User-friendly Django web application
- Track fitness-related activities
- Django template-based frontend
- URL routing and view handling
- Static files and template rendering
- SQLite database integration
- Deployment using PythonAnywhere

---

# Tech Stack

- Python 3
- Django
- HTML/CSS
- SQLite
- PythonAnywhere

---

# Project Structure

```text
fitness-tracker/
│
├── manage.py
├── requirements.txt
├── db.sqlite3
│
├── fitness_tracker/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── tracker/
│   ├── migrations/
│   ├── templates/
│   │   └── tracker/
│   │       ├── home.html
│   │       └── dashboard.html
│   │
│   ├── static/
│   ├── views.py
│   ├── urls.py
│   ├── models.py
│   └── admin.py
```

---

# Installation

## 1. Clone Repository

```bash
git clone <repo-url>
cd fitness-tracker
```

---

## 2. Create Virtual Environment

### macOS/Linux

```bash
python3 -m venv fitness-venv
source fitness-venv/bin/activate
```

### Windows

```cmd
python -m venv fitness-venv
fitness-venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Database Migrations

```bash
python manage.py migrate
```

---

# Run Development Server

```bash
python manage.py runserver
```

Application will start on:

```text
http://127.0.0.1:8000
```

---

# Django Concepts Used

## URLs

Django routes incoming requests using:

```python
urlpatterns = [
    path('', views.home),
]
```

---

## Views

Views handle business logic and render templates.

Example:

```python
from django.shortcuts import render

def home(request):
    return render(request, 'tracker/home.html')
```

---

## Templates

Templates contain HTML frontend pages.

Location:

```text
tracker/templates/tracker/
```

---

## Static Files

CSS, JavaScript, and images are stored in:

```text
tracker/static/
```

---

# Common Beginner Mistakes

## Wrong Django Template Path

Incorrect:

```python
tracker.templates.tracker.urls
```

Correct:

```python
tracker.urls
```

---

## Wrong Django Module Import

Incorrect:

```python
django.templates.defaulttags
```

Correct:

```python
django.template.defaulttags
```

---

## Putting Python Files Inside templates/

Avoid placing:
- views.py
- urls.py
- models.py

inside:

```text
templates/
```

Templates should only contain HTML files.

---

# Deployment (PythonAnywhere)

The project can be deployed using PythonAnywhere.

General deployment steps:

1. Upload project
2. Create virtual environment
3. Install requirements
4. Configure WSGI
5. Run migrations
6. Configure static files
7. Reload web app

---

# Useful Commands

## Create Django App

```bash
python manage.py startapp tracker
```

---

## Create Migrations

```bash
python manage.py makemigrations
```

---

## Apply Migrations

```bash
python manage.py migrate
```

---

## Create Admin User

```bash
python manage.py createsuperuser
```

---

# Learning Outcomes

This project helps beginners understand:

- Django project structure
- URL routing
- Views and templates
- Static files
- Virtual environments
- Deployment workflow
- Debugging Django import errors
- Running production-ready Django apps

---

# References

- https://www.freecodecamp.org/
- https://docs.djangoproject.com/
- https://help.pythonanywhere.com/

---

# License

This project is for educational and learning purposes.
