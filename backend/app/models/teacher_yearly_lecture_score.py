"""
教员年度听课打分表
"""

from sqlalchemy import Column, Integer, String, Date, DateTime, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class TeacherYearlyLectureScore(AccountBase):
    __tablename__ = "teacher_yearly_lecture_scores"
    __table_args__ = {"schema": "academic"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    date = Column(Date, nullable=False, comment="听课日期")
    class_name = Column(String(100), nullable=False, comment="班级名称")
    course_content = Column(String(200), nullable=False, comment="授课内容")
    teacher_name = Column(String(100), nullable=False, comment="授课教员")
    total_score = Column(Integer, nullable=False, default=0, comment="总分")
    suggestions = Column(Text, nullable=True, comment="意见和建议")
    scores = Column(JSONB, nullable=False, default=list, comment="评分明细，JSONB格式")
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

