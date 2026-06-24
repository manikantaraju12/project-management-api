"""
Initialize controllers package
"""
from src.controllers.auth import router as auth_router
from src.controllers.user import router as user_router
from src.controllers.project import router as project_router
from src.controllers.task import router as task_router

__all__ = ["auth_router", "user_router", "project_router", "task_router"]
