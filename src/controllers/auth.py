"""
Authentication controller
"""
from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
from src.database import get_db
from src.services.auth import AuthService
from src.schemas.user import UserRegisterRequest, UserLoginRequest, UserResponse, TokenResponse
from src.utils.exceptions import APIException
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(
    request: UserRegisterRequest,
    db: Session = Depends(get_db)
):
    """
    Register a new user.
    
    - **email**: User email address
    - **password**: User password (minimum 8 characters)
    """
    try:
        auth_service = AuthService(db)
        user = auth_service.register(request.email, request.password)
        return user
    except APIException as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)
    except Exception as e:
        logger.error(f"Registration error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred"
        )


@router.post("/login", response_model=TokenResponse)
async def login(
    request: UserLoginRequest,
    db: Session = Depends(get_db)
):
    """
    Authenticate user and receive JWT token.
    
    - **email**: User email address
    - **password**: User password
    """
    try:
        auth_service = AuthService(db)
        token_data = auth_service.login(request.email, request.password)
        return token_data
    except APIException as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)
    except Exception as e:
        logger.error(f"Login error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred"
        )
