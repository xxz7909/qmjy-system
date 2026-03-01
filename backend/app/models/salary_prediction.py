"""
Salary prediction sheet for classes
"""

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class SalaryPrediction(AccountBase):
    __tablename__ = "salary_predictions"
    __table_args__ = {"schema": "academic"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    campus_name = Column(String(100), nullable=False)
    major_name = Column(String(100), nullable=False)
    class_name = Column(String(100), nullable=False)
    class_teacher_name = Column(String(100), nullable=True)
    reinforcement_teacher_name = Column(String(100), nullable=True)
    records = Column(JSONB, nullable=False, default=list)
    exam_headers = Column(JSONB, nullable=False, default=list)
    project_pairs = Column(JSONB, nullable=False, default=list)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)
