from pydantic import BaseModel, EmailStr
from typing import Optional

# Base schema for creating a new user (used in registration)
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

# Schema for updating user data
class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None

# Schema for the user object as retrieved from the database
class UserInDB(BaseModel):
    id: int
    username: str
    email: EmailStr

    class Config:
        # Pydantic V2 configuration change: 'orm_mode' is renamed to 'from_attributes'
        from_attributes = True

# Schema for user data returned in API responses (UserOut)
class UserOut(BaseModel):
    id: int
    username: str
    email: EmailStr

    class Config:
        # Pydantic V2 configuration change: 'orm_mode' is renamed to 'from_attributes'
        from_attributes = True