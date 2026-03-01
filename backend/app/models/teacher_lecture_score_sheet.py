"""
校区教员听课成绩表（月度明细）
"""

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class TeacherLectureScoreSheet(AccountBase):
    __tablename__ = "teacher_lecture_score_sheets"
    __table_args__ = {"schema": "academic"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    campus_name = Column(String(100), nullable=False, comment="校区")
    teacher_name = Column(String(100), nullable=False, comment="教员姓名")
    year = Column(Integer, nullable=False, comment="年份")
    rows = Column(JSONB, nullable=False, default=list, comment="评分明细行（包含1-12月与平均分）")
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)
