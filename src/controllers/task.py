"""
Task controller
"""
from fastapi import APIRouter, HTTPException, status, Depends, Query
from sqlalchemy.orm import Session
from typing import List
from src.database import get_db
from src.middleware.auth import get_current_user_id
from src.services.task import TaskService
from src.schemas.task import TaskCreateRequest, TaskUpdateRequest, TaskResponse
from src.utils.exceptions import APIException
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api", tags=["Tasks"])


@router.post("/projects/{project_id}/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(
    project_id: int,
    request: TaskCreateRequest,
    current_user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    """
    Create a new task in a project.
    
    - **title**: Task title (required)
    - **description**: Task description (optional)
    - **status**: Task status (TODO, IN_PROGRESS, DONE)
    - **due_date**: Task due date (optional)
    
    Only the project owner can create tasks.
    """
    try:
        task_service = TaskService(db)
        task = task_service.create_task(
            project_id=project_id,
            owner_id=current_user_id,
            title=request.title,
            description=request.description,
            status=request.status.value,
            due_date=request.due_date
        )
        return task
    except APIException as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)
    except Exception as e:
        logger.error(f"Error creating task: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred"
        )


@router.get("/projects/{project_id}/tasks", response_model=List[TaskResponse])
async def list_tasks(
    project_id: int,
    current_user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000)
):
    """
    List tasks in a project.
    
    - **skip**: Number of records to skip
    - **limit**: Maximum records to return
    
    Only the project owner can view tasks.
    """
    try:
        task_service = TaskService(db)
        tasks = task_service.list_tasks(project_id, current_user_id, skip, limit)
        return tasks
    except APIException as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)
    except Exception as e:
        logger.error(f"Error listing tasks: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred"
        )


@router.get("/tasks/{task_id}", response_model=TaskResponse)
async def get_task(
    task_id: int,
    current_user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    """
    Get a specific task by ID.
    
    Only the owner of the parent project can access the task.
    """
    try:
        task_service = TaskService(db)
        task = task_service.get_task_with_owner_check(task_id, current_user_id)
        return task
    except APIException as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)
    except Exception as e:
        logger.error(f"Error getting task: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred"
        )


@router.put("/tasks/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: int,
    request: TaskUpdateRequest,
    current_user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    """
    Update a task.
    
    - **title**: New task title (optional)
    - **description**: New task description (optional)
    - **status**: New task status (optional)
    - **due_date**: New task due date (optional)
    
    Only the owner of the parent project can update the task.
    """
    try:
        task_service = TaskService(db)
        task = task_service.update_task(
            task_id,
            current_user_id,
            title=request.title,
            description=request.description,
            status=request.status.value if request.status else None,
            due_date=request.due_date
        )
        return task
    except APIException as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)
    except Exception as e:
        logger.error(f"Error updating task: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred"
        )


@router.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: int,
    current_user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    """
    Delete a task.
    
    Only the owner of the parent project can delete the task.
    """
    try:
        task_service = TaskService(db)
        task_service.delete_task(task_id, current_user_id)
        return None
    except APIException as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)
    except Exception as e:
        logger.error(f"Error deleting task: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred"
        )
