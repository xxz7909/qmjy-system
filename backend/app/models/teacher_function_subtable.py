"""
教员功能分析子表（按表类型存储12个月数据）
"""

from sqlalchemy import Column, Integer, String, Float, DateTime, Index
from sqlalchemy.sql import func
from app.models.user import Base as AccountBase


class 教员功能分析子表(AccountBase):
    """存储教员功能分析下各子表（作业、考试、项目、满意度、违纪、听课）的月度数据"""

    __tablename__ = "教员功能分析子表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    表类型 = Column(String(100), nullable=False, comment="表类型标识，如 homework_submission/teacher_exam_pass")
    校区名称 = Column(String(50), nullable=False, comment="校区名称")
    年份 = Column(Integer, nullable=False, comment="年份")
    序号 = Column(Integer, nullable=False, comment="序号")
    姓名 = Column(String(100), nullable=True, comment="姓名或班级")

    m1 = Column(Float, nullable=True, comment="1月")
    m2 = Column(Float, nullable=True, comment="2月")
    m3 = Column(Float, nullable=True, comment="3月")
    m4 = Column(Float, nullable=True, comment="4月")
    m5 = Column(Float, nullable=True, comment="5月")
    m6 = Column(Float, nullable=True, comment="6月")
    m7 = Column(Float, nullable=True, comment="7月")
    m8 = Column(Float, nullable=True, comment="8月")
    m9 = Column(Float, nullable=True, comment="9月")
    m10 = Column(Float, nullable=True, comment="10月")
    m11 = Column(Float, nullable=True, comment="11月")
    m12 = Column(Float, nullable=True, comment="12月")

    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    __table_args__ = (
        Index("idx_教员功能子表_表校区年", "表类型", "校区名称", "年份"),
        {'schema': 'academic'},
    )

    def __repr__(self):
        return f"<教员功能分析子表({self.表类型}, {self.校区名称}, {self.年份}, 序号={self.序号})>"
