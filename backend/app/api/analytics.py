from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Dict, Any
from ..db.session import get_db
from ..models.core import User, Upload
from ..models.domain import Question, TopicCluster, Analytics
from ..api.uploads import get_current_user
from ..services.analytics_service import AnalyticsService

router = APIRouter(prefix="/analytics", tags=["analytics"])

@router.get("/summary/{subject}")
def get_subject_summary(subject: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    questions = db.query(Question).join(Upload).filter(
        Upload.user_id == current_user.id,
        Question.subject == subject
    ).all()

    if not questions:
        return {"message": "No data found for this subject"}

    # Convert SQLAlchemy objects to dicts for service
    q_dicts = [
        {
            "detected_topic": q.detected_topic,
            "year": q.year,
            "marks": q.marks
        } for q in questions
    ]

    summary = AnalyticsService.generate_analytics_summary(q_dicts)
    return summary

@router.get("/topics")
def get_topics(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Get all topics/clusters relevant to user's questions
    clusters = db.query(TopicCluster).join(Question).join(Upload).filter(
        Upload.user_id == current_user.id
    ).distinct().all()
    return clusters

@router.get("/topics/{topic_id}/questions")
def get_topic_questions(topic_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    questions = db.query(Question).join(Upload).filter(
        Upload.user_id == current_user.id,
        Question.topic_cluster_id == topic_id
    ).all()
    return questions
