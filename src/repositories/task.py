"""
Task repository for task data access
"""
from sqlalchemy.orm import Session
from typing import List, Optional
from src.models.task import Task
from src.repositories.base import BaseRepository


class TaskRepository(BaseRepository[Task]):
    """Repository for task data access"""
    
    def __init__(self, session: Session):
        """Initialize task repository"""
        super().__init__(session, Task)
    
    def get_by_project(self, project_id: int, skip: int = 0, limit: int = 100) -> List[Task]:
        """
        Get tasks by project.
        
        Args:
            project_id: Project ID
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of tasks in project
        """
        return self.session.query(Task).filter(
            Task.project_id == project_id
        ).offset(skip).limit(limit).all()
    
    def get_by_id_with_project(self, task_id: int) -> Optional[Task]:
        """
        Get task by ID with project information.
        
        Args:
            task_id: Task ID
            
        Returns:
            Task with project loaded if exists, None otherwise
        """
        return self.session.query(Task).filter(Task.id == task_id).first()
    
    def count_by_project(self, project_id: int) -> int:
        """
        Count tasks in project.
        
        Args:
            project_id: Project ID
            
        Returns:
            Number of tasks
        """
        return self.session.query(Task).filter(Task.project_id == project_id).count()
