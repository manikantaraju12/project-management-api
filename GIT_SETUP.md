# Version Control Setup

To initialize Git for this project:

```bash
cd project-management-api
git init
git add .
git commit -m "Initial commit: Project Management API with FastAPI, SQLAlchemy, and PostgreSQL"
```

## Git Configuration

Add your repository:

```bash
git remote add origin <your-repository-url>
git branch -M main
git push -u origin main
```

## Recommended .gitignore (already configured)

The `.gitignore` file is already configured with:
- Python bytecode and cache files
- Virtual environments
- IDE configuration
- Environment variables (.env files)
- Test coverage reports
- Database files

## Commit Guidelines

1. Use clear, descriptive commit messages
2. Reference issue numbers when applicable
3. Separate concerns into logical commits
4. Follow conventional commits format:
   - `feat:` for new features
   - `fix:` for bug fixes
   - `docs:` for documentation
   - `test:` for test additions
   - `refactor:` for code refactoring
   - `chore:` for maintenance tasks
