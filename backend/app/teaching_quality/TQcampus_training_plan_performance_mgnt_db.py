"""
教学质量模块 - 教质部培训计划与成绩汇总表（月度明细，管理端页面）
Schema: teaching_quality

维度：校区名称 + 年份 + 月份（唯一）
字段：培训目标、主要内容、培训方式、负责人、培训人数、合格人数、考试合格率、平均成绩
"""
from typing import List, Dict, Any, Optional
from sqlalchemy import Column, Integer, String, DateTime, UniqueConstraint, text, Float
from sqlalchemy.sql import func
from sqlalchemy.orm import Session

from app.core.database import TQBase as AccountBase
from app.core.database import engine, ensure_teaching_quality_schema

class 教质部培训计划与成绩月度表(AccountBase):
    __tablename__ = "教质部培训计划与成绩月度表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True)

    校区名称 = Column(String(50), nullable=False)
    年份 = Column(Integer, nullable=False, default=0)
    月份 = Column(Integer, nullable=False, default=0)

    培训目标 = Column(String(200), nullable=True)
    主要内容 = Column(String(200), nullable=True)
    培训方式 = Column(String(100), nullable=True)
    负责人 = Column(String(100), nullable=True)

    培训人数 = Column(Integer, nullable=True)
    合格人数 = Column(Integer, nullable=True)
    考试合格率 = Column(Float, nullable=True)
    平均成绩 = Column(Float, nullable=True)

    创建时间 = Column(DateTime, default=func.current_timestamp())
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())

    __table_args__ = (
        UniqueConstraint("校区名称", "年份", "月份"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

def _migrate():
    ensure_teaching_quality_schema()
    AccountBase.metadata.create_all(bind=engine, tables=[教质部培训计划与成绩月度表.__table__], checkfirst=True)

def init_training_plan_performance_mgnt_tables():
    _migrate()

def update_or_create_row(
    db: Session,
    *,
    校区名称: str,
    年份: int,
    月份: int,
    data: Dict[str, Any],
):
    """更新或创建单条记录（管理端）"""

    def _to_int(v) -> Optional[int]:
        try:
            if v is None or v == "":
                return None
            return int(str(v))
        except Exception:
            try:
                return int(float(v))
            except Exception:
                return None

    def _to_float(v) -> Optional[float]:
        try:
            if v is None or v == "":
                return None
            return float(str(v))
        except Exception:
            return None

    def _get(d: Dict[str, Any], *keys: str):
        for k in keys:
            if k in d and d[k] not in (None, ""):
                return d[k]
        return None

    existing = (
        db.query(教质部培训计划与成绩月度表)
        .filter(
            教质部培训计划与成绩月度表.校区名称 == 校区名称,
            教质部培训计划与成绩月度表.年份 == 年份,
            教质部培训计划与成绩月度表.月份 == 月份,
        )
        .first()
    )

    values = dict(
        培训目标=_get(data, "培训目标", "trainingObjective"),
        主要内容=_get(data, "主要内容", "mainContent"),
        培训方式=_get(data, "培训方式", "trainingMethod"),
        负责人=_get(data, "负责人", "personInCharge"),
        培训人数=_to_int(_get(data, "培训人数", "numberOfTrainees")),
        合格人数=_to_int(_get(data, "合格人数", "numberOfQualified")),
        考试合格率=_to_float(_get(data, "考试合格率", "examPassRate")),
        平均成绩=_to_float(_get(data, "平均成绩", "averageScore")),
    )

    if existing:
        for k, v in values.items():
            if v is not None:
                setattr(existing, k, v)
    else:
        db.add(
            教质部培训计划与成绩月度表(
                校区名称=校区名称,
                年份=int(年份 or 0),
                月份=月份,
                **values,
            )
        )

    db.flush()

def fetch_rows(
    db: Session,
    *,
    校区名称: str,
    年份: int,
):
    """获取指定校区年份的所有月度记录"""
    return (
        db.query(教质部培训计划与成绩月度表)
        .filter(
            教质部培训计划与成绩月度表.校区名称 == 校区名称,
            教质部培训计划与成绩月度表.年份 == 年份,
        )
        .order_by(教质部培训计划与成绩月度表.月份)
        .all()
    )
