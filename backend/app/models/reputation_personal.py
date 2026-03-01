"""
校区口碑招生个人目标与结果汇总表（academic schema）
从月度个人表汇总而来（按姓名汇总全年数据）
"""

from sqlalchemy import Column, Integer, String, DateTime, Index, UniqueConstraint, Numeric
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class 校区口碑招生个人目标与结果汇总表(AccountBase):
    """校区口碑招生个人目标与结果汇总表（按姓名汇总全年）"""

    __tablename__ = "校区口碑招生个人目标与结果汇总表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    校区名称 = Column(String(50), nullable=False, comment="校区名称")
    年份 = Column(Integer, nullable=False, comment="年份")
    姓名 = Column(String(50), nullable=False, comment="姓名")

    目标口碑量 = Column(Integer, nullable=True, default=0, comment="目标口碑量（全年合计）")
    实际口碑量 = Column(Integer, nullable=True, default=0, comment="实际口碑量（全年合计）")
    目标上门量 = Column(Integer, nullable=True, default=0, comment="目标上门量（全年合计）")
    实际上门量 = Column(Integer, nullable=True, default=0, comment="实际上门量（全年合计）")
    目标招生人数 = Column(Integer, nullable=True, default=0, comment="目标招生人数（全年合计）")
    实际招生人数 = Column(Integer, nullable=True, default=0, comment="实际招生人数（全年合计）")
    目标口碑收入 = Column(Numeric(12, 2), nullable=True, default=0, comment="目标口碑收入（全年合计）")
    实际口碑收入 = Column(Numeric(12, 2), nullable=True, default=0, comment="实际口碑收入（全年合计）")

    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    __table_args__ = (
        UniqueConstraint("校区名称", "年份", "姓名", name="uq_口碑个人_校区年姓名"),
        Index("idx_口碑个人_校区年", "校区名称", "年份"),
        {"schema": "academic"},
    )

    def __repr__(self):
        return f"<校区口碑招生个人目标与结果汇总表(校区={self.校区名称}, 年份={self.年份}, 姓名={self.姓名})>"

