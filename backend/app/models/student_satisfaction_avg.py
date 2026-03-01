"""
学员满意度平均视图（v_student_satisfaction_avg）
"""

from sqlalchemy import Column, Integer, String, Numeric

from app.models.user import Base as AccountBase


class StudentSatisfactionAvg(AccountBase):
    __tablename__ = "v_student_satisfaction_avg"
    __table_args__ = {"schema": "academic"}

    campus_name = Column(String(100), primary_key=True)
    year = Column(Integer, primary_key=True)
    teacher_name = Column(String(100), primary_key=True)
    m1 = Column(Numeric(6, 2), nullable=True)
    m2 = Column(Numeric(6, 2), nullable=True)
    m3 = Column(Numeric(6, 2), nullable=True)
    m4 = Column(Numeric(6, 2), nullable=True)
    m5 = Column(Numeric(6, 2), nullable=True)
    m6 = Column(Numeric(6, 2), nullable=True)
    m7 = Column(Numeric(6, 2), nullable=True)
    m8 = Column(Numeric(6, 2), nullable=True)
    m9 = Column(Numeric(6, 2), nullable=True)
    m10 = Column(Numeric(6, 2), nullable=True)
    m11 = Column(Numeric(6, 2), nullable=True)
    m12 = Column(Numeric(6, 2), nullable=True)
