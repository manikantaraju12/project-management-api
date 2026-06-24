"""
Unit tests for authentication service
"""
import pytest
from src.services.auth import AuthService
from src.utils.exceptions import ConflictException, AuthenticationException, ValidationException


def test_register_success(db_session):
    """Test successful user registration"""
    auth_service = AuthService(db_session)
    
    user = auth_service.register("newuser@example.com", "testpass123")
    
    assert user is not None
    assert user.email == "newuser@example.com"
    assert user.password_hash is not None
    assert user.password_hash != "testpass123"  # Should be hashed


def test_register_duplicate_email(db_session, test_user):
    """Test registration with duplicate email"""
    auth_service = AuthService(db_session)
    
    with pytest.raises(ConflictException) as exc_info:
        auth_service.register(test_user.email, "differentpass123")
    
    assert "already registered" in str(exc_info.value)


def test_register_invalid_email(db_session):
    """Test registration with invalid email"""
    auth_service = AuthService(db_session)
    
    with pytest.raises(Exception):  # Pydantic validation error
        auth_service.register("invalid-email", "testpass123")


def test_register_short_password(db_session):
    """Test registration with password too short"""
    auth_service = AuthService(db_session)
    
    with pytest.raises(ValidationException) as exc_info:
        auth_service.register("user@example.com", "short")
    
    assert "8 characters" in str(exc_info.value)


def test_login_success(db_session, test_user):
    """Test successful login"""
    auth_service = AuthService(db_session)
    
    result = auth_service.login(test_user.email, "testpass123")
    
    assert result is not None
    assert "access_token" in result
    assert result["token_type"] == "bearer"


def test_login_invalid_email(db_session):
    """Test login with invalid email"""
    auth_service = AuthService(db_session)
    
    with pytest.raises(AuthenticationException):
        auth_service.login("nonexistent@example.com", "password")


def test_login_wrong_password(db_session, test_user):
    """Test login with wrong password"""
    auth_service = AuthService(db_session)
    
    with pytest.raises(AuthenticationException):
        auth_service.login(test_user.email, "wrongpassword")


def test_login_empty_credentials(db_session):
    """Test login with empty credentials"""
    auth_service = AuthService(db_session)
    
    with pytest.raises(AuthenticationException):
        auth_service.login("", "")
