"""
咨询部会议记录表（按年份存储整个表格内容）
"""

from sqlalchemy import Column, Integer, String, DateTime, JSON, Index
from sqlalchemy.sql import func
from app.models.user import Base as AccountBase


class 咨询部会议记录表(AccountBase):
    __tablename__ = "咨询部会议记录表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    年份 = Column(Integer, nullable=False, comment="年份")
    表格数据 = Column(JSON, nullable=False, comment="会议记录表格 JSON")

    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    __table_args__ = (
        Index("idx_咨询会议记录_年份", "年份", unique=True),
        {"schema": "consult"},
    )
