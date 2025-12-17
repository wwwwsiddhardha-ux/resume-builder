from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
# FIX 1: Import the Pydantic schemas, NOT the SQLAlchemy model
from app.schemas.progress import ProgressCreate, ProgressUpdate, Progress # Assuming Pydantic schema is named 'Progress'
from app.services.progress_service import ProgressService
from typing import List

router = APIRouter()

# FIX 2: Define a dependency function to correctly instantiate the service with the DB session
def get_progress_service(db: Session = Depends(get_db)) -> ProgressService:
    # Service is now initialized with the required 'db' session
    return ProgressService(db=db)

# Use the Pydantic schema 'Progress' for response_model
@router.post("/", response_model=Progress)
def create_progress(progress: ProgressCreate, service: ProgressService = Depends(get_progress_service)):
    # Assuming the service method is named create_progress
    return service.create_progress(progress=progress)

@router.get("/{progress_id}", response_model=Progress)
def get_progress(progress_id: int, service: ProgressService = Depends(get_progress_service)):
    return service.get_progress(progress_id=progress_id)

@router.put("/{progress_id}", response_model=Progress)
def update_progress(progress_id: int, progress: ProgressUpdate, service: ProgressService = Depends(get_progress_service)):
    return service.update_progress(progress_id=progress_id, progress=progress)

@router.get("/", response_model=List[Progress])
def list_progress(service: ProgressService = Depends(get_progress_service)):
    return service.list_progress()