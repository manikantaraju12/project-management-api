"""
Validation schemas for project-related requests and responses
"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List


class ProjectCreateRequest(BaseModel):
    """Schema for project creation request"""
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)

    class Config:
        json_schema_extra = {
            "example": {
                "name": "Q4 Planning",
                "description": "Strategic planning for Q4"
            }
        }


class ProjectUpdateRequest(BaseModel):
    """Schema for project update request"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)

    class Config:
        json_schema_extra = {
            "example": {
                "name": "Q4 Planning Updated",
                "description": "Updated description"
            }
        }


class ProjectResponse(BaseModel):
    """Schema for project response"""
    id: int
    name: str
    description: Optional[str]
    owner_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ProjectDetailResponse(ProjectResponse):
    """Extended project response with task count"""
    tasks_count: int = 0

    class Config:
        from_attributes = True
