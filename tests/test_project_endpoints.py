"""
Integration tests for project endpoints
"""
import pytest
from fastapi import status


def test_create_project_success(client, auth_headers, test_user):
    """Test successful project creation"""
    response = client.post(
        "/api/projects",
        headers=auth_headers,
        json={
            "name": "New Project",
            "description": "A new project"
        }
    )
    
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["name"] == "New Project"
    assert data["description"] == "A new project"
    assert data["owner_id"] == test_user.id


def test_create_project_without_auth(client):
    """Test project creation without authentication"""
    response = client.post(
        "/api/projects",
        json={
            "name": "New Project",
            "description": "A new project"
        }
    )
    
    assert response.status_code == status.HTTP_403_FORBIDDEN


def test_create_project_empty_name(client, auth_headers):
    """Test project creation with empty name"""
    response = client.post(
        "/api/projects",
        headers=auth_headers,
        json={
            "name": "",
            "description": "A project"
        }
    )
    
    assert response.status_code == status.HTTP_400_BAD_REQUEST


def test_list_projects(client, auth_headers, test_project):
    """Test listing projects"""
    response = client.get(
        "/api/projects",
        headers=auth_headers
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert len(data) >= 1
    assert any(p["id"] == test_project.id for p in data)


def test_list_projects_without_auth(client):
    """Test listing projects without authentication"""
    response = client.get("/api/projects")
    
    assert response.status_code == status.HTTP_403_FORBIDDEN


def test_get_project(client, auth_headers, test_project):
    """Test getting a specific project"""
    response = client.get(
        f"/api/projects/{test_project.id}",
        headers=auth_headers
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["id"] == test_project.id
    assert data["name"] == test_project.name


def test_get_project_not_found(client, auth_headers):
    """Test getting nonexistent project"""
    response = client.get(
        "/api/projects/999",
        headers=auth_headers
    )
    
    assert response.status_code == status.HTTP_404_NOT_FOUND


def test_update_project(client, auth_headers, test_project):
    """Test updating a project"""
    response = client.put(
        f"/api/projects/{test_project.id}",
        headers=auth_headers,
        json={
            "name": "Updated Project",
            "description": "Updated description"
        }
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["name"] == "Updated Project"
    assert data["description"] == "Updated description"


def test_delete_project(client, auth_headers, test_project):
    """Test deleting a project"""
    response = client.delete(
        f"/api/projects/{test_project.id}",
        headers=auth_headers
    )
    
    assert response.status_code == status.HTTP_204_NO_CONTENT
    
    # Verify project is deleted
    get_response = client.get(
        f"/api/projects/{test_project.id}",
        headers=auth_headers
    )
    assert get_response.status_code == status.HTTP_404_NOT_FOUND
