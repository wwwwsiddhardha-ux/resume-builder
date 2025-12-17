from sqlalchemy.orm import Session
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate

class TaskService:
    def __init__(self, db: Session):
        self.db = db

    def create_task(self, task: TaskCreate, user_id: int) -> Task:
        db_task = Task(**task.dict(), user_id=user_id)
        self.db.add(db_task)
        self.db.commit()
        self.db.refresh(db_task)
        return db_task

    def get_task(self, task_id: int) -> Task:
        return self.db.query(Task).filter(Task.id == task_id).first()

    def update_task(self, task_id: int, task: TaskUpdate) -> Task:
        db_task = self.get_task(task_id)
        if db_task:
            for key, value in task.dict(exclude_unset=True).items():
                setattr(db_task, key, value)
            self.db.commit()
            self.db.refresh(db_task)
        return db_task

    def delete_task(self, task_id: int) -> bool:
        db_task = self.get_task(task_id)
        if db_task:
            self.db.delete(db_task)
            self.db.commit()
            return True
        return False

    def get_all_tasks(self, user_id: int):
        return self.db.query(Task).filter(Task.user_id == user_id).all()