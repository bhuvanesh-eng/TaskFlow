# TaskFlow - Project and Task Management System

TaskFlow is a Django-based web application that helps users create projects, manage tasks, assign work, and track project progress.

## Features

- User Registration and Login
- User Authentication
- Personal Dashboard
- Create, Edit, and Delete Projects
- Create, Edit, and Delete Tasks
- Assign Tasks to Users
- Task Priority Management
- Task Status Tracking
- Task Due Dates
- Project Progress Monitoring
- Responsive User Interface

## Technologies Used

- Python
- Django
- HTML
- CSS
- JavaScript
- SQLite

## Installation and Setup

1. Clone the repository.
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `venv\Scripts\activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Set your Django secret key: `$env:DJANGO_SECRET_KEY="your-secret-key"`
6. Apply migrations: `python manage.py migrate`
7. Create an administrator: `python manage.py createsuperuser`
8. Start the server: `python manage.py runserver`
9. Open http://127.0.0.1:8000/

## Project Purpose

TaskFlow was developed as a Django Full-Stack internship project to demonstrate web development skills, database management, authentication, CRUD operations, and responsive UI design.

## Author

Developed as an internship project.
