"""
Task service for task management
"""
from sqlalchemy.orm import Session
from typing import List, Optional
from src.repositories.task import TaskRepository
from src.repositories.project import ProjectRepository
from src.models.task import TaskStatus
from src.utils.exceptions import NotFoundException, AuthorizationException, ValidationException
import logging

logger = logging.getLogger(__name__)


class TaskService:
    """Service for task operations"""
    
    def __init__(self, session: Session):
        """Initialize task service"""
        self.session = session
        self.task_repository = TaskRepository(session)
        self.project_repository = ProjectRepository(session)
    
    def _verify_project_ownership(self, project_id: int, owner_id: int):
        """
        Verify user owns project.
        
        Args:
            project_id: Project ID
            owner_id: User ID
            
        Raises:
            NotFoundException: If project not found
            AuthorizationException: If not owner
        """
        project = self.project_repository.get_by_id(project_id)
        if not project:
            raise NotFoundException("Project not found")
        
        if project.owner_id != owner_id:
            raise AuthorizationException("You do not have permission to access this project")
    
    def create_task(self, project_id: int, owner_id: int, title: str, 
                   description: Optional[str] = None, status: str = "TODO", 
                   due_date: Optional[str] = None):
        """
        Create a new task.
        
        Args:
            project_id: Project ID
            owner_id: User ID (must own project)
            title: Task title
            description: Task description
            status: Task status (TODO, IN_PROGRESS, DONE)
            due_date: Task due date
            
        Returns:
            Created task
            
        Raises:
            ValidationException: If input invalid
            NotFoundException: If project not found
            AuthorizationException: If not owner
        """
        if not title or not title.strip():
            raise ValidationException("Task title is required")
        
        # Verify project ownership
        self._verify_project_ownership(project_id, owner_id)
        
        # Validate status
        try:
            status_enum = TaskStatus[status.upper()] if isinstance(status, str) else TaskStatus(status)
        except (KeyError, ValueError):
            raise ValidationException(f"Invalid status. Must be one of: {', '.join([s.value for s in TaskStatus])}")
        
        task = self.task_repository.create(
            title=title.strip(),
            description=description.strip() if description else None,
            status=status_enum,
            due_date=due_date,
            project_id=project_id
        )
        
        try:
            self.task_repository.commit()
            logger.info(f"Task created: {task.id} in project {project_id} by user {owner_id}")
            return task
        except Exception as e:
            self.task_repository.rollback()
            logger.error(f"Error creating task: {str(e)}")
            raise
    
    def get_task(self, task_id: int):
        """
        Get task by ID.
        
        Args:
            task_id: Task ID
            
        Returns:
            Task object
            
        Raises:
            NotFoundException: If task not found
        """
        task = self.task_repository.get_by_id(task_id)
        if not task:
            raise NotFoundException("Task not found")
        return task
    
    def get_task_with_owner_check(self, task_id: int, owner_id: int):
        """
        Get task and verify owner of parent project.
        
        Args:
            task_id: Task ID
            owner_id: User ID
            
        Returns:
            Task object
            
        Raises:
            NotFoundException: If task not found
            AuthorizationException: If user doesn't own parent project
        """
        task = self.get_task(task_id)
        self._verify_project_ownership(task.project_id, owner_id)
        return task
    
    def list_tasks(self, project_id: int, owner_id: int, skip: int = 0, limit: int = 100) -> List:
        """
        List tasks in project.
        
        Args:
            project_id: Project ID
            owner_id: User ID (must own project)
            skip: Number of records to skip
            limit: Maximum records to return
            
        Returns:
            List of tasks
            
        Raises:
            NotFoundException: If project not found
            AuthorizationException: If not owner
        """
        self._verify_project_ownership(project_id, owner_id)
        return self.task_repository.get_by_project(project_id, skip, limit)
    
    def update_task(self, task_id: int, owner_id: int, **kwargs):
        """
        Update task.
        
        Args:
            task_id: Task ID
            owner_id: User ID (must own parent project)
            **kwargs: Fields to update
            
        Returns:
            Updated task
            
        Raises:
            NotFoundException: If task not found
            AuthorizationException: If not owner
            ValidationException: If invalid data
        """
        # Verify ownership
        task = self.get_task_with_owner_check(task_id, owner_id)
        
        # Validate and process input
        if "title" in kwargs and kwargs["title"] is not None:
            if not kwargs["title"].strip():
                raise ValidationException("Task title cannot be empty")
            kwargs["title"] = kwargs["title"].strip()
        
        if "description" in kwargs and kwargs["description"] is not None:
            kwargs["description"] = kwargs["description"].strip()
        
        if "status" in kwargs and kwargs["status"] is not None:
            try:
                status_str = kwargs["status"]
                if isinstance(status_str, str):
                    status_enum = TaskStatus[status_str.upper()]
                else:
                    status_enum = TaskStatus(status_str)
                kwargs["status"] = status_enum
            except (KeyError, ValueError):
                raise ValidationException(f"Invalid status. Must be one of: {', '.join([s.value for s in TaskStatus])}")
        
        # Remove None values
        kwargs = {k: v for k, v in kwargs.items() if v is not None}
        
        updated_task = self.task_repository.update(task_id, **kwargs)
        
        try:
            self.task_repository.commit()
            logger.info(f"Task updated: {task_id} by user {owner_id}")
            return updated_task
        except Exception as e:
            self.task_repository.rollback()
            logger.error(f"Error updating task: {str(e)}")
            raise
    
    def delete_task(self, task_id: int, owner_id: int) -> bool:
        """
        Delete task.
        
        Args:
            task_id: Task ID
            owner_id: User ID (must own parent project)
            
        Returns:
            True if deleted
            
        Raises:
            NotFoundException: If task not found
            AuthorizationException: If not owner
        """
        # Verify ownership
        task = self.get_task_with_owner_check(task_id, owner_id)
        
        success = self.task_repository.delete(task_id)
        
        try:
            self.task_repository.commit()
            logger.info(f"Task deleted: {task_id} by user {owner_id}")
            return success
        except Exception as e:
            self.task_repository.rollback()
            logger.error(f"Error deleting task: {str(e)}")
            raise
