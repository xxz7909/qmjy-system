"""
教学质量模块 - 班主任KPI计划 数据库与辅助函数（PostgreSQL teaching_quality schema）
文件位置：backend/app/teaching-quality

- 主表：teaching_quality."班主任KPI计划表"
  校区名称、年份、月份、序号、姓名、KPI指标、KPI名称、计算细则、数据来源、权重、备注、得分(上级领导打分)、KPI值、行类型

说明：原附表(teaching_quality."班主任KPI计划附表")已废弃，迁移时会自动删除。

按“校区+年+月”维度覆盖写入/读取。
"""
from typing import List, Dict, Any, Optional
from sqlalchemy import Column, Integer, String, Text, DateTime, Index, UniqueConstraint, Float, text
from sqlalchemy.sql import func
from sqlalchemy.orm import Session

from app.core.database import TQBase as AccountBase
from app.core.database import engine, ensure_teaching_quality_schema

class 班主任KPI计划表(AccountBase):
    __tablename__ = "班主任KPI计划表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True)
    校区名称 = Column(String(50), nullable=False)
    年份 = Column(Integer, nullable=True)
    月份 = Column(Integer, nullable=True)
    序号 = Column(Integer, nullable=False)
    姓名 = Column(String(50), nullable=True)
    KPI指标 = Column(String(50), nullable=True)
    KPI名称 = Column(String(200), nullable=True)
    计算细则 = Column(Text, nullable=True)
    数据来源 = Column(String(100), nullable=True)
    权重 = Column(Float, nullable=True)
    备注 = Column(Text, nullable=True)
    得分 = Column(Float, nullable=True)
    KPI值 = Column(Float, nullable=True)
    行类型 = Column(String(20), nullable=True)  # data/total

    创建时间 = Column(DateTime, default=func.current_timestamp())
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())

    __table_args__ = (
        UniqueConstraint("校区名称", "年份", "月份", "姓名", "序号", name="uq_班主任kpi_校区年月姓名序号"),
        # Index 移至 _migrate() 中手动创建，避免重复定义导致 DuplicateTable 错误
        Index("idx_班主任kpi_校区年月", "校区名称", "年份", "月份"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

def _migrate():
    """确保 schema/表/索引/唯一约束存在，并清理废弃附表（幂等）。"""
    ensure_teaching_quality_schema()

    # 创建主表
    AccountBase.metadata.create_all(bind=engine, tables=[班主任KPI计划表.__table__])

def init_teacher_kpi_tables():
    _migrate()

def fetch_teacher(db: Session, *, 校区名称: str, 年份: Optional[int] = None, 月份: Optional[int] = None):
    _migrate()
    q = db.query(班主任KPI计划表).filter(班主任KPI计划表.校区名称 == 校区名称)
    if 年份 is not None:
        q = q.filter(班主任KPI计划表.年份 == 年份)
    if 月份 is not None:
        q = q.filter(班主任KPI计划表.月份 == 月份)
    return q.order_by(班主任KPI计划表.姓名, 班主任KPI计划表.序号).all()

def replace_teacher(
    db: Session,
    *,
    校区名称: str,
    年份: Optional[int],
    月份: Optional[int],
    主表: List[Dict[str, Any]],
):
    _migrate()
    q = db.query(班主任KPI计划表).filter(班主任KPI计划表.校区名称 == 校区名称)
    if 年份 is not None:
        q = q.filter(班主任KPI计划表.年份 == 年份)
    else:
        q = q.filter(班主任KPI计划表.年份.is_(None))
    if 月份 is not None:
        q = q.filter(班主任KPI计划表.月份 == 月份)
    else:
        q = q.filter(班主任KPI计划表.月份.is_(None))
    q.delete()

    for row in sorted(行列表 := 主表, key=lambda x: (x.get("姓名") or "", x.get("序号", 0))):
        db.add(
            班主任KPI计划表(
                校区名称=校区名称,
                年份=年份,
                月份=月份,
                序号=row.get("序号"),
                姓名=row.get("姓名"),
                KPI指标=row.get("KPI指标"),
                KPI名称=row.get("KPI名称"),
                计算细则=row.get("计算细则"),
                数据来源=row.get("数据来源"),
                权重=row.get("权重"),
                备注=row.get("备注"),
                得分=row.get("得分"),
                KPI值=row.get("KPI值"),
                行类型=row.get("行类型"),
            )
        )
