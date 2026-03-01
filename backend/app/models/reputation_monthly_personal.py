"""
口碑招生月度个人目标与结果汇总表（academic schema）
"""

from sqlalchemy import Column, Integer, String, DateTime, Index, UniqueConstraint, Numeric
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class 口碑招生月度个人目标与结果汇总表(AccountBase):
    """口碑招生月度个人目标与结果汇总表"""

    __tablename__ = "口碑招生月度个人目标与结果汇总表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    校区名称 = Column(String(50), nullable=False, comment="校区名称")
    年份 = Column(Integer, nullable=False, comment="年份")
    月份 = Column(Integer, nullable=False, comment="月份 (1-12)")
    姓名 = Column(String(50), nullable=False, comment="姓名")

    目标口碑量 = Column(Integer, nullable=True, default=0, comment="目标口碑量")
    实际口碑量 = Column(Integer, nullable=True, default=0, comment="实际口碑量")
    目标上门量 = Column(Integer, nullable=True, default=0, comment="目标上门量")
    实际上门量 = Column(Integer, nullable=True, default=0, comment="实际上门量")
    目标招生人数 = Column(Integer, nullable=True, default=0, comment="目标招生人数")
    实际招生人数 = Column(Integer, nullable=True, default=0, comment="实际招生人数")
    目标口碑收入 = Column(Numeric(12, 2), nullable=True, default=0, comment="目标口碑收入")
    实际口碑收入 = Column(Numeric(12, 2), nullable=True, default=0, comment="实际口碑收入")

    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    __table_args__ = (
        UniqueConstraint("校区名称", "年份", "月份", "姓名", name="uq_口碑月度个人_校区年月姓名"),
        Index("idx_口碑月度个人_校区年月", "校区名称", "年份", "月份"),
        {"schema": "academic"},
    )

    def __repr__(self):
        return f"<口碑招生月度个人目标与结果汇总表(校区={self.校区名称}, 年份={self.年份}, 月份={self.月份}, 姓名={self.姓名})>"

