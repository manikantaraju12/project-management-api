"""
User service for user management
"""
from sqlalchemy.orm import Session
from src.repositories.user import UserRepository
from src.utils.exceptions import NotFoundException, AuthorizationException
import logging

logger = logging.getLogger(__name__)


class UserService:
    """Service for user operations"""
    
    def __init__(self, session: Session):
        """Initialize user service"""
        self.session = session
        self.user_repository = UserRepository(session)
    
    def get_user(self, user_id: int):
        """
        Get user by ID.
        
        Args:
            user_id: User ID
            
        Returns:
            User object
            
        Raises:
            NotFoundException: If user not found
        """
        user = self.user_repository.get_by_id(user_id)
        if not user:
            raise NotFoundException("User not found")
        return user
    
    def get_current_user(self, current_user_id: int):
        """
        Get current authenticated user's profile.
        
        Args:
            current_user_id: Current user ID
            
        Returns:
            User object
            
        Raises:
            NotFoundException: If user not found
        """
        return self.get_user(current_user_id)
