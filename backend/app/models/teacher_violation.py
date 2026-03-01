"""
教员功能分析学员违纪表（academic schema）
"""

from sqlalchemy import Column, Integer, String, Float, DateTime, Index
from sqlalchemy.sql import func
from app.models.user import Base as AccountBase


class 教员功能分析学员违纪表(AccountBase):
    """存储学员违纪（行=教员，m1..m12=各月数据）"""

    __tablename__ = "教员功能分析学员违纪表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    校区名称 = Column(String(50), nullable=False, comment="校区名称")
    年份 = Column(Integer, nullable=False, comment="年份")
    序号 = Column(Integer, nullable=False, comment="序号（教员序号）")
    姓名 = Column(String(100), nullable=True, comment="教员姓名")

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
        Index("idx_违纪_校区年份序号", "校区名称", "年份", "序号", unique=True),
        {"schema": "academic"},
    )

    def __repr__(self):
        return f"<教员功能分析学员违纪表(校区={self.校区名称}, 年份={self.年份}, 序号={self.序号})>"
