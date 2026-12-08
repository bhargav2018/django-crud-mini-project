# Django CRUD Mini Project

A simple Customer Management application built using Python and Django. This project demonstrates the four basic CRUD operations.

## Features

- Create new customer records
- View all registered customers
- Update existing customer details
- Delete customer records
- JavaScript confirmation before deleting a customer
- Form validation using Django ModelForm

## Technologies Used

- Python
- Django
- HTML
- JavaScript
- SQLite
- Git and GitHub

## Project Structure

```text
crudproject/
├── crudproject/
├── customers/
│   ├── migrations/
│   ├── templates/
│   │   └── customers/
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── manage.py
├── requirements.txt
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/bhargav2018/django-crud-mini-project.git
```

2. Navigate to the project folder:

```bash
cd django-crud-mini-project
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Apply database migrations:

```bash
python manage.py migrate
```

5. Start the development server:

```bash
python manage.py runserver
```

6. Open the application:

```text
http://127.0.0.1:8000/
```

## Learning Objectives

- Understanding Django MVT architecture
- Working with Django models and ORM
- Creating and validating forms
- Handling GET and POST requests
- Implementing CRUD operations
- Managing code using Git and GitHub

## Author

Bhargav