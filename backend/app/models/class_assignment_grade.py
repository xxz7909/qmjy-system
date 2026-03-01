"""
班作业成绩表
"""

from sqlalchemy import Column, Integer, String, Date, DateTime, Numeric
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class ClassAssignmentGrade(AccountBase):
    __tablename__ = "class_assignment_grades"
    __table_args__ = {"schema": "academic"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    campus_name = Column(String(100), nullable=False)
    major_name = Column(String(100), nullable=False)
    class_name = Column(String(100), nullable=False)
    course_name = Column(String(100), nullable=False)
    teacher_name = Column(String(100), nullable=False)
    class_size = Column(Integer, nullable=False, default=0)
    assignment_count = Column(Integer, nullable=False, default=0)
    expected_submit = Column(Integer, nullable=False, default=0)
    actual_submit = Column(Integer, nullable=False, default=0)
    unsubmitted_count = Column(Integer, nullable=False, default=0)
    pass_count = Column(Integer, nullable=False, default=0)
    submit_rate = Column(Numeric(6, 2), nullable=False, default=0)
    pass_rate = Column(Numeric(6, 2), nullable=False, default=0)
    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)
    records = Column(JSONB, nullable=False, default=list)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)
