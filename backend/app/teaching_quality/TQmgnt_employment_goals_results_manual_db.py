"""
教学质量模块 - 管理中心就业目标与结果手工维护表
Schema: teaching_quality

用途：在管理中心维度允许手工覆盖“目标平均就业薪资”（按 校区+年份）
"""
from typing import List, Dict, Any, Optional
from sqlalchemy import Column, Integer, String, DateTime, UniqueConstraint, Index, text
from sqlalchemy.sql import func
from sqlalchemy.orm import Session

from app.core.database import TQBase as AccountBase
from app.core.database import engine, ensure_teaching_quality_schema

class 管理中心就业目标结果手工表(AccountBase):
    __tablename__ = "管理中心就业目标结果手工表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True)
    校区名称 = Column(String(50), nullable=False)
    年份 = Column(Integer, nullable=False, default=0)

    目标平均就业薪资 = Column(Integer, nullable=True)

    创建时间 = Column(DateTime, default=func.current_timestamp())
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())

    __table_args__ = (
        UniqueConstraint("校区名称", "年份", name="uq_管理中心就业_校区年份"),
        # Index 移至 _migrate() 中手动创建，避免重复定义导致 DuplicateTable 错误
        Index("idx_管理中心就业_校区年份", "校区名称", "年份"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

_MIGRATED = False

def _migrate():
    global _MIGRATED
    if _MIGRATED:
        return
    ensure_teaching_quality_schema()
    AccountBase.metadata.create_all(bind=engine, tables=[管理中心就业目标结果手工表.__table__], checkfirst=True)
    _MIGRATED = True

def init_manual_table():
    _migrate()

def get_manual_row(db: Session, *, 校区名称: str, 年份: int) -> Optional[管理中心就业目标结果手工表]:
    _migrate()
    from sqlalchemy import or_
    norm = (校区名称 or "").strip()
    norm2 = norm.replace("校区", "") if "校区" in norm else norm
    return (
        db.query(管理中心就业目标结果手工表)
        .filter(
            管理中心就业目标结果手工表.年份 == 年份,
            or_(
                管理中心就业目标结果手工表.校区名称 == norm,
                管理中心就业目标结果手工表.校区名称 == norm2,
                管理中心就业目标结果手工表.校区名称.ilike(f"{norm}%"),
                管理中心就业目标结果手工表.校区名称.ilike(f"{norm2}%"),
            ),
        )
        .first()
    )

def upsert_manual_row(db: Session, *, 校区名称: str, 年份: int, 目标平均就业薪资: Optional[int]) -> 管理中心就业目标结果手工表:
    _migrate()
    row = get_manual_row(db, 校区名称=校区名称, 年份=年份)
    if row:
        row.目标平均就业薪资 = 目标平均就业薪资
    else:
        row = 管理中心就业目标结果手工表(
            校区名称=校区名称,
            年份=int(年份 or 0),
            目标平均就业薪资=目标平均就业薪资,
        )
        db.add(row)
    db.flush()
    return row

def bulk_upsert_manual_rows(db: Session, *, 年份: int, 行列表: List[Dict[str, Any]]):
    _migrate()
    for r in 行列表:
        campus = str(r.get("campus") or r.get("校区") or r.get("校区名称") or "").strip()
        val = r.get("targetAverageSalary")
        try:
            val_int = int(val) if val is not None and str(val) != "" else None
        except Exception:
            val_int = None
        upsert_manual_row(db, 校区名称=campus, 年份=年份, 目标平均就业薪资=val_int)
    db.flush()

