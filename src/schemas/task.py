"""
Validation schemas for task-related requests and responses
"""
from pydantic import BaseModel, Field
from datetime import datetime, date
from typing import Optional
from enum import Enum


class TaskStatus(str, Enum):
    """Task status enumeration"""
    TODO = "TODO"
    IN_PROGRESS = "IN_PROGRESS"
    DONE = "DONE"


class TaskCreateRequest(BaseModel):
    """Schema for task creation request"""
    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    status: TaskStatus = TaskStatus.TODO
    due_date: Optional[date] = None

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Implement authentication",
                "description": "Add JWT-based authentication",
                "status": "IN_PROGRESS",
                "due_date": "2024-12-31"
            }
        }


class TaskUpdateRequest(BaseModel):
    """Schema for task update request"""
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    status: Optional[TaskStatus] = None
    due_date: Optional[date] = None

    class Config:
        json_schema_extra = {
            "example": {
                "status": "DONE"
            }
        }


class TaskResponse(BaseModel):
    """Schema for task response"""
    id: int
    title: str
    description: Optional[str]
    status: str
    due_date: Optional[date]
    project_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
