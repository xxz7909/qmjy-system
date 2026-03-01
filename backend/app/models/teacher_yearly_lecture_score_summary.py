"""
教员年度听课打分汇总表
"""

from sqlalchemy import Column, Integer, String, DateTime, Numeric
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class TeacherYearlyLectureScoreSummary(AccountBase):
    __tablename__ = "teacher_yearly_lecture_score_summaries"
    __table_args__ = {"schema": "academic"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    campus_name = Column(String(50), nullable=True, comment="校区名称")
    year = Column(Integer, nullable=False, comment="年份")
    summary_data = Column(JSONB, nullable=False, default=list, comment="汇总数据，JSONB格式，包含教员每月的分数")
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

