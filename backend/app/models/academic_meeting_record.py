"""
校区学术管理数据会议记录表（行=记录，academic schema）
"""

from sqlalchemy import Column, Integer, String, DateTime, Date, Index
from sqlalchemy.sql import func
from app.models.user import Base as AccountBase


class 校区学术管理数据会议记录表(AccountBase):
    __tablename__ = "校区学术管理数据会议记录表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    校区名称 = Column(String(50), nullable=False, comment="校区名称")
    年份 = Column(Integer, nullable=False, comment="年份")
    序号 = Column(Integer, nullable=False, comment="序号")
    时间 = Column(Date, nullable=True, comment="会议日期")
    地点 = Column(String(100), nullable=True, comment="地点")
    主持 = Column(String(100), nullable=True, comment="主持")
    参与人 = Column(String(255), nullable=True, comment="参与人")
    议题 = Column(String(500), nullable=True, comment="议题")
    问题解决 = Column(String(500), nullable=True, comment="问题解决")
    问题待解决 = Column(String(500), nullable=True, comment="问题待解决")

    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    __table_args__ = (
        Index("idx_会议记录_校区年份序号", "校区名称", "年份", "序号", unique=True),
        {"schema": "academic"},
    )

    def __repr__(self):
        return f"<校区学术管理数据会议记录表(校区={self.校区名称}, 年份={self.年份}, 序号={self.序号})>"
