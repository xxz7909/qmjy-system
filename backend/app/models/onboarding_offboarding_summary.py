"""
Model for campus academic onboarding and offboarding summary (academic schema)
校区学术部入职离职汇总表
"""

from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class 校区学术部入职离职汇总表(AccountBase):
    __tablename__ = "campus_academic_onboarding_offboarding_summary"
    __table_args__ = {"schema": "academic"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    校区 = Column(String(100), nullable=False, comment="校区名称")
    年份 = Column(Integer, nullable=False, comment="年份")
    数据 = Column(JSONB, nullable=False, default=dict, comment="表格数据（JSONB格式，包含各月份数据）")
    创建时间 = Column(DateTime, server_default=func.now(), nullable=False)
    更新时间 = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "校区": self.校区,
            "年份": self.年份,
            "数据": self.数据,
            "创建时间": self.创建时间.isoformat() if self.创建时间 else None,
            "更新时间": self.更新时间.isoformat() if self.更新时间 else None,
        }

