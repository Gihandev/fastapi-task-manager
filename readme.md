# FastAPI Task Manager

![Python](https://img.shields.io/badge/Python-3.9+-blue?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green?style=for-the-badge&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15+-blue?style=for-the-badge&logo=postgresql&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

A backend **Task Management API** built with FastAPI for managing tasks efficiently.

This project demonstrates a fully functional REST API with CRUD operations, user authentication, and PostgreSQL integration. Perfect for beginners learning backend development with Python.


---

## 🚀 Features

| Feature | Description |
|---------|-------------|
| 🔐 **Secure Authentication** | User registration with password hashing (bcrypt) |
| 📝 **Task CRUD Operations** | Create, Read, Update, Delete tasks |
| 🗂 **Database Integration** | PostgreSQL with SQLAlchemy ORM |
| 📊 **API Documentation** | Automatic Swagger UI and ReDoc |
| 💡 **Environment Config** | `.env` for secure credential management |

---

## 🛠 Tech Stack

| Layer | Technology |
|-------|------------|
| **Backend** | Python, FastAPI, Pydantic, SQLAlchemy |
| **Database** | PostgreSQL |
| **Authentication** | JWT (planned), Password Hashing (bcrypt) |
| **Documentation** | Swagger UI, ReDoc |
| **Environment** | python-dotenv |

---

## 📦 Setup Guide

### Prerequisites

- Python 3.9+
- PostgreSQL 15+
- pip (Python package manager)

### 1️⃣ Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/fastapi-task-manager.git
cd fastapi-task-manager

### 2️⃣ Create Virtual Environment
python -m venv venv

# Activate venv
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run Server

```bash
uvicorn main:app --reload
```

---
## 🌐 Access API Documentation

| Interface      | URL                                                   |
|----------------|-------------------------------------------------------|
| **Swagger UI** | [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)   |
| **ReDoc**      | [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) |
| **API Root**   | [http://127.0.0.1:8000](http://127.0.0.1:8000)             |

---

## ⚠️ Notes & Trade-offs

- Focus: Designed for learning and portfolio purposes, not production-ready.
- Database: Uses PostgreSQL (local). Can be extended to cloud instances.
---

## 👨‍💻 Author

Gihan Serasinghe

- Portfolio: https://gihandev.vercel.app/
- GitHub: https://github.com/Gihandev


If you like this project, please give it a ⭐!