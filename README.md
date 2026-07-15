# Student Management System

A simple Student Management System built to practice backend and frontend development using FastAPI, Flask, PostgreSQL, SQLAlchemy and Docker.

## Technologies

- Python
- FastAPI (REST API)
- Flask (Frontend)
- Jinja2 Templates
- SQLAlchemy ORM
- PostgreSQL
- Docker & Docker Compose

## Features

- Create, list and delete classes
- Create, update and delete students
- Assign students to classes
- Form validation
- Responsive frontend
- Dockerized application

---

## Project Structure

```
.
├── backend
│   ├── app
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend
│   ├── app.py
│   ├── templates
│   ├── static
│   ├── Dockerfile
│   └── requirements.txt
│
├── docker-compose.yml
└── README.md
```

---

## Requirements

- Docker Desktop

That's all.

Python or PostgreSQL do **not** need to be installed locally.

---

## Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/student-management-system.git
```

Go to project folder

```bash
cd student-management-system
```

Build and start containers

```bash
docker compose up -d --build
```

---

## Access

Frontend

```
http://localhost:8080
```

Backend API

```
http://localhost:8000
```

Swagger Documentation

```
http://localhost:8000/docs
```

---

## Stop Containers

```bash
docker compose down
```

---

## Rebuild

If dependencies or Dockerfiles change

```bash
docker compose up -d --build
```

---

## Database

The application uses PostgreSQL running inside Docker.

Database credentials

```
Database : app_db
User     : app_user
Password : securepassword
```

---

## Useful Docker Commands

Running containers

```bash
docker compose ps
```

View logs

```bash
docker compose logs
```

View backend logs

```bash
docker compose logs web
```

View frontend logs

```bash
docker compose logs frontend
```

Stop containers

```bash
docker compose down
```

---

## API Endpoints

### Classes

```
GET     /classes
POST    /classes
DELETE  /classes/{id}
```

### Students

```
GET     /students
POST    /students
PUT     /students/{id}
DELETE  /students/{id}
```

---

## Learning Goals

This project was developed for learning purposes to practice

- REST APIs
- CRUD operations
- SQLAlchemy ORM
- Docker
- Docker Compose
- Flask Templates
- FastAPI
- PostgreSQL