Student Management API

A RESTful API built with FastAPI, SQLAlchemy 2.0, and MySQL to manage students, courses, enrollments, and user authentication.

Features

- Student CRUD operations
- Course CRUD operations
- Student-course enrollment management
- Search students by name or email
- Pagination using "skip" and "limit"
- Dynamic sorting by age or name
- JWT-based authentication
- Password hashing and verification
- Protected API endpoints
- Request validation using Pydantic v2
- Database transaction handling
- Database migrations using Alembic
- Automated testing using pytest

Tech Stack

- Backend: Python, FastAPI
- Database: MySQL
- ORM: SQLAlchemy 2.0
- Validation: Pydantic v2
- Authentication: JWT
- Migrations: Alembic
- Testing: pytest

Project Structure

student_management_api/
│
├── alembic/
├── app/
│   ├── core/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── auth_dependencies.py
│   ├── config.py
│   ├── database.py
│   ├── dependencies.py
│   └── main.py
│
├── tests/
├── .env.example
├── .gitignore
├── alembic.ini
├── requirements.txt
└── README.md

Installation and Setup

1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL
cd student_management_api

2. Create a virtual environment

python -m venv venv

Activate it on Windows:

.\venv\Scripts\Activate.ps1

3. Install dependencies

pip install -r requirements.txt

4. Configure environment variables

Create a ".env" file in the project root:

DATABASE_URL=your_mysql_database_url
JWT_SECRET_KEY=your_secret_key
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

Use your own MySQL database credentials and a strong private JWT secret. Never upload ".env" to GitHub.

5. Run database migrations

alembic upgrade head

6. Start the application

uvicorn app.main:app --reload

The API will be available at:

"http://127.0.0.1:8000"

API Documentation

FastAPI provides interactive API documentation through Swagger UI:

"http://127.0.0.1:8000/docs"

Running Tests

Run the automated test suite:

python -m pytest -v

Project Status

Core API functionality, JWT authentication, database migrations, and automated tests are implemented.

Author

Subrat Dubey

Aspiring AI Engineer | Python Developer | Generative AI & Automation