from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
# FINAL FIX: Change import to the correct schema name, Resume
from app.schemas.resume import ResumeCreate, ResumeUpdate, Resume # Corrected to Resume
from app.services.resume_service import ResumeService
from typing import List

router = APIRouter()

# Define a dependency function to correctly instantiate the service with the DB session
def get_resume_service(db: Session = Depends(get_db)) -> ResumeService:
    # Assuming ResumeService requires the 'db' argument in its constructor
    return ResumeService(db=db) 

# Update all response_model instances to use Resume
@router.post("/", response_model=Resume)
def create_resume(resume: ResumeCreate, service: ResumeService = Depends(get_resume_service)):
    return service.create_resume(resume=resume)

@router.get("/{resume_id}", response_model=Resume)
def get_resume(resume_id: int, service: ResumeService = Depends(get_resume_service)):
    return service.get_resume(resume_id=resume_id)

@router.put("/{resume_id}", response_model=Resume)
def update_resume(resume_id: int, resume: ResumeUpdate, service: ResumeService = Depends(get_resume_service)):
    return service.update_resume(resume_id=resume_id, resume=resume)

@router.delete("/{resume_id}")
def delete_resume(resume_id: int, service: ResumeService = Depends(get_resume_service)):
    service.delete_resume(resume_id=resume_id)
    return {"message": "Resume deleted successfully."}

@router.get("/", response_model=List[Resume])
def list_resumes(service: ResumeService = Depends(get_resume_service)):
    return service.list_resumes()