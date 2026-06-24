# Project Management API

A robust, production-ready RESTful API for project and task management built with FastAPI, SQLAlchemy, and PostgreSQL. This API implements modern backend architecture including JWT-based authentication, the Repository pattern, and Docker containerization.

## Overview

This API provides a complete project management system with the following features:

- **User Authentication**: Secure registration and login with JWT tokens
- **Project Management**: Create, read, update, and delete projects with ownership verification
- **Task Management**: Manage tasks within projects with status tracking
- **Role-Based Access Control**: Tenant isolation ensuring users can only access their own resources
- **Database Relationships**: Proper relational database design with foreign keys and cascading deletes
- **Input Validation**: Strict validation of all incoming requests using Pydantic schemas
- **Error Handling**: Comprehensive error handling with meaningful error messages
- **Docker Orchestration**: Complete containerization with Docker Compose for easy deployment

## Technology Stack

- **Framework**: FastAPI 0.104.1
- **ORM**: SQLAlchemy 2.0.23
- **Database**: PostgreSQL 15
- **Authentication**: JWT with PyJWT
- **Password Hashing**: bcrypt
- **Web Server**: Uvicorn
- **Containerization**: Docker & Docker Compose

## Architecture

The application follows a strict layered architecture:

```
Controllers (HTTP Handlers)
    ↓
Services (Business Logic)
    ↓
Repositories (Data Access)
    ↓
ORM Models (SQLAlchemy)
    ↓
PostgreSQL Database
```

### Directory Structure

```
project-management-api/
├── src/
│   ├── models/              # SQLAlchemy ORM models
│   │   ├── base.py         # Base model and mixins
│   │   ├── user.py         # User entity
│   │   ├── project.py      # Project entity
│   │   └── task.py         # Task entity
│   ├── repositories/        # Data access layer
│   │   ├── base.py         # Generic repository
│   │   ├── user.py         # User repository
│   │   ├── project.py      # Project repository
│   │   └── task.py         # Task repository
│   ├── services/           # Business logic layer
│   │   ├── auth.py         # Authentication service
│   │   ├── user.py         # User service
│   │   ├── project.py      # Project service
│   │   └── task.py         # Task service
│   ├── controllers/        # HTTP request handlers
│   │   ├── auth.py         # Auth endpoints
│   │   ├── user.py         # User endpoints
│   │   ├── project.py      # Project endpoints
│   │   └── task.py         # Task endpoints
│   ├── schemas/            # Pydantic validation models
│   │   ├── user.py         # User schemas
│   │   ├── project.py      # Project schemas
│   │   └── task.py         # Task schemas
│   ├── middleware/         # Authentication middleware
│   │   └── auth.py         # JWT verification
│   ├── utils/              # Utility functions
│   │   ├── auth.py         # Password hashing, JWT
│   │   └── exceptions.py   # Custom exceptions
│   ├── config.py           # Configuration settings
│   └── database.py         # Database connection setup
├── tests/                  # Automated tests
├── main.py                 # FastAPI application entry point
├── requirements.txt        # Python dependencies
├── Dockerfile             # Container image definition
├── docker-compose.yml     # Multi-container orchestration
├── .env.example           # Example environment variables
├── .gitignore            # Git ignore patterns
└── README.md             # This file
```

## Prerequisites

- Docker & Docker Compose
- Or: Python 3.11+, PostgreSQL 15+
- Git

## Quick Start with Docker

1. **Clone or extract the project**:
   ```bash
   cd project-management-api
   ```

2. **Create .env file from example**:
   ```bash
   cp .env.example .env
   ```

3. **Start the application**:
   ```bash
   docker-compose up --build
   ```

   The API will be available at `http://localhost:8000`

4. **Access the API documentation**:
   - Swagger UI: `http://localhost:8000/docs`
   - ReDoc: `http://localhost:8000/redoc`

5. **Verify health**:
   ```bash
   curl http://localhost:8000/health
   ```

## Local Development Setup

### 1. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

Create a `.env` file:

```bash
cp .env.example .env
```

Update the `.env` file with your local PostgreSQL credentials:

```
DATABASE_URL=postgresql://project_user:project_password@localhost:5432/project_management_db
JWT_SECRET_KEY=your-local-secret-key-for-development
JWT_ALGORITHM=HS256
JWT_EXPIRATION_HOURS=24
DEBUG=true
```

### 4. Initialize Database

```bash
python
>>> from src.database import init_db
>>> init_db()
>>> exit()
```

### 5. Run the Application

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

## Testing the API

### Test Credentials

The API includes a test user seeded on startup:
- Email: `test@example.com`
- Password: `testpass123`

### Using Postman or cURL

#### 1. Register a New User

```bash
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "secure_password_123"
  }'
```

#### 2. Login and Get JWT Token

```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "secure_password_123"
  }'
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

#### 3. Get User Profile

```bash
curl -X GET "http://localhost:8000/api/users/me" \
  -H "Authorization: Bearer <your_access_token>"
