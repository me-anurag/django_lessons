1. Create Virtual Environment

Install Python.
Open project folder in terminal and run:

python -m venv env


Activate virtual environment:

env\Scripts\activate

2. Install Django
pip install django


Verify installation:

django-admin --version

3. Create Django Project
django-admin startproject project


Project files created:

settings.py

urls.py

wsgi.py

asgi.py

4. Create Django App
python manage.py startapp firstapp

5. Connect App to Project

Open settings.py and add your app:

INSTALLED_APPS = [
    ...
    'firstapp',
]

6. Configure Project URLs

Open project/urls.py and map URLs to views:

path('', home, name='home')

7. Create Models

Open models.py and create Note model with fields:

title

description

created_at

is_published

8. Apply Migrations
python manage.py makemigrations
python manage.py migrate

9. Create Views

Open views.py and create views:

home

about

login

images

saveDataView

deleteView

editView

10. Connect URLs to Views

Map each URL to its view function using path() and name attributes.

11. Create Templates Folder
templates/
 └── home/

12. Create Base Template

Create base.html with:

Bootstrap

Navbar

Footer

Content block

13. Use Template Inheritance

Extend base template:

{% extends "home/base.html" %}

14. Create Page Templates

home.html

index.html

about.html

login.html

images.html

15. Use Jinja Template Syntax

Use {{ }} for variables

Use {% %} for loops and conditions

16. Pass Data from View to Template

Fetch data using models

Send via context dictionary

Display with Jinja loops

17. Create Static Folder
static/
 ├── css/
 └── script/

18. Load Static Files

Use in templates:

{% load static %}


Link CSS and JS files.

19. Create Forms

Use <form> tag

Use POST method

Add CSRF token

20. Save Data to Database

Get form data using request.POST

Create model object

Save with .save()

21. Delete Data

Pass ID via URL

Fetch object by ID

Delete with .delete()

22. Use Django Messages

Show success messages

Show error messages

Display messages in template

23. Run Server
python manage.py runserver

24. Access Project in Browser

Home Page: http://127.0.0.1:8000/

Admin Panel: http://127.0.0.1:8000/admin/

Project Files

models.py — Model definitions

views.py — View logic

urls.py — URL routing

templates/ — HTML templates

static/ — CSS and JS files

manage.py — Django project management
