"""
JWT authentication middleware
"""
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer
from typing import Optional
from src.utils.auth import decode_token
from src.utils.exceptions import AuthenticationException
import logging

logger = logging.getLogger(__name__)

security = HTTPBearer()


async def get_current_user_id(credentials: Optional[object] = Depends(security)) -> int:
    """
    Extract and validate JWT token from Authorization header.
    
    Args:
        credentials: HTTP bearer token credentials
        
    Returns:
        User ID from token
        
    Raises:
        HTTPException: If token invalid or expired
    """
    token = credentials.credentials
    
    user_id = decode_token(token)
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return user_id
