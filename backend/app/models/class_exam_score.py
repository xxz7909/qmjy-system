"""
Model for class exam scores
"""

from sqlalchemy import Column, Integer, String, Date, DateTime
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class ClassExamScore(AccountBase):
    __tablename__ = "class_exam_scores"
    __table_args__ = {"schema": "academic"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    campus_name = Column(String(100), nullable=False)
    major_name = Column(String(100), nullable=False)
    class_name = Column(String(100), nullable=False)
    course_name = Column(String(100), nullable=False)
    instructor_name = Column(String(100), nullable=False)
    first_exam_date = Column(Date, nullable=True)
    makeup_exam_date = Column(Date, nullable=True)
    class_size = Column(Integer, nullable=False, default=0)
    pass_count = Column(Integer, nullable=False, default=0)
    scores_first = Column(JSONB, nullable=False, default=dict)
    scores_makeup = Column(JSONB, nullable=False, default=dict)
    scores_final = Column(JSONB, nullable=False, default=dict)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)
