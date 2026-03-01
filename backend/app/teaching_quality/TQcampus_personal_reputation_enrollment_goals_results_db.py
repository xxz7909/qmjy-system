"""
教学质量模块 - 校区教质部口碑招生个人目标与结果汇总表（单表）
Schema: teaching_quality

维度：校区名称 + 年份 + 序号（同一表内可存多位"负责人"行）
数据来源：从校区教质部口碑招生月度个人目标与结果汇总表（口碑招生每月个人目标与结果表）汇总而来
- 字段按照前端 2-campus-personal-reputation-enrollment-goals-results.tsx 一一对应
"""
from typing import List, Dict, Any, Optional
from sqlalchemy import Column, Integer, String, DateTime, UniqueConstraint, Index, text
from sqlalchemy.sql import func
from sqlalchemy.orm import Session

from app.core.database import TQBase as AccountBase
from app.core.database import engine, ensure_teaching_quality_schema

# 仅在进程生命周期内迁移一次，防止频繁 DDL 与重复索引创建
_MIGRATED = False

class 校区个人口碑招生目标结果汇总表(AccountBase):
    __tablename__ = "口碑招生个人目标与结果汇总表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True)
    校区名称 = Column(String(50), nullable=False)
    年份 = Column(Integer, nullable=False, default=0)
    序号 = Column(Integer, nullable=False, default=0)

    姓名 = Column(String(100), nullable=True)

    # 口碑量
    目标口碑量 = Column(Integer, nullable=True)
    实际口碑量 = Column(Integer, nullable=True)

    # 上门量
    目标上门量 = Column(Integer, nullable=True)
    实际上门量 = Column(Integer, nullable=True)

    # 招生人数
    目标招生人数 = Column(Integer, nullable=True)
    实际招生人数 = Column(Integer, nullable=True)

    # 口碑收入
    目标收入 = Column(Integer, nullable=True)
    实际收入 = Column(Integer, nullable=True)

    备注 = Column(String, nullable=True)

    创建时间 = Column(DateTime, default=func.current_timestamp())
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())

    __table_args__ = (
        UniqueConstraint("校区名称", "年份", "序号", name="uq_个人口碑招生_维度序号"),
        # Index 移至 _migrate() 中手动创建，避免重复定义导致 DuplicateTable 错误
        Index("idx_个人口碑招生_校区年份", "校区名称", "年份"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

def _migrate():
    global _MIGRATED
    if _MIGRATED:
        return
    ensure_teaching_quality_schema()
    AccountBase.metadata.create_all(bind=engine, tables=[校区个人口碑招生目标结果汇总表.__table__], checkfirst=True)
    _MIGRATED = True

def init_campus_personal_reputation_enrollment_tables():
    _migrate()

def fetch_rows(db: Session, *, 校区名称: str, 年份: int) -> List[校区个人口碑招生目标结果汇总表]:
    _migrate()
    return (
        db.query(校区个人口碑招生目标结果汇总表)
        .filter(
            校区个人口碑招生目标结果汇总表.校区名称 == 校区名称,
            校区个人口碑招生目标结果汇总表.年份 == 年份,
        )
        .order_by(校区个人口碑招生目标结果汇总表.序号)
        .all()
    )

def replace_rows(
    db: Session,
    *,
    校区名称: str,
    年份: int,
    行列表: List[Dict[str, Any]],
):
    """覆盖写入某校区某年的个人口碑招生汇总行。
    兼容中文键与前端英文键名。
    """
    _migrate()

    db.query(校区个人口碑招生目标结果汇总表).filter(
        校区个人口碑招生目标结果汇总表.校区名称 == 校区名称,
        校区个人口碑招生目标结果汇总表.年份 == 年份,
    ).delete()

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

    def _get(d: Dict[str, Any], *keys: str, text_only: bool = False):
        for k in keys:
            if k in d and d[k] not in (None, ""):
                return str(d[k]) if text_only else d[k]
        return None

    for r in sorted(行列表, key=lambda x: int(_to_int(x.get("序号") or x.get("serialNumber") or 0) or 0)):
        序号 = _to_int(_get(r, "序号", "serialNumber")) or 0
        db.add(
            校区个人口碑招生目标结果汇总表(
                校区名称=校区名称,
                年份=int(年份 or 0),
                序号=序号,
                姓名=_get(r, "姓名", "name", text_only=True),
                目标口碑量=_to_int(_get(r, "目标口碑量", "targetReputation")),
                实际口碑量=_to_int(_get(r, "实际口碑量", "actualReputation")),
                目标上门量=_to_int(_get(r, "目标上门量", "targetVisits")),
                实际上门量=_to_int(_get(r, "实际上门量", "actualVisits")),
                目标招生人数=_to_int(_get(r, "目标招生人数", "targetStudents")),
                实际招生人数=_to_int(_get(r, "实际招生人数", "actualStudents")),
                目标收入=_to_int(_get(r, "目标收入", "targetRevenue")),
                实际收入=_to_int(_get(r, "实际收入", "actualRevenue")),
            )
        )

    db.flush()

