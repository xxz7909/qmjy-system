"""
Model for class press interview scores
"""

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class PressInterviewScore(AccountBase):
    __tablename__ = "press_interview_scores"
    __table_args__ = {"schema": "academic"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    campus_name = Column(String(100), nullable=False)
    major_name = Column(String(100), nullable=False)
    class_name = Column(String(100), nullable=False)
    course_name = Column(String(100), nullable=False)
    instructor_name = Column(String(100), nullable=False)
    student_id = Column(String(100), nullable=False)
    student_name = Column(String(100), nullable=False)
    project_scores = Column(JSONB, nullable=False, default=dict)
    header_config = Column(JSONB, nullable=True, default=dict)  # 表头配置：{project_number: {instructor1: "...", instructor2: "...", ...}}
    year = Column(Integer, nullable=False)
    month = Column(Integer, nullable=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)
