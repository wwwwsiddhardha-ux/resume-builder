from fastapi import FastAPI, Depends
from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from db_config import Base, engine, SessionLocal
from sqlalchemy.orm import Session
import datetime

# simple models (kept local to avoid repo import issues)
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    full_name = Column(String, nullable=True)

class Resume(Base):
    __tablename__ = "resumes"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String, default="My Resume")
    summary = Column(Text, nullable=True)

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String, nullable=False)
    status = Column(String, default="pending")

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Resume Builder (dev)")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "Resume Builder dev server running"}

@app.post("/init-sample")
def init_sample(db: Session = Depends(get_db)):
    u = User(email="test@example.com", full_name="Test User")
    db.add(u); db.commit(); db.refresh(u)
    r = Resume(user_id=u.id, title="Test Resume", summary="Sample summary")
    db.add(r)
    t = Task(user_id=u.id, title="Fill experience")
    db.add(t)
    db.commit()
    return {"user_id": u.id}

@app.get("/api/users")
def list_users(db: Session = Depends(get_db)):
    return db.query(User).all()

@app.get("/api/resumes")
def list_resumes(db: Session = Depends(get_db)):
    return db.query(Resume).all()

@app.get("/api/tasks")
def list_tasks(db: Session = Depends(get_db)):
    return db.query(Task).all()