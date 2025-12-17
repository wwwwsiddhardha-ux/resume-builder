from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
# CHANGE THIS LINE to import the settings object instead of a direct variable
from app.core.config import settings

# Use the settings object to access the URL
engine = create_engine(settings.DATABASE_URL) 
SessionLocal = scoped_session(sessionmaker(autocommit=False, autoflush=False, bind=engine))

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()