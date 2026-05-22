from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Float, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base

class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    upload_id = Column(Integer, ForeignKey("uploads.id"))
    subject = Column(String)
    year = Column(Integer)
    section = Column(String)
    question_number = Column(String)
    marks = Column(Float)
    raw_text = Column(Text)
    cleaned_text = Column(Text)
    detected_topic = Column(String)
    embedding_vector = Column(JSON) # Store as list of floats
    topic_cluster_id = Column(Integer, ForeignKey("topic_clusters.id"), nullable=True)

    upload = relationship("Upload", back_populates="questions")
    topic_cluster = relationship("TopicCluster", back_populates="questions")

class TopicCluster(Base):
    __tablename__ = "topic_clusters"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True)
    summary = Column(Text)
    keywords = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    questions = relationship("Question", back_populates="topic_cluster")

class Analytics(Base):
    __tablename__ = "analytics"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    subject = Column(String)
    data = Column(JSON) # Store aggregated analytics like frequency, trends, etc.
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
