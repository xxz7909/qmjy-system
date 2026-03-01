"""Reputation self check model"""

from sqlalchemy import Column, Integer, String, DateTime, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class ReputationSelfCheck(AccountBase):
    __tablename__ = "reputation_self_checks"
    __table_args__ = (
        UniqueConstraint(
            "campus_name", "teacher_name", "year", "month", name="uq_reputation_self_check"
        ),
        {"schema": "academic"},
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    campus_name = Column(String(100), nullable=False)
    teacher_name = Column(String(100), nullable=False)
    year = Column(Integer, nullable=False)
    month = Column(Integer, nullable=False)
    daily_data = Column(JSONB, nullable=False, default=dict)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    def __repr__(self) -> str:  # pragma: no cover
        return (
            f"<ReputationSelfCheck(campus={self.campus_name}, teacher={self.teacher_name}, "
            f"period={self.year}-{self.month})>"
        )
