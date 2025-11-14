# Event Registration Backend System

A Django backend system for managing event registration. Supports user authentication, event creation, registration tracking, and admin management. Built with scalability and security in mind.

## Key Features
- User authentication with JWT
- Event creation, listing, and deletion
- Registration management (create, list, delete)
- Admin-only endpoints
- RESTful API design

## Tech Stack
- Python 3.x
- Django 4.x
- Django REST Framework
- SQLite (default) 
- JWT Authentication

## Installation

1. **Clone the repository**
git clone https://github.com/yourusername/repo-name.git

2. **Create a virtual environment**
python -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate

3. **Install dependencies**
pip install -r requirements.txt

4. **Run migrations**
python manage.py migrate

5. **Start the server**
python manage.py runserver

The API will be available at http://127.0.0.1:8000/

## Example API Usage

LIST EVENTS
![Postman API Response](images/postman_example.png)

#CREATE EVENTS (Admin only)
![Postman API Response](images/create_event.png)

REGISTER FOR EVENTS
![Postman API Response](images/Register_event.png)

Contact

Phone: +2347043876948

Email: theayoolajoseph@example.com
