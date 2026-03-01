"""
Model for class project grade register
"""

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class ProjectGradeRegister(AccountBase):
    __tablename__ = "project_grade_registers"
    __table_args__ = {"schema": "academic"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    campus_name = Column(String(100), nullable=False)
    major_name = Column(String(100), nullable=False)
    class_name = Column(String(100), nullable=False)
    course_name = Column(String(100), nullable=False)
    teacher_name = Column(String(100), nullable=False)
    project_count = Column(Integer, nullable=False, default=0)
    class_size = Column(Integer, nullable=False, default=0)
    actual_submissions = Column(Integer, nullable=False, default=0)
    pass_count = Column(Integer, nullable=False, default=0)
    project_names = Column(JSONB, nullable=False, default=list)
    project_attempt_dates = Column(JSONB, nullable=False, default=list)
    rater_names = Column(JSONB, nullable=False, default=list)
    students = Column(JSONB, nullable=False, default=list)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)
