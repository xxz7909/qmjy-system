"""
Student interview record model
"""

from sqlalchemy import Column, Integer, String, Date, DateTime, Text
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class StudentInterviewRecord(AccountBase):
    """学员访谈记录表"""

    __tablename__ = "student_interview_records"
    __table_args__ = {"schema": "academic"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    campus_name = Column(String(100), nullable=False, comment="校区名称")
    class_code = Column(String(50), nullable=False, comment="班级编码")
    class_name = Column(String(100), nullable=True, comment="班级名称")
    student_name = Column(String(100), nullable=False, comment="学员姓名")
    student_id = Column(String(100), nullable=True, comment="学员编号")
    interviewer = Column(String(100), nullable=False, comment="访谈人")
    month = Column(Integer, nullable=False, comment="访谈月份")
    year = Column(Integer, nullable=False, comment="访谈年份")
    content = Column(Text, nullable=False, comment="访谈内容")
    interview_date = Column(Date, nullable=False, comment="访谈日期")
    major_name = Column(String(100), nullable=True, comment="专业名称")
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(
        DateTime, server_default=func.now(), onupdate=func.now(), nullable=False
    )

    def __repr__(self) -> str:  # pragma: no cover - debug helper
        return (
            f"<StudentInterviewRecord(campus={self.campus_name}, class={self.class_code}, "
            f"student={self.student_name}, date={self.interview_date})>"
        )
