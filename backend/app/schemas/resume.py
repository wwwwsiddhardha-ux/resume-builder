from pydantic import BaseModel
from typing import List, Optional

class ResumeBase(BaseModel):
    title: str
    summary: Optional[str] = None
    experience: List[str] = []
    education: List[str] = []
    skills: List[str] = []

class ResumeCreate(ResumeBase):
    pass

class ResumeUpdate(ResumeBase):
    pass

class Resume(ResumeBase):
    id: int

    class Config:
        # Pydantic V2 FIX: 'orm_mode' is renamed to 'from_attributes'
        from_attributes = True