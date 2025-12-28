# Auth Service (FastAPI)

Production-ready authentication service built with FastAPI.

## Features

- User registration
- JWT-based authentication
- Secure password hashing (bcrypt)
- Protected routes
- PostgreSQL + SQLAlchemy
- Alembic migrations

## Tech Stack

- FastAPI
- PostgreSQL
- SQLAlchemy 2.0
- Alembic
- JWT (PyJWT)
- bcrypt

## Setup

```bash
git clone https://github.com/binarybard999/fastapi-auth-service.git

cd fastapi-auth-service

python -m venv .venv

source .venv/bin/activate  
# Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

Create `.env` using `.env.example`.

## Run migrations

```bash
alembic upgrade head
```

## Run server

```bash
uvicorn app.main:app --reload
```

## Open API docs

```bash
http://localhost:8000/docs
```

## API

- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `GET /api/v1/auth/me` (protected)
