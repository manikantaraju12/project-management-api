"""
Integration tests for task endpoints
"""
import pytest
from fastapi import status


def test_create_task_success(client, auth_headers, test_project):
    """Test successful task creation"""
    response = client.post(
        f"/api/projects/{test_project.id}/tasks",
        headers=auth_headers,
        json={
            "title": "New Task",
            "description": "A new task",
            "status": "TODO",
            "due_date": "2024-12-31"
        }
    )
    
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["title"] == "New Task"
    assert data["project_id"] == test_project.id
    assert data["status"] == "TODO"


def test_create_task_without_auth(client, test_project):
    """Test task creation without authentication"""
    response = client.post(
        f"/api/projects/{test_project.id}/tasks",
        json={
            "title": "New Task",
            "description": "A task"
        }
    )
    
    assert response.status_code == status.HTTP_403_FORBIDDEN


def test_create_task_empty_title(client, auth_headers, test_project):
    """Test task creation with empty title"""
    response = client.post(
        f"/api/projects/{test_project.id}/tasks",
        headers=auth_headers,
        json={
            "title": "",
            "description": "A task"
        }
    )
    
    assert response.status_code == status.HTTP_400_BAD_REQUEST


def test_create_task_invalid_status(client, auth_headers, test_project):
    """Test task creation with invalid status"""
    response = client.post(
        f"/api/projects/{test_project.id}/tasks",
        headers=auth_headers,
        json={
            "title": "New Task",
            "status": "INVALID_STATUS"
        }
    )
    
    assert response.status_code == status.HTTP_400_BAD_REQUEST


def test_list_tasks(client, auth_headers, test_project, test_task):
    """Test listing tasks in a project"""
    response = client.get(
        f"/api/projects/{test_project.id}/tasks",
        headers=auth_headers
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert len(data) >= 1
    assert any(t["id"] == test_task.id for t in data)


def test_get_task(client, auth_headers, test_task):
    """Test getting a specific task"""
    response = client.get(
        f"/api/tasks/{test_task.id}",
        headers=auth_headers
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["id"] == test_task.id
    assert data["title"] == test_task.title


def test_get_task_not_found(client, auth_headers):
    """Test getting nonexistent task"""
    response = client.get(
        "/api/tasks/999",
        headers=auth_headers
    )
    
    assert response.status_code == status.HTTP_404_NOT_FOUND


def test_update_task(client, auth_headers, test_task):
    """Test updating a task"""
    response = client.put(
        f"/api/tasks/{test_task.id}",
        headers=auth_headers,
        json={
            "title": "Updated Task",
            "status": "IN_PROGRESS"
        }
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["title"] == "Updated Task"
    assert data["status"] == "IN_PROGRESS"


def test_delete_task(client, auth_headers, test_task):
    """Test deleting a task"""
    response = client.delete(
        f"/api/tasks/{test_task.id}",
        headers=auth_headers
    )
    
    assert response.status_code == status.HTTP_204_NO_CONTENT
    
    # Verify task is deleted
    get_response = client.get(
        f"/api/tasks/{test_task.id}",
        headers=auth_headers
    )
    assert get_response.status_code == status.HTTP_404_NOT_FOUND
