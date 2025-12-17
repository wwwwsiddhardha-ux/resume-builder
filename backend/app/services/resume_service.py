from sqlalchemy.orm import Session
from app.models.resume import Resume
from app.schemas.resume import ResumeCreate, ResumeUpdate

class ResumeService:
    def __init__(self, db: Session):
        self.db = db

    def create_resume(self, resume_data: ResumeCreate, user_id: int) -> Resume:
        new_resume = Resume(**resume_data.dict(), user_id=user_id)
        self.db.add(new_resume)
        self.db.commit()
        self.db.refresh(new_resume)
        return new_resume

    def get_resume(self, resume_id: int) -> Resume:
        return self.db.query(Resume).filter(Resume.id == resume_id).first()

    def update_resume(self, resume_id: int, resume_data: ResumeUpdate) -> Resume:
        resume = self.get_resume(resume_id)
        if resume:
            for key, value in resume_data.dict(exclude_unset=True).items():
                setattr(resume, key, value)
            self.db.commit()
            self.db.refresh(resume)
        return resume

    def delete_resume(self, resume_id: int) -> bool:
        resume = self.get_resume(resume_id)
        if resume:
            self.db.delete(resume)
            self.db.commit()
            return True
        return False

    def get_user_resumes(self, user_id: int):
        return self.db.query(Resume).filter(Resume.user_id == user_id).all()