"""
Task model for task management
"""
from sqlalchemy import Column, Integer, String, Text, ForeignKey, Enum, Date, Index
from sqlalchemy.orm import relationship
from enum import Enum as PyEnum
from src.models.base import Base, TimestampMixin


class TaskStatus(PyEnum):
    """Enum for task status values"""
    TODO = "TODO"
    IN_PROGRESS = "IN_PROGRESS"
    DONE = "DONE"


class Task(Base, TimestampMixin):
    """Task entity for storing task information"""
    __tablename__ = "tasks"
    __table_args__ = (
        Index("ix_tasks_project_id", "project_id"),
    )

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(Enum(TaskStatus), default=TaskStatus.TODO, nullable=False)
    due_date = Column(Date, nullable=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)

    # Relationships
    project = relationship(
        "Project",
        back_populates="tasks",
        foreign_keys=[project_id]
    )

    def __repr__(self) -> str:
        return f"<Task(id={self.id}, title={self.title}, status={self.status}, project_id={self.project_id})>"
