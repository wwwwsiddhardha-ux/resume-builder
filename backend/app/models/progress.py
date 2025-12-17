from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
# FIX APPLIED: Changed 'from backend.app.db.base import Base' to 'from app.db.base import Base'
from app.db.base import Base

class Progress(Base):
    __tablename__ = 'progress'

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    resume_id = Column(Integer, ForeignKey('resumes.id'))
    completion_percentage = Column(Integer, default=0)

    user = relationship("User", back_populates="progress")
    resume = relationship("Resume", back_populates="progress")