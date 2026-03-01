"""
校区后端新生维稳月度汇总表（按校区/年份/月份汇总）
"""

from sqlalchemy import Column, Integer, String, DateTime, UniqueConstraint, Index
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class 校区后端新生维稳月度汇总表(AccountBase):
    """校区后端新生维稳月度汇总表"""

    __tablename__ = "校区后端新生维稳月度汇总表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    校区名称 = Column(String(50), nullable=False, comment="校区名称")
    年份 = Column(Integer, nullable=False, comment="年份")
    月份 = Column(Integer, nullable=False, comment="月份 (1-12)")
    交接人数 = Column(Integer, nullable=True, default=0, comment="交接人数")
    入学人数 = Column(Integer, nullable=True, default=0, comment="入学人数")
    退费人数 = Column(Integer, nullable=True, default=0, comment="退费人数")

    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    __table_args__ = (
        UniqueConstraint("校区名称", "年份", "月份", name="uq_新生维稳月度汇总_校区年份月份"),
        Index("idx_新生维稳月度汇总_校区年份", "校区名称", "年份"),
        {"schema": "academic"},
    )

    def __repr__(self):
        return f"<校区后端新生维稳月度汇总表(校区={self.校区名称}, 年份={self.年份}, 月份={self.月份})>"
