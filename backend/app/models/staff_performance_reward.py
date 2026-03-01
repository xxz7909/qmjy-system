"""
Model for campus academic staff performance reward/punishment
校区学术部教员业绩奖惩表
"""

from sqlalchemy import Column, Integer, String, DateTime, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class 校区学术部教员业绩奖惩表(AccountBase):
    """
    教员业绩奖惩表（使用JSONB存储灵活的表格数据）
    
    tab字段对应8个子表：
    - 1: 就业考核
    - 2: 口碑招生提成
    - 3: 教学满意度考核
    - 4: 教学质量考核
    - 5: 课堂管理考核
    - 6: 新生维稳考核
    - 7: 协助咨询转化奖励
    - 8: 团队建设奖励
    """
    __tablename__ = "campus_academic_staff_performance_reward"
    __table_args__ = (
        UniqueConstraint('校区', '年份', '月份', 'tab', name='uq_staff_performance_reward_campus_year_month_tab'),
        {"schema": "academic"}
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    校区 = Column(String(100), nullable=False, comment="校区名称")
    年份 = Column(Integer, nullable=False, comment="年份")
    月份 = Column(Integer, nullable=False, comment="月份(1-12)")
    tab = Column(Integer, nullable=False, comment="Tab序号(1-8)")
    数据 = Column(JSONB, nullable=False, default=list, comment="表格数据（JSONB格式，存储行数组）")
    创建时间 = Column(DateTime, server_default=func.now(), nullable=False)
    更新时间 = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "校区": self.校区,
            "年份": self.年份,
            "月份": self.月份,
            "tab": self.tab,
            "数据": self.数据,
            "创建时间": self.创建时间.isoformat() if self.创建时间 else None,
            "更新时间": self.更新时间.isoformat() if self.更新时间 else None,
        }
