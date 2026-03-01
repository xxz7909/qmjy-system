"""
班主任日工单模型（teaching_quality schema）

包含三张表：
1. 班主任日工单组表：按"日期/星期/执行人"合并的组
2. 班主任日工单备注表：按"校区/日期"保存备注
3. 班主任日工单明细表：组内每一条任务
"""

from sqlalchemy import text, Column, Integer, String, Text, Date, DateTime, ForeignKey, Index, UniqueConstraint
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

# 从 app.core.database 导入 TQBase（现在文件在 teaching-quality 目录下，不会有循环导入问题）
from app.core.database import TQBase as AccountBase


class 班主任日工单组表(AccountBase):
    """班主任日工单组表（teaching_quality schema）"""
    __tablename__ = "班主任日工单组表"

    组ID = Column(Integer, primary_key=True, autoincrement=True, comment="组ID")
    校区名称 = Column(String(50), nullable=False, comment="校区名称")
    日期 = Column(Date, nullable=False, comment="日期")
    执行人 = Column(String(50), nullable=False, comment="执行人")
    星期 = Column(String(20), nullable=True, comment="星期")
    班主任 = Column(String(50), nullable=True, comment="班主任名称")
    备注 = Column(Text, nullable=True, comment="备注")

    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    # 关联明细表
    明细列表 = relationship(
        "班主任日工单明细表",
        back_populates="组",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        UniqueConstraint("校区名称", "日期", "执行人", name="uq_日工单组_校区日期执行人"),
        Index("idx_日工单组_校区日期", "校区名称", "日期"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

    def __repr__(self):
        return f"<班主任日工单组表(组ID={self.组ID}, 校区={self.校区名称}, 日期={self.日期}, 执行人={self.执行人})>"


class 班主任日工单备注表(AccountBase):
    """班主任日工单备注表（teaching_quality schema）"""
    __tablename__ = "班主任日工单备注表"

    备注ID = Column(Integer, primary_key=True, autoincrement=True, comment="备注ID")
    校区名称 = Column(String(50), nullable=False, comment="校区名称")
    日期 = Column(Date, nullable=False, comment="日期")
    备注 = Column(Text, nullable=True, comment="备注")

    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    __table_args__ = (
        UniqueConstraint("校区名称", "日期", name="uq_日工单备注_校区日期"),
        Index("idx_日工单备注_校区日期", "校区名称", "日期"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

    def __repr__(self):
        return f"<班主任日工单备注表(备注ID={self.备注ID}, 校区={self.校区名称}, 日期={self.日期})>"


class 班主任日工单明细表(AccountBase):
    """班主任日工单明细表（teaching_quality schema）"""
    __tablename__ = "班主任日工单明细表"

    明细ID = Column(Integer, primary_key=True, autoincrement=True, comment="明细ID")
    组ID = Column(Integer, ForeignKey("teaching_quality.班主任日工单组表.组ID", ondelete="CASCADE"), nullable=False, comment="组ID")
    序号 = Column(Integer, nullable=False, comment="序号")
    任务名称 = Column(String(200), nullable=True, comment="任务名称")
    任务描述 = Column(String(500), nullable=True, comment="任务描述")
    任务目标 = Column(String(500), nullable=True, comment="任务目标")
    执行时间 = Column(String(100), nullable=True, comment="执行时间")
    权重 = Column(String(50), nullable=True, comment="权重")
    结果 = Column(String(200), nullable=True, comment="结果")

    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    # 关联组表
    组 = relationship(
        "班主任日工单组表",
        back_populates="明细列表",
    )

    __table_args__ = (
        UniqueConstraint("组ID", "序号", name="uq_日工单明细_组序号"),
        Index("idx_日工单明细_组ID", "组ID"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

    def __repr__(self):
        return f"<班主任日工单明细表(明细ID={self.明细ID}, 组ID={self.组ID}, 序号={self.序号})>"

