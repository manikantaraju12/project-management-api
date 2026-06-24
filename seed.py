"""
Database initialization with test data
"""
from src.database import SessionLocal
from src.models import User, Project, Task, TaskStatus
from src.utils.auth import hash_password
import logging

logger = logging.getLogger(__name__)


def seed_database():
    """Seed database with test data"""
    db = SessionLocal()
    
    try:
        # Check if test user already exists
        existing_user = db.query(User).filter(User.email == "test@example.com").first()
        if existing_user:
            logger.info("Test user already exists")
            return
        
        # Create test user
        test_user = User(
            email="test@example.com",
            password_hash=hash_password("testpass123")
        )
        db.add(test_user)
        db.flush()
        
        # Create test project
        test_project = Project(
            name="Sample Project",
            description="This is a sample project for testing",
            owner_id=test_user.id
        )
        db.add(test_project)
        db.flush()
        
        # Create test tasks
        test_tasks = [
            Task(
                title="Setup API",
                description="Initial API setup and configuration",
                status=TaskStatus.DONE,
                project_id=test_project.id
            ),
            Task(
                title="Create database models",
                description="Define ORM models for users, projects, and tasks",
                status=TaskStatus.DONE,
                project_id=test_project.id
            ),
            Task(
                title="Implement authentication",
                description="Add JWT-based authentication",
                status=TaskStatus.IN_PROGRESS,
                project_id=test_project.id
            ),
            Task(
                title="Add API documentation",
                description="Create comprehensive API documentation",
                status=TaskStatus.TODO,
                project_id=test_project.id
            )
        ]
        db.add_all(test_tasks)
        db.commit()
        
        logger.info("Database seeded successfully")
        logger.info(f"Test user: test@example.com / testpass123")
        logger.info(f"Test project: Sample Project (ID: {test_project.id})")
        logger.info(f"Test tasks created: {len(test_tasks)}")
        
    except Exception as e:
        logger.error(f"Error seeding database: {str(e)}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
