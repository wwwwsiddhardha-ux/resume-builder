from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.recommendation import Recommendation
from app.schemas.recommendation import RecommendationSchema
from app.services.recommendation_service import RecommendationService

router = APIRouter()


@router.get("/recommendations", response_model=list[RecommendationSchema])
def get_recommendations(db: Session = Depends(get_db)):
    return recommendation_service.get_recommendations(db)

@router.post("/recommendations", response_model=RecommendationSchema)
def create_recommendation(recommendation: RecommendationSchema, db: Session = Depends(get_db)):
    return recommendation_service.create_recommendation(recommendation, db)

@router.delete("/recommendations/{recommendation_id}", response_model=dict)
def delete_recommendation(recommendation_id: int, db: Session = Depends(get_db)):
    return recommendation_service.delete_recommendation(recommendation_id, db)