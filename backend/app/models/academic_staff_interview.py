"""
学术部教员访谈记录表（按校区/年月存储整个表格内容）
"""

from sqlalchemy import Column, Integer, String, DateTime, JSON, Index
from sqlalchemy.sql import func
from app.models.user import Base as AccountBase


class 学术部访谈记录表(AccountBase):
    __tablename__ = "学术部访谈记录表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    校区名称 = Column(String(50), nullable=False, comment="校区名称")
    年份 = Column(Integer, nullable=False, comment="年份")
    月份 = Column(Integer, nullable=False, comment="月份")
    表格数据 = Column(JSON, nullable=False, comment="访谈表格 JSON")

    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    __table_args__ = (
        Index("idx_访谈记录_校区年月", "校区名称", "年份", "月份", unique=True),
        {"schema": "academic"},
    )
