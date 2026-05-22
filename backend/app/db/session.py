import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from ..models.base import Base

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://examiq:examiq@db:5432/examiq")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    # This will create tables if they don't exist
    from ..models.core import User, Upload
    from ..models.domain import Question, TopicCluster, Analytics
    Base.metadata.create_all(bind=engine)
