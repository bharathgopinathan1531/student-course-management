Student Course Management System

Overview

A FastAPI-based backend application for managing students, courses, and enrollments.

Features

- Create, Read, Update, Delete Students
- Create, Read, Update, Delete Courses
- Enroll Students in Courses
- View Enrollments
- FastAPI Swagger Documentation

Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic

Project Structure

student-course-management/
├── app/
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   └── database.py
├── sql/
│   └── schema.sql

Installation

pip install fastapi uvicorn sqlalchemy pydantic

Run Application

uvicorn app.main:app --reload

API Documentation

http://127.0.0.1:8000/docs

Author

Bharath G