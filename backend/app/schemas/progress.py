from pydantic import BaseModel
from typing import Optional

class ProgressBase(BaseModel):
    user_id: int
    resume_id: int
    completion_percentage: float
    missing_sections: Optional[list[str]] = None

class ProgressCreate(ProgressBase):
    pass

class ProgressUpdate(ProgressBase):
    pass

class Progress(ProgressBase):
    id: int

    class Config:
        orm_mode = True