"""
Model for manager function evaluation (academic schema)
管理中心学术部学术经理功能评价表
"""

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class 管理中心学术经理功能评价表(AccountBase):
    __tablename__ = "manager_function_evaluation"
    __table_args__ = {"schema": "academic"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    校区 = Column(String(100), nullable=False)
    年份 = Column(Integer, nullable=False)
    月份 = Column(String(7), nullable=False)  # YYYY-MM 格式
    数据 = Column(JSONB, nullable=False, default=dict)  # 包含评分人列表和详细评分
    创建时间 = Column(DateTime, server_default=func.now(), nullable=False)
    更新时间 = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "校区": self.校区,
            "年份": self.年份,
            "月份": self.月份,
            "数据": self.数据,
            "创建时间": self.创建时间.isoformat() if self.创建时间 else None,
            "更新时间": self.更新时间.isoformat() if self.更新时间 else None,
        }
