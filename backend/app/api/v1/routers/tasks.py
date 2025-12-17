from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
# NOTE: Assuming the correct schema name is 'Task' after the previous errors.
from app.schemas.task import TaskCreate, TaskUpdate, Task # Using 'Task'
from app.services.task_service import TaskService
from typing import List

router = APIRouter()

# FIX: Define a dependency function to correctly instantiate the service with the DB session
def get_task_service(db: Session = Depends(get_db)) -> TaskService:
    # Service is now initialized with the required 'db' session
    return TaskService(db=db)

# FIX: Remove the crashing line: task_service = TaskService()

@router.post("/", response_model=Task)
def create_task(task: TaskCreate, service: TaskService = Depends(get_task_service)):
    # Call method on the injected service instance
    return service.create_task(task=task)

@router.get("/{task_id}", response_model=Task)
def get_task(task_id: int, service: TaskService = Depends(get_task_service)):
    return service.get_task(task_id=task_id)

@router.put("/{task_id}", response_model=Task)
def update_task(task_id: int, task: TaskUpdate, service: TaskService = Depends(get_task_service)):
    return service.update_task(task_id=task_id, task=task)

@router.delete("/{task_id}")
def delete_task(task_id: int, service: TaskService = Depends(get_task_service)):
    service.delete_task(task_id=task_id)
    return {"message": "Task deleted successfully."}

@router.get("/", response_model=List[Task])
def list_tasks(service: TaskService = Depends(get_task_service)):
    return service.list_tasks()