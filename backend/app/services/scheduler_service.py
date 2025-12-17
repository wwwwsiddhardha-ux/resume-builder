from datetime import datetime, timedelta
from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate

class SchedulerService:
    def __init__(self, db: Session):
        self.db = db

    def schedule_task(self, task_data: TaskCreate) -> Task:
        task = Task(**task_data.dict())
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        return task

    def reschedule_task(self, task_id: int, new_due_date: datetime) -> Optional[Task]:
        task = self.db.query(Task).filter(Task.id == task_id).first()
        if task:
            task.due_date = new_due_date
            self.db.commit()
            self.db.refresh(task)
            return task
        return None

    def get_upcoming_tasks(self, days_ahead: int) -> List[Task]:
        upcoming_date = datetime.now() + timedelta(days=days_ahead)
        return self.db.query(Task).filter(Task.due_date <= upcoming_date).all()

    def mark_task_complete(self, task_id: int) -> Optional[Task]:
        task = self.db.query(Task).filter(Task.id == task_id).first()
        if task:
            task.status = 'completed'
            self.db.commit()
            self.db.refresh(task)
            return task
        return None

    def delete_task(self, task_id: int) -> bool:
        task = self.db.query(Task).filter(Task.id == task_id).first()
        if task:
            self.db.delete(task)
            self.db.commit()
            return True
        return False