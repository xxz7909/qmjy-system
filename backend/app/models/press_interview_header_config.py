"""
Model for press interview header configuration
"""
from sqlalchemy import Column, Integer, String, DateTime, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class PressInterviewHeaderConfig(AccountBase):
    __tablename__ = "press_interview_header_configs"
    __table_args__ = (
        UniqueConstraint("campus_name", "class_name", "project_number", name="uq_header_config"),
        {"schema": "academic"},
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    campus_name = Column(String(100), nullable=False)
    class_name = Column(String(100), nullable=False)
    project_number = Column(Integer, nullable=False)
    header_config = Column(JSONB, nullable=False, default=dict)  # {instructor1: "张建新评分", instructor2: "...", ...}
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)
