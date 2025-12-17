from sqlalchemy import Column, Integer, String, ForeignKey, Text # FIX: Added Text
from sqlalchemy.orm import relationship
from ..db.base import Base

class Recommendation(Base):
    __tablename__ = "recommendations"

    id = Column(Integer, primary_key=True, index=True)
    template = Column(String, index=True)
    skills = Column(Text) # Error line fixed

    user_id = Column(Integer, ForeignKey("users.id"))
    user = relationship("User", back_populates="recommendations")