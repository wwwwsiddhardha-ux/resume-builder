from sqlalchemy.orm import Session
from app.models.progress import Progress
from app.schemas.progress import ProgressCreate, ProgressUpdate

class ProgressService:
    def __init__(self, db: Session):
        self.db = db

    def create_progress(self, progress_data: ProgressCreate):
        progress = Progress(**progress_data.dict())
        self.db.add(progress)
        self.db.commit()
        self.db.refresh(progress)
        return progress

    def get_progress(self, user_id: int):
        return self.db.query(Progress).filter(Progress.user_id == user_id).first()

    def update_progress(self, user_id: int, progress_data: ProgressUpdate):
        progress = self.db.query(Progress).filter(Progress.user_id == user_id).first()
        if progress:
            for key, value in progress_data.dict(exclude_unset=True).items():
                setattr(progress, key, value)
            self.db.commit()
            self.db.refresh(progress)
        return progress

    def calculate_completion_percentage(self, user_id: int):
        progress = self.get_progress(user_id)
        if progress:
            total_sections = 5  # Example total sections in a resume
            completed_sections = sum([1 for section in [progress.experience, progress.education, progress.skills] if section])
            return (completed_sections / total_sections) * 100
        return 0