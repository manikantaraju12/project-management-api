"""
Project service for project management
"""
from sqlalchemy.orm import Session
from typing import List, Optional
from src.repositories.project import ProjectRepository
from src.repositories.user import UserRepository
from src.utils.exceptions import NotFoundException, AuthorizationException, ValidationException
import logging

logger = logging.getLogger(__name__)


class ProjectService:
    """Service for project operations"""
    
    def __init__(self, session: Session):
        """Initialize project service"""
        self.session = session
        self.project_repository = ProjectRepository(session)
        self.user_repository = UserRepository(session)
    
    def create_project(self, owner_id: int, name: str, description: Optional[str] = None):
        """
        Create a new project.
        
        Args:
            owner_id: User ID (owner)
            name: Project name
            description: Project description
            
        Returns:
            Created project
            
        Raises:
            ValidationException: If input invalid
            NotFoundException: If owner not found
        """
        if not name or not name.strip():
            raise ValidationException("Project name is required")
        
        # Verify owner exists
        owner = self.user_repository.get_by_id(owner_id)
        if not owner:
            raise NotFoundException("User not found")
        
        project = self.project_repository.create(
            name=name.strip(),
            description=description.strip() if description else None,
            owner_id=owner_id
        )
        
        try:
            self.project_repository.commit()
            logger.info(f"Project created: {project.id} by user {owner_id}")
            return project
        except Exception as e:
            self.project_repository.rollback()
            logger.error(f"Error creating project: {str(e)}")
            raise
    
    def get_project(self, project_id: int):
        """
        Get project by ID.
        
        Args:
            project_id: Project ID
            
        Returns:
            Project object
            
        Raises:
            NotFoundException: If project not found
        """
        project = self.project_repository.get_by_id(project_id)
        if not project:
            raise NotFoundException("Project not found")
        return project
    
    def get_project_with_owner_check(self, project_id: int, owner_id: int):
        """
        Get project and verify owner.
        
        Args:
            project_id: Project ID
            owner_id: Expected owner ID
            
        Returns:
            Project object
            
        Raises:
            NotFoundException: If project not found
            AuthorizationException: If not owner
        """
        project = self.get_project(project_id)
        if project.owner_id != owner_id:
            raise AuthorizationException("You do not have permission to access this project")
        return project
    
    def list_projects(self, owner_id: int, skip: int = 0, limit: int = 100) -> List:
        """
        List projects owned by user.
        
        Args:
            owner_id: User ID
            skip: Number of records to skip
            limit: Maximum records to return
            
        Returns:
            List of projects
        """
        return self.project_repository.get_by_owner(owner_id, skip, limit)
    
    def update_project(self, project_id: int, owner_id: int, **kwargs):
        """
        Update project.
        
        Args:
            project_id: Project ID
            owner_id: User ID (must be owner)
            **kwargs: Fields to update
            
        Returns:
            Updated project
            
        Raises:
            NotFoundException: If project not found
            AuthorizationException: If not owner
            ValidationException: If invalid data
        """
        # Verify ownership
        project = self.get_project_with_owner_check(project_id, owner_id)
        
        # Validate input
        if "name" in kwargs and kwargs["name"] is not None:
            if not kwargs["name"].strip():
                raise ValidationException("Project name cannot be empty")
            kwargs["name"] = kwargs["name"].strip()
        
        if "description" in kwargs and kwargs["description"] is not None:
            kwargs["description"] = kwargs["description"].strip()
        
        # Remove None values
        kwargs = {k: v for k, v in kwargs.items() if v is not None}
        
        updated_project = self.project_repository.update(project_id, **kwargs)
        
        try:
            self.project_repository.commit()
            logger.info(f"Project updated: {project_id} by user {owner_id}")
            return updated_project
        except Exception as e:
            self.project_repository.rollback()
            logger.error(f"Error updating project: {str(e)}")
            raise
    
    def delete_project(self, project_id: int, owner_id: int) -> bool:
        """
        Delete project.
        
        Args:
            project_id: Project ID
            owner_id: User ID (must be owner)
            
        Returns:
            True if deleted
            
        Raises:
            NotFoundException: If project not found
            AuthorizationException: If not owner
        """
        # Verify ownership
        project = self.get_project_with_owner_check(project_id, owner_id)
        
        success = self.project_repository.delete(project_id)
        
        try:
            self.project_repository.commit()
            logger.info(f"Project deleted: {project_id} by user {owner_id}")
            return success
        except Exception as e:
            self.project_repository.rollback()
            logger.error(f"Error deleting project: {str(e)}")
            raise
