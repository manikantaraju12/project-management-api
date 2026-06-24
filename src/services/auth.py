"""
Authentication service for user authentication and JWT handling
"""
from sqlalchemy.orm import Session
from src.repositories.user import UserRepository
from src.utils.auth import hash_password, verify_password, create_access_token
from src.utils.exceptions import (
    AuthenticationException,
    ConflictException,
    ValidationException
)
import logging

logger = logging.getLogger(__name__)


class AuthService:
    """Service for authentication operations"""
    
    def __init__(self, session: Session):
        """Initialize auth service"""
        self.session = session
        self.user_repository = UserRepository(session)
    
    def register(self, email: str, password: str):
        """
        Register a new user.
        
        Args:
            email: User email
            password: User password (plain text)
            
        Returns:
            Created user
            
        Raises:
            ValidationException: If email or password invalid
            ConflictException: If email already exists
        """
        # Validate input
        if not email or not password:
            raise ValidationException("Email and password are required")
        
        if len(password) < 8:
            raise ValidationException("Password must be at least 8 characters long")
        
        # Check if email already exists
        if self.user_repository.email_exists(email):
            raise ConflictException(f"Email {email} is already registered")
        
        # Hash password and create user
        password_hash = hash_password(password)
        user = self.user_repository.create(
            email=email,
            password_hash=password_hash
        )
        
        try:
            self.user_repository.commit()
            logger.info(f"User registered: {email}")
            return user
        except Exception as e:
            self.user_repository.rollback()
            logger.error(f"Error registering user: {str(e)}")
            raise
    
    def login(self, email: str, password: str):
        """
        Authenticate user and generate JWT token.
        
        Args:
            email: User email
            password: User password (plain text)
            
        Returns:
            Dict with access_token and token_type
            
        Raises:
            AuthenticationException: If credentials invalid
        """
        if not email or not password:
            raise AuthenticationException("Email and password are required")
        
        # Get user by email
        user = self.user_repository.get_by_email(email)
        if not user:
            raise AuthenticationException("Invalid email or password")
        
        # Verify password
        if not verify_password(password, user.password_hash):
            raise AuthenticationException("Invalid email or password")
        
        # Generate JWT token
        access_token = create_access_token(user_id=user.id)
        
        logger.info(f"User logged in: {email}")
        return {
            "access_token": access_token,
            "token_type": "bearer"
        }
