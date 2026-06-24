"""
Custom exceptions for the application
"""


class APIException(Exception):
    """Base exception for API errors"""
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class AuthenticationException(APIException):
    """Raised when authentication fails"""
    def __init__(self, message: str = "Authentication failed"):
        super().__init__(message, 401)


class AuthorizationException(APIException):
    """Raised when user lacks permission"""
    def __init__(self, message: str = "Access forbidden"):
        super().__init__(message, 403)


class NotFoundException(APIException):
    """Raised when resource not found"""
    def __init__(self, message: str = "Resource not found"):
        super().__init__(message, 404)


class ConflictException(APIException):
    """Raised when resource already exists"""
    def __init__(self, message: str = "Resource already exists"):
        super().__init__(message, 409)


class ValidationException(APIException):
    """Raised when input validation fails"""
    def __init__(self, message: str = "Validation failed"):
        super().__init__(message, 400)
