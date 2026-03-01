"""
学员满意度个人详细表
"""

from sqlalchemy import Column, Integer, String, DateTime, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class StudentSatisfactionDetail(AccountBase):
    __tablename__ = "student_satisfaction_details"
    __table_args__ = (
        UniqueConstraint(
            "campus_name",
            "year",
            "teacher_name",
            "class_name",
            name="uq_student_satisfaction_details_campus_year_teacher_class",
        ),
        {"schema": "academic"},
    )

    class_name = Column(String(100), nullable=False, default='')

    id = Column(Integer, primary_key=True, autoincrement=True)
    campus_name = Column(String(100), nullable=False)
    year = Column(Integer, nullable=False, default=2025)
    teacher_name = Column(String(100), nullable=False)
    rows = Column(JSONB, nullable=False, default=list)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)
