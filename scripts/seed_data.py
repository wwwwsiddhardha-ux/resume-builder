from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.app.db.base import Base
from backend.app.models.user import User
from backend.app.models.resume import Resume
from backend.app.models.task import Task
from backend.app.db.session import get_db

DATABASE_URL = "postgresql://username:password@localhost:5432/resume_builder"

def seed_data():
    engine = create_engine(DATABASE_URL)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()

    # Create all tables
    Base.metadata.create_all(bind=engine)

    # Seed users
    user1 = User(username="john_doe", email="john@example.com", hashed_password="hashed_password_1")
    user2 = User(username="jane_doe", email="jane@example.com", hashed_password="hashed_password_2")

    db.add(user1)
    db.add(user2)

    # Seed resumes
    resume1 = Resume(user_id=1, experience="5 years in software development", education="BSc in Computer Science")
    resume2 = Resume(user_id=2, experience="3 years in graphic design", education="BA in Arts")

    db.add(resume1)
    db.add(resume2)

    # Seed tasks
    task1 = Task(user_id=1, title="Update resume", description="Add recent projects", due_date="2023-12-01", status="pending")
    task2 = Task(user_id=2, title="Prepare for interview", description="Research the company", due_date="2023-11-15", status="pending")

    db.add(task1)
    db.add(task2)

    db.commit()
    db.close()

if __name__ == "__main__":
    seed_data()