from pydantic import BaseModel
from typing import Optional, List

# Base schema for data fields
class SchedulerBase(BaseModel):
    # Add necessary fields for scheduling logic (e.g., date, status, notes)
    scheduled_date: str
    status: Optional[str] = "Pending"
    notes: Optional[str] = None
    
# Schema for creating a new schedule entry
class SchedulerCreate(SchedulerBase):
    pass

# Schema for updating a schedule entry
class SchedulerUpdate(SchedulerBase):
    pass

# Schema for the user object as retrieved from the database (response model)
class Scheduler(SchedulerBase):
    id: int
    
    class Config:
        # Pydantic V2 configuration fix
        from_attributes = True