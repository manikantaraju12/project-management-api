"""
User repository for user data access
"""
from sqlalchemy.orm import Session
from typing import Optional
from src.models.user import User
from src.repositories.base import BaseRepository


class UserRepository(BaseRepository[User]):
    """Repository for user data access"""
    
    def __init__(self, session: Session):
        """Initialize user repository"""
        super().__init__(session, User)
    
    def get_by_email(self, email: str) -> Optional[User]:
        """
        Get user by email.
        
        Args:
            email: User email
            
        Returns:
            User or None if not found
        """
        return self.session.query(User).filter(User.email == email).first()
    
    def email_exists(self, email: str) -> bool:
        """
        Check if email already exists.
        
        Args:
            email: User email
            
        Returns:
            True if email exists, False otherwise
        """
        return self.session.query(User).filter(User.email == email).first() is not None
