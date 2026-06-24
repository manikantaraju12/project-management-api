"""
Project repository for project data access
"""
from sqlalchemy.orm import Session
from typing import List, Optional
from src.models.project import Project
from src.repositories.base import BaseRepository


class ProjectRepository(BaseRepository[Project]):
    """Repository for project data access"""
    
    def __init__(self, session: Session):
        """Initialize project repository"""
        super().__init__(session, Project)
    
    def get_by_owner(self, owner_id: int, skip: int = 0, limit: int = 100) -> List[Project]:
        """
        Get projects by owner.
        
        Args:
            owner_id: User ID (owner)
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of projects owned by user
        """
        return self.session.query(Project).filter(
            Project.owner_id == owner_id
        ).offset(skip).limit(limit).all()
    
    def get_by_id_and_owner(self, project_id: int, owner_id: int) -> Optional[Project]:
        """
        Get project by ID and verify ownership.
        
        Args:
            project_id: Project ID
            owner_id: User ID (expected owner)
            
        Returns:
            Project if exists and owned by user, None otherwise
        """
        return self.session.query(Project).filter(
            (Project.id == project_id) & (Project.owner_id == owner_id)
        ).first()
    
    def count_by_owner(self, owner_id: int) -> int:
        """
        Count projects owned by user.
        
        Args:
            owner_id: User ID
            
        Returns:
            Number of projects
        """
        return self.session.query(Project).filter(Project.owner_id == owner_id).count()
