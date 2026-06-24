"""
User model for authentication and user management
"""
from sqlalchemy import Column, Integer, String, UniqueConstraint
from sqlalchemy.orm import relationship
from src.models.base import Base, TimestampMixin


class User(Base, TimestampMixin):
    """User entity for storing user information"""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)

    # Relationships
    projects = relationship(
        "Project",
        back_populates="owner",
        cascade="all, delete-orphan",
        foreign_keys="Project.owner_id"
    )

    def __repr__(self) -> str:
        return f"<User(id={self.id}, email={self.email})>"
