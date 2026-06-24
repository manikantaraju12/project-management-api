# Quick Reference Guide

## 🚀 Getting Started (5 Minutes)

### With Docker
```bash
cd project-management-api
cp .env.example .env
docker-compose up --build
```
→ API at `http://localhost:8000`

### Without Docker
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -c "from src.database import init_db; init_db()"
python seed.py
uvicorn main:app --reload
```

## 🔑 Test Credentials
- **Email**: `test@example.com`
- **Password**: `testpass123`

## 📝 Common API Examples

### Register User
```bash
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"secure_password_123"}'
```

### Login
```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"secure_password_123"}'
```
Response includes `access_token` - use in next requests.

### Get Current User
```bash
curl -X GET http://localhost:8000/api/users/me \
  -H "Authorization: Bearer YOUR_TOKEN"
```

### Create Project
```bash
curl -X POST http://localhost:8000/api/projects \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name":"My Project","description":"Description"}'
```

### Create Task
```bash
curl -X POST http://localhost:8000/api/projects/1/tasks \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title":"Task Title",
    "status":"TODO",
    "due_date":"2024-12-31"
  }'
```

## 📚 Documentation

| Document | Purpose |
|----------|---------|
| [README.md](README.md) | Complete API documentation and setup guide |
| [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) | Production deployment instructions |
| [COMPLETION_SUMMARY.md](COMPLETION_SUMMARY.md) | Project overview and features |
| [GIT_SETUP.md](GIT_SETUP.md) | Version control setup |

## 🧪 Testing

```bash
# Run all tests
pytest tests/ -v

# Run specific test suite
pytest tests/test_auth_endpoints.py -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html

# Run specific test
pytest tests/test_auth_endpoints.py::test_login_success -v
```

## 📁 Key Files

| File | Purpose |
|------|---------|
| `main.py` | FastAPI application entry point |
| `src/models/` | SQLAlchemy ORM models |
| `src/repositories/` | Data access abstraction layer |
| `src/services/` | Business logic implementation |
| `src/controllers/` | HTTP endpoint handlers |
| `src/schemas/` | Pydantic validation models |
| `Dockerfile` | Container image definition |
| `docker-compose.yml` | Multi-container orchestration |

## 🔧 Development Commands

```bash
# Format code (install black first: pip install black)
black src/ tests/ main.py seed.py

# Run linter (install flake8 first: pip install flake8)
flake8 src/ tests/

# Check imports (install isort first: pip install isort)
isort --check src/ tests/

# Run API with automatic reload
uvicorn main:app --reload --port 8000

# Database shell (requires psycopg2-psycopg2, run inside container)
docker exec -it project_management_db psql -U project_user -d project_management_db
```

## 🔒 Important Security Notes

1. **Never commit .env file** with real secrets
2. **Use strong JWT secrets** in production: `python -c "import secrets; print(secrets.token_urlsafe(32))"`
3. **Change database password** from default before production
4. **Enable HTTPS** in production (see DEPLOYMENT_GUIDE.md)
5. **Rotate secrets regularly**
6. **Monitor access logs** for suspicious activity

## 📊 API Status Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 201 | Created |
| 204 | No Content (deleted) |
| 400 | Bad Request (validation error) |
| 401 | Unauthorized (auth token missing/invalid) |
| 403 | Forbidden (not authorized to resource) |
| 404 | Not Found |
| 409 | Conflict (email already exists) |
| 500 | Server Error |

## 🐳 Docker Commands

```bash
# Build image
docker build -t project-api .

# Start containers
docker-compose up --build

# Stop containers
docker-compose down

# View logs
docker-compose logs -f api

# Execute command in container
docker-compose exec api bash

# Remove all data
docker-compose down -v
```

## 🚨 Troubleshooting

### API won't start
```bash
docker-compose logs api
# Check for database connection issues
```

### Database won't start
```bash
docker-compose down -v
docker-compose up --build
# Removes and rebuilds database
```

### Port already in use
```bash
# Change in docker-compose.yml or .env:
# ports: "9000:8000"
```

### Tests failing
```bash
# Clear pytest cache
pytest --cache-clear tests/

# Run with verbose output
pytest tests/ -vv -s
```

## 📞 Support

- **Documentation**: See README.md
- **API Docs**: http://localhost:8000/docs (Swagger UI)
- **ReDoc**: http://localhost:8000/redoc
- **Health**: http://localhost:8000/health

## 🔗 Useful Links

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Docker Documentation](https://docs.docker.com/)
- [JWT Introduction](https://jwt.io/)

## 💡 Pro Tips

1. **Use Swagger UI** for interactive API testing: http://localhost:8000/docs
2. **Save token in environment** for testing: `TOKEN=$(curl ... | jq -r .access_token)`
3. **Check database directly**: `docker exec project_management_db psql ...`
4. **Monitor logs in real-time**: `docker-compose logs -f api`
5. **Keep dependencies updated**: `pip list --outdated`

---

**Last Updated**: 2024
**Project Status**: Production Ready ✅
