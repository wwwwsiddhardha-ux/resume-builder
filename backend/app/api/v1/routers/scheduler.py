from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
# Import schemas and service directly
# NOTE: Assuming the correct Pydantic schema name is 'Scheduler' and 'TaskCreate' is available
from app.schemas.scheduler import SchedulerCreate, SchedulerUpdate, Scheduler
from app.schemas.task import TaskCreate # Assuming TaskCreate is needed for schedule_task
from app.services.scheduler_service import SchedulerService
from typing import List

router = APIRouter()

# FIX: Define the dependency function directly in the router file to resolve NameError
def get_scheduler_service(db: Session = Depends(get_db)) -> SchedulerService:
    # Service is initialized with the required 'db' session
    return SchedulerService(db=db)

# --- Router Endpoints ---

@router.post("/", response_model=Scheduler)
def create_schedule(schedule: SchedulerCreate, service: SchedulerService = Depends(get_scheduler_service)):
    return service.create_schedule(schedule=schedule)

@router.get("/{schedule_id}", response_model=Scheduler)
def get_schedule(schedule_id: int, service: SchedulerService = Depends(get_scheduler_service)):
    return service.get_schedule(schedule_id=schedule_id)

@router.put("/{schedule_id}", response_model=Scheduler)
def update_schedule(schedule_id: int, schedule: SchedulerUpdate, service: SchedulerService = Depends(get_scheduler_service)):
    return service.update_schedule(schedule_id=schedule_id, schedule=schedule)

@router.delete("/{schedule_id}")
def delete_schedule(schedule_id: int, service: SchedulerService = Depends(get_scheduler_service)):
    service.delete_schedule(schedule_id=schedule_id)
    return {"message": "Schedule deleted successfully."}

@router.get("/", response_model=List[Scheduler])
def list_schedules(service: SchedulerService = Depends(get_scheduler_service)):
    return service.list_schedules()

# NOTE: The following function was inferred from the traceback, ensure it has the correct arguments
@router.post("/task/{task_id}", response_model=Scheduler)
async def schedule_task(
    task_id: int, 
    task_data: TaskCreate, # Assumed TaskCreate is the body schema
    service: SchedulerService = Depends(get_scheduler_service)
):
    # Example call; check your service for the actual method signature
    return service.schedule_task(task_id=task_id, task_data=task_data)