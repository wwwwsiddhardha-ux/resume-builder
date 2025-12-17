from pydantic import BaseModel
from typing import Optional

# Base schema reflecting the model fields
class RecommendationBase(BaseModel):
    template: Optional[str] = None
    skills: Optional[str] = None
    
# Schema for creating a new recommendation entry
class RecommendationCreate(RecommendationBase):
    pass

# Schema for updating a recommendation entry
class RecommendationUpdate(RecommendationBase):
    pass

# Schema for the object as retrieved from the database (response model)
class RecommendationSchema(RecommendationBase):
    id: int
    user_id: int
    
    class Config:
        # Pydantic V2 configuration fix
        from_attributes = True