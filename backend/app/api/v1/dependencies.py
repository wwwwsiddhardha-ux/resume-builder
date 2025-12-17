from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.session import get_db
from ..models.user import User
from ..core.security import verify_token

def get_current_user(token: str = Depends(verify_token), db: Session = Depends(get_db)) -> User:
    user = db.query(User).filter(User.id == token.user_id).first()
    if not user:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")
    return user

def get_db_session() -> Session:
    db = get_db()
    try:
        yield db
    finally:
        db.close()