Blog API
A RESTful Blog API built using FastAPI, PostgreSQL, SQLAlchemy, and JWT Authentication.

Features
User Registration
User Login
JWT Authentication
Protected Routes
CRUD Operations for Blog Posts
PostgreSQL Database Integration
Tech Stack
Python
FastAPI
PostgreSQL
SQLAlchemy
JWT
Passlib
Alembic
API Endpoints
Authentication
POST /register
POST /login
Blogs
GET /blogs
GET /blogs/{id}
POST /blogs
PUT /blogs/{id}
DELETE /blogs/{id}
Installation
git clone https://github.com/Yogeshchoudhary603/Blog-API-FastAPI.git
cd Blog-API-FastAPI

pip install -r requirements.txt

uvicorn main:app --reload
Author
Yogesh Choudhary