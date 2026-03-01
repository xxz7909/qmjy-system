"""
Model for daily new student arrangements
"""

from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    DateTime,
    Numeric,
    Text,
    Index,
)
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class NewStudentArrangement(AccountBase):
    __tablename__ = "new_student_arrangements"
    __table_args__ = (
        Index(
            "ix_academic_new_student_arrangements_campus",
            "campus",
            postgresql_using="btree",
        ),
        {"schema": "academic"},
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    student_name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False, default=0)
    gender = Column(String(10), nullable=False)
    major = Column(String(100), nullable=False)
    duration = Column(String(50), nullable=False)
    concerns = Column(Text, nullable=True)
    receivable_amount = Column(Numeric(12, 2), nullable=False, default=0)
    received_amount = Column(Numeric(12, 2), nullable=False, default=0)
    owed_amount = Column(Numeric(12, 2), nullable=False, default=0)
    expected_payment_date = Column(Date, nullable=True)
    teaching_content = Column(Text, nullable=True)
    teaching_location = Column(String(200), nullable=True)
    enrollment_date = Column(Date, nullable=False)
    class_days = Column(Integer, nullable=False, default=0)
    planner = Column(String(100), nullable=True)
    homeroom_teacher = Column(String(100), nullable=True)
    instructor = Column(String(100), nullable=True)
    notes = Column(Text, nullable=True)
    recorder = Column(String(100), nullable=True)
    record_time = Column(DateTime, server_default=func.now(), nullable=False)
    arrangement_date = Column(Date, nullable=False)
    campus = Column(String(100), nullable=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(
        DateTime, server_default=func.now(), onupdate=func.now(), nullable=False
    )

    def __repr__(self) -> str:  # pragma: no cover
        return (
            f"<NewStudentArrangement(student={self.student_name}, date={self.arrangement_date})>"
        )