```

#### 4. Create a Project

```bash
curl -X POST "http://localhost:8000/api/projects" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <your_access_token>" \
  -d '{
    "name": "Q4 Planning",
    "description": "Strategic planning for Q4"
  }'
```

#### 5. List Projects

```bash
curl -X GET "http://localhost:8000/api/projects" \
  -H "Authorization: Bearer <your_access_token>"
```

#### 6. Create a Task

```bash
curl -X POST "http://localhost:8000/api/projects/1/tasks" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <your_access_token>" \
  -d '{
    "title": "Implement authentication",
    "description": "Add JWT-based authentication",
    "status": "IN_PROGRESS",
    "due_date": "2024-12-31"
  }'
```

#### 7. List Tasks in a Project

```bash
curl -X GET "http://localhost:8000/api/projects/1/tasks" \
  -H "Authorization: Bearer <your_access_token>"
```

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | Register a new user |
| POST | `/api/auth/login` | Login and get JWT token |

### Users

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/users/me` | Get current user profile |

### Projects

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/projects` | Create a new project |
| GET | `/api/projects` | List user's projects |
| GET | `/api/projects/{id}` | Get project by ID |
| PUT | `/api/projects/{id}` | Update a project |
| DELETE | `/api/projects/{id}` | Delete a project |

### Tasks

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/projects/{projectId}/tasks` | Create a task in project |
| GET | `/api/projects/{projectId}/tasks` | List tasks in project |
| GET | `/api/tasks/{id}` | Get task by ID |
| PUT | `/api/tasks/{id}` | Update a task |
| DELETE | `/api/tasks/{id}` | Delete a task |

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Projects Table
```sql
CREATE TABLE projects (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    owner_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX ix_projects_owner_id (owner_id)
);
```

### Tasks Table
```sql
CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    status ENUM('TODO', 'IN_PROGRESS', 'DONE') DEFAULT 'TODO',
    due_date DATE,
    project_id INTEGER NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX ix_tasks_project_id (project_id)
);
```

## Running Tests

### Unit Tests

```bash
pytest tests/ -v
```

### Test Coverage

```bash
pytest tests/ --cov=src --cov-report=html
```

## Security Considerations

1. **Password Security**: Passwords are hashed using bcrypt with automatic salt generation
2. **JWT Authentication**: Tokens are signed with HS256 and include expiration times
3. **Authorization**: All endpoints verify user ownership of resources
4. **Validation**: Input is validated using Pydantic schemas
5. **SQL Injection Prevention**: SQLAlchemy ORM prevents SQL injection
6. **CORS**: CORS middleware is configured for safe cross-origin requests
7. **Environment Variables**: Sensitive configuration is stored in environment variables, not in code

## Production Deployment

For production deployment:

1. **Use a strong JWT secret**:
   ```bash
   python -c "import secrets; print(secrets.token_urlsafe(32))"
   ```

2. **Set environment variables**:
   ```bash
   export JWT_SECRET_KEY="<strong-secret-key>"
   export DATABASE_URL="postgresql://user:password@host:5432/db"
   export DEBUG="false"
   ```

3. **Use a production ASGI server** (e.g., Gunicorn):
   ```bash
   gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app
   ```

4. **Use HTTPS** with a reverse proxy (e.g., Nginx)

5. **Database backups**: Configure regular backups of PostgreSQL

6. **Monitoring**: Set up logging and monitoring for production

## Troubleshooting

### Database Connection Failed

**Issue**: `could not connect to server`

**Solution**: 
- Ensure PostgreSQL is running
- Verify DATABASE_URL is correct
- Check database user and password

### API Not Responding

**Issue**: `Connection refused`

**Solution**:
- Ensure API container is running: `docker-compose ps`
- Check logs: `docker-compose logs api`
- Verify port 8000 is not in use

### Authentication Failed

**Issue**: `Invalid or expired token`

**Solution**:
- Ensure token is valid and not expired
- Check Authorization header format: `Bearer <token>`
- Re-login to get a new token

### Database Port Already in Use

**Issue**: `port 5432 already in use`

**Solution**:
```bash
# Stop the existing container
docker-compose down

# Or use a different port in docker-compose.yml
```

## Contributing

When contributing to this project:

1. Follow the layered architecture strictly
2. Keep business logic in services, not controllers
3. Use repositories for all data access
4. Add comprehensive error handling
5. Write tests for new features
6. Follow PEP 8 style guide
7. Document API changes

## License

This project is provided as-is for educational purposes.

## Support

For issues or questions, please refer to the FastAPI documentation:
- https://fastapi.tiangolo.com/
- https://docs.sqlalchemy.org/
- https://www.postgresql.org/docs/

## References

- [REST Architecture](https://restfulapi.net/)
- [JWT Authentication](https://jwt.io/)
- [Repository Pattern](https://martinfowler.com/eaaCatalog/repository.html)
- [Docker Documentation](https://docs.docker.com/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
