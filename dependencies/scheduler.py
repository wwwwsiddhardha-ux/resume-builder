from fastapi import Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.services.scheduler_service import SchedulerService

def get_scheduler_service(db: Session = Depends(get_db)) -> SchedulerService:
    """Temporary stub to satisfy the import and prevent a crash."""
    # Assuming SchedulerService requires the 'db' argument in its constructor
    return SchedulerService(db=db)