#!/bin/bash

# Start script for development

set -e

echo "Installing dependencies..."
pip install -r requirements.txt

echo "Initializing database..."
python -c "from src.database import init_db; init_db()"

echo "Seeding database..."
python seed.py

echo ""
echo "Starting API server..."
echo "API available at: http://localhost:8000"
echo "Documentation at: http://localhost:8000/docs"
echo ""

uvicorn main:app --reload --host 0.0.0.0 --port 8000
