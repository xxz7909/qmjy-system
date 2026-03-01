"""
教员功能分析上级听课表（academic schema）
"""

from sqlalchemy import Column, Integer, String, Float, DateTime, Index
from sqlalchemy.sql import func
from app.models.user import Base as AccountBase


class 教员功能分析上级听课表(AccountBase):
    """存储上级听课成绩（行：月份，列：教员1-12对应 m1..m12）"""

    __tablename__ = "教员功能分析上级听课表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    校区名称 = Column(String(50), nullable=False, comment="校区名称")
    年份 = Column(Integer, nullable=False, comment="年份")
    序号 = Column(Integer, nullable=False, comment="序号（1-12，对应月份）")
    姓名 = Column(String(100), nullable=True, comment="姓名/预留")

    m1 = Column(Float, nullable=True, comment="教员1")
    m2 = Column(Float, nullable=True, comment="教员2")
    m3 = Column(Float, nullable=True, comment="教员3")
    m4 = Column(Float, nullable=True, comment="教员4")
    m5 = Column(Float, nullable=True, comment="教员5")
    m6 = Column(Float, nullable=True, comment="教员6")
    m7 = Column(Float, nullable=True, comment="教员7")
    m8 = Column(Float, nullable=True, comment="教员8")
    m9 = Column(Float, nullable=True, comment="教员9")
    m10 = Column(Float, nullable=True, comment="教员10")
    m11 = Column(Float, nullable=True, comment="教员11")
    m12 = Column(Float, nullable=True, comment="教员12")

    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    __table_args__ = (
        Index("idx_上级听课_校区年份序号", "校区名称", "年份", "序号", unique=True),
        {"schema": "academic"},
    )

    def __repr__(self):
        return f"<教员功能分析上级听课表(校区={self.校区名称}, 年份={self.年份}, 序号={self.序号})>"
