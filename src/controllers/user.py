"""
User controller
"""
from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
from src.database import get_db
from src.middleware.auth import get_current_user_id
from src.services.user import UserService
from src.schemas.user import UserResponse
from src.utils.exceptions import APIException
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/users", tags=["Users"])


@router.get("/me", response_model=UserResponse)
async def get_current_user(
    current_user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    """
    Get current authenticated user's profile.
    
    Requires a valid JWT token in the Authorization header.
    """
    try:
        user_service = UserService(db)
        user = user_service.get_current_user(current_user_id)
        return user
    except APIException as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)
    except Exception as e:
        logger.error(f"Error getting user profile: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred"
        )
