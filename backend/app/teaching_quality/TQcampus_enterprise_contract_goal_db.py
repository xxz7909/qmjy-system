"""
教学质量模块 - 校区教质部企业签约目标（手填）表
用于存储校区在某年某月的企业签约目标数量与目标收入。
实际签约数量与实际签约收入仍由班主任明细表聚合得到。
"""
from typing import Optional, List, Dict, Any
from sqlalchemy import Column, Integer, String, Float, DateTime, UniqueConstraint, Index, Text, text
from sqlalchemy.sql import func
from sqlalchemy.orm import Session

from app.core.database import TQBase
from app.core.database import engine, ensure_teaching_quality_schema

class CampusEnterpriseContractGoal(TQBase):
    __tablename__ = '校区教质部企业签约目标手填表'
    __table_args__ = (
        UniqueConstraint('校区名称', '年份', '月份', name='uq_campus_enterprise_goal'),
        Index("idx_campus_enterprise_goal_campus_year_month", "校区名称", "年份", "月份"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    校区名称 = Column(String(50), nullable=False)
    年份 = Column(Integer, nullable=False)
    月份 = Column(Integer, nullable=False)

    # 手填目标字段
    目标签约数 = Column(Integer, default=0)
    目标签约收入 = Column(Float, default=0.0)
    # 手填实际收入（按月校区汇总，如有录入则覆盖班主任明细聚合的实际收入）
    实际签约收入 = Column(Float, nullable=True)

    备注 = Column(Text)

    创建时间 = Column(DateTime, default=func.current_timestamp())
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())

def init_db_table():
    ensure_teaching_quality_schema()
    TQBase.metadata.create_all(bind=engine, tables=[CampusEnterpriseContractGoal.__table__])

def upsert_goal(db: Session, data: Dict[str, Any]) -> CampusEnterpriseContractGoal:
    existing = db.query(CampusEnterpriseContractGoal).filter(
        CampusEnterpriseContractGoal.校区名称 == data['校区名称'],
        CampusEnterpriseContractGoal.年份 == data['年份'],
        CampusEnterpriseContractGoal.月份 == data['月份'],
    ).first()
    if existing:
        for k, v in data.items():
            if hasattr(existing, k):
                setattr(existing, k, v)
        db.commit()
        db.refresh(existing)
        return existing
    obj = CampusEnterpriseContractGoal(**data)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def get_goal(db: Session, campus: str, year: int, month: int) -> Optional[CampusEnterpriseContractGoal]:
    return db.query(CampusEnterpriseContractGoal).filter(
        CampusEnterpriseContractGoal.校区名称 == campus,
        CampusEnterpriseContractGoal.年份 == year,
        CampusEnterpriseContractGoal.月份 == month,
    ).first()

def get_goals_for_year(db: Session, campus: str, year: int) -> List[CampusEnterpriseContractGoal]:
    return db.query(CampusEnterpriseContractGoal).filter(
        CampusEnterpriseContractGoal.校区名称 == campus,
        CampusEnterpriseContractGoal.年份 == year,
    ).order_by(CampusEnterpriseContractGoal.月份.asc()).all()

