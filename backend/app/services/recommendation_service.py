from sqlalchemy.orm import Session
from app.models.recommendation import Recommendation
from app.schemas.recommendation import RecommendationCreate, RecommendationUpdate

class RecommendationService:
    def __init__(self, db: Session):
        self.db = db

    def get_recommendations(self, user_id: int):
        return self.db.query(Recommendation).filter(Recommendation.user_id == user_id).all()

    def create_recommendation(self, recommendation: RecommendationCreate):
        db_recommendation = Recommendation(**recommendation.dict())
        self.db.add(db_recommendation)
        self.db.commit()
        self.db.refresh(db_recommendation)
        return db_recommendation

    def update_recommendation(self, recommendation_id: int, recommendation: RecommendationUpdate):
        db_recommendation = self.db.query(Recommendation).filter(Recommendation.id == recommendation_id).first()
        if db_recommendation:
            for key, value in recommendation.dict(exclude_unset=True).items():
                setattr(db_recommendation, key, value)
            self.db.commit()
            self.db.refresh(db_recommendation)
            return db_recommendation
        return None

    def delete_recommendation(self, recommendation_id: int):
        db_recommendation = self.db.query(Recommendation).filter(Recommendation.id == recommendation_id).first()
        if db_recommendation:
            self.db.delete(db_recommendation)
            self.db.commit()
            return db_recommendation
        return None