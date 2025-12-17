from sqlalchemy.orm import Session
from fastapi import HTTPException, Depends
from app.models.user import User
from app.schemas.user import UserCreate, UserOut
from app.core.security import hash_password, verify_password
from app.db.session import get_db

class AuthService:
    def __init__(self, db: Session):
        self.db = db

    def register_user(self, user_create: UserCreate) -> UserOut:
        user = User(
            username=user_create.username,
            email=user_create.email,
            hashed_password=hash_password(user_create.password)
        )
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return UserOut.from_orm(user)

    def login_user(self, email: str, password: str) -> UserOut:
        user = self.db.query(User).filter(User.email == email).first()
        if not user or not verify_password(password, user.hashed_password):
            raise HTTPException(status_code=400, detail="Invalid credentials")
        return UserOut.from_orm(user)

def get_auth_service(db: Session = Depends(get_db)) -> AuthService:
    return AuthService(db)