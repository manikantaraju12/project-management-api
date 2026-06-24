"""
Unit tests for project service
"""
import pytest
from src.services.project import ProjectService
from src.utils.exceptions import NotFoundException, AuthorizationException, ValidationException


def test_create_project_success(db_session, test_user):
    """Test successful project creation"""
    project_service = ProjectService(db_session)
    
    project = project_service.create_project(
        owner_id=test_user.id,
        name="New Project",
        description="A new project"
    )
    
    assert project is not None
    assert project.name == "New Project"
    assert project.description == "A new project"
    assert project.owner_id == test_user.id


def test_create_project_empty_name(db_session, test_user):
    """Test project creation with empty name"""
    project_service = ProjectService(db_session)
    
    with pytest.raises(ValidationException):
        project_service.create_project(test_user.id, "", None)


def test_create_project_nonexistent_owner(db_session):
    """Test project creation with nonexistent owner"""
    project_service = ProjectService(db_session)
    
    with pytest.raises(NotFoundException):
        project_service.create_project(999, "Project", None)


def test_list_projects(db_session, test_user, test_project):
    """Test listing user's projects"""
    project_service = ProjectService(db_session)
    
    projects = project_service.list_projects(test_user.id)
    
    assert len(projects) >= 1
    assert test_project in projects


def test_list_projects_empty(db_session, test_user):
    """Test listing projects for user with no projects"""
    project_service = ProjectService(db_session)
    
    projects = project_service.list_projects(test_user.id)
    
    assert len(projects) == 0


def test_get_project(db_session, test_project):
    """Test getting project by ID"""
    project_service = ProjectService(db_session)
    
    project = project_service.get_project(test_project.id)
    
    assert project is not None
    assert project.id == test_project.id
    assert project.name == test_project.name


def test_get_project_not_found(db_session):
    """Test getting nonexistent project"""
    project_service = ProjectService(db_session)
    
    with pytest.raises(NotFoundException):
        project_service.get_project(999)


def test_get_project_with_owner_check_success(db_session, test_user, test_project):
    """Test getting project with owner verification (success)"""
    project_service = ProjectService(db_session)
    
    project = project_service.get_project_with_owner_check(
        test_project.id,
        test_user.id
    )
    
    assert project is not None
    assert project.id == test_project.id


def test_get_project_with_owner_check_unauthorized(db_session, test_project):
    """Test getting project with owner verification (unauthorized)"""
    project_service = ProjectService(db_session)
    
    with pytest.raises(AuthorizationException):
        project_service.get_project_with_owner_check(test_project.id, 999)


def test_update_project(db_session, test_user, test_project):
    """Test updating project"""
    project_service = ProjectService(db_session)
    
    updated_project = project_service.update_project(
        test_project.id,
        test_user.id,
        name="Updated Project",
        description="Updated description"
    )
    
    assert updated_project is not None
    assert updated_project.name == "Updated Project"
    assert updated_project.description == "Updated description"


def test_update_project_unauthorized(db_session, test_project):
    """Test updating project without authorization"""
    project_service = ProjectService(db_session)
    
    with pytest.raises(AuthorizationException):
        project_service.update_project(test_project.id, 999, name="Updated")


def test_delete_project(db_session, test_user, test_project):
    """Test deleting project"""
    project_service = ProjectService(db_session)
    
    success = project_service.delete_project(test_project.id, test_user.id)
    
    assert success is True
    
    # Verify project is deleted
    with pytest.raises(NotFoundException):
        project_service.get_project(test_project.id)


def test_delete_project_unauthorized(db_session, test_project):
    """Test deleting project without authorization"""
    project_service = ProjectService(db_session)
    
    with pytest.raises(AuthorizationException):
        project_service.delete_project(test_project.id, 999)
