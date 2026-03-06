# Task Manager Application

A full-stack **Task Management Application** built with **Django REST Framework (backend)** and **React (frontend)**.  
The application provides **JWT authentication, role-based access control, and full CRUD operations for tasks**.

---

# Features

## Backend (Django)
- JWT Authentication (Login / Register)
- Role-based access control (Admin / User)
- Complete CRUD operations for tasks
- API versioning (`/api/v1`)
- Error handling and validation
- Swagger & ReDoc API documentation
- Database migrations and models
- CORS support for frontend integration
- Redis caching support

## Frontend (React)
- Material UI modern design
- JWT token management with auto refresh
- Protected routes
- Role-based UI components
- Task dashboard with statistics
- Task CRUD operations
- Task filtering and search
- Responsive UI
- Real-time form validation

---

# Tech Stack

## Backend
- Python
- Django
- Django REST Framework
- JWT Authentication
- PostgreSQL (Production)
- SQLite (Development)
- Redis
- Swagger / ReDoc

## Frontend
- React
- React Router
- Material UI
- Axios
- Context API

---

# Project Structure


taskmanager/

backend/
config/
accounts/
tasks/
utils/
manage.py
requirements.txt

frontend/
public/
src/
components/
pages/
services/
context/
App.js
index.js

docker-compose.yml
.gitignore
README.md


---

# Installation

## 1 Clone Repository


git clone https://github.com/nitish1238/taskmanager.git

cd taskmanager


---

# Backend Setup


cd backend

python -m venv venv

venv\Scripts\activate # Windows

pip install -r requirements.txt

python manage.py migrate

python manage.py createsuperuser

python manage.py runserver


Backend runs on:


http://localhost:8000


---

# Frontend Setup


cd frontend

npm install

npm start


Frontend runs on:


http://localhost:3000


---

# API Documentation

Swagger UI


http://localhost:8000/swagger/


ReDoc


http://localhost:8000/redoc/


---

# Main API Endpoints

### Authentication

| Method | Endpoint | Description |
|------|------|------|
| POST | `/api/v1/auth/register/` | Register user |
| POST | `/api/v1/auth/login/` | Login |
| POST | `/api/v1/auth/refresh/` | Refresh token |
| GET | `/api/v1/auth/me/` | Current user |

### Tasks

| Method | Endpoint | Description |
|------|------|------|
| GET | `/api/v1/tasks/` | List tasks |
| POST | `/api/v1/tasks/` | Create task |
| GET | `/api/v1/tasks/{id}/` | Get task |
| PUT | `/api/v1/tasks/{id}/` | Update task |
| DELETE | `/api/v1/tasks/{id}/` | Delete task |

---

# Testing

Backend tests


python manage.py test


Frontend tests


npm test


---

# Deployment

### Docker


docker-compose up --build


### Production stack

- Nginx
- Gunicorn
- PostgreSQL
- Redis

---

# Security

- JWT token authentication
- Password hashing
- CSRF protection
- XSS protection
- CORS configuration
- Secure HTTP headers

---

# Contributing

1 Fork the repository  
2 Create a feature branch


git checkout -b feature/new-feature


3 Commit your changes


git commit -m "Add new feature"


4 Push your branch


git push origin feature/new-feature


5 Create a Pull Request

---

# License

MIT License

---

# Author

Nitish Kumar

GitHub:  
https://github.com/nitish1238

---

# Acknowledgments

- Django REST Framework
- React Community
- Material UI