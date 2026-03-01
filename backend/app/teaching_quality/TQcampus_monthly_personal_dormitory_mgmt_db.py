"""
教学质量模块 - 校区教质部每月个人宿舍管理统计表（单表，年维度保存明细行）
Schema: teaching_quality

维度：校区名称 + 年份 + 月份 + 姓名（唯一）
仅存明细行（不存月合计/总合计），前端自行计算展示。
"""
from typing import List, Dict, Any, Optional
from sqlalchemy import Column, Integer, String, Text, DateTime, UniqueConstraint, Index, text
from sqlalchemy.sql import func
from sqlalchemy.orm import Session

from app.core.database import TQBase as AccountBase
from app.core.database import engine, ensure_teaching_quality_schema

class 每月个人宿舍管理统计表(AccountBase):
    __tablename__ = "每月个人宿舍管理统计表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True)

    校区名称 = Column(String(50), nullable=False)
    年份 = Column(Integer, nullable=False, default=0)
    月份 = Column(Integer, nullable=False, default=0)
    姓名 = Column(String(100), nullable=False)

    带班人数 = Column(Integer, nullable=True)
    宿舍管理总数量 = Column(Integer, nullable=True)
    住宿总人数 = Column(Integer, nullable=True)

    男宿总数量 = Column(Integer, nullable=True)
    男宿总人数 = Column(Integer, nullable=True)
    男宿空床位总数量 = Column(Integer, nullable=True)
    适合男新生床位数 = Column(Integer, nullable=True)

    女宿总数量 = Column(Integer, nullable=True)
    女宿总人数 = Column(Integer, nullable=True)
    女宿空床位总数量 = Column(Integer, nullable=True)
    适合女新生住宿床位 = Column(Integer, nullable=True)

    计划租宿舍数量 = Column(Integer, nullable=True)
    实际租宿舍数量 = Column(Integer, nullable=True)
    计划退宿舍数量 = Column(Integer, nullable=True)
    实际退宿舍数量 = Column(Integer, nullable=True)

    备注 = Column(Text, nullable=True)

    创建时间 = Column(DateTime, default=func.current_timestamp())
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())

    __table_args__ = (
        UniqueConstraint("校区名称", "年份", "月份", "姓名", name="uq_每月个人宿管_校区年份月份姓名"),
        Index("idx_每月个人宿管_校区年份月份", "校区名称", "年份", "月份"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

def _migrate():
    ensure_teaching_quality_schema()
    AccountBase.metadata.create_all(bind=engine, tables=[每月个人宿舍管理统计表.__table__])

def init_campus_monthly_personal_dorm_tables():
    _migrate()

def fetch_rows(db: Session, *, 校区名称: str, 年份: int) -> List[每月个人宿舍管理统计表]:
    _migrate()
    return (
        db.query(每月个人宿舍管理统计表)
        .filter(
            每月个人宿舍管理统计表.校区名称 == 校区名称,
            每月个人宿舍管理统计表.年份 == 年份,
        )
        .order_by(每月个人宿舍管理统计表.月份, 每月个人宿舍管理统计表.姓名)
        .all()
    )

def replace_rows(
    db: Session,
    *,
    校区名称: str,
    年份: int,
    行列表: List[Dict[str, Any]],
):
    """覆盖写入某校区某年的所有明细行（仅存明细）。"""
    _migrate()
    db.query(每月个人宿舍管理统计表).filter(
        每月个人宿舍管理统计表.校区名称 == 校区名称,
        每月个人宿舍管理统计表.年份 == 年份,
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

    for r in 行列表:
        月份 = _to_int(_get(r, "月份", "month")) or 0
        姓名 = _get(r, "姓名", "name", text_only=True) or ""
        if not 月份 or not 姓名:
            continue
        db.add(
            每月个人宿舍管理统计表(
                校区名称=校区名称,
                年份=int(年份 or 0),
                月份=月份,
                姓名=姓名,
                带班人数=_to_int(_get(r, "带班人数", "classStudentCount")),
                宿舍管理总数量=_to_int(_get(r, "宿舍管理总数量", "dormManageCount")),
                住宿总人数=_to_int(_get(r, "住宿总人数", "dormResidentCount")),
                男宿总数量=_to_int(_get(r, "男宿总数量", "maleDormCount")),
                男宿总人数=_to_int(_get(r, "男宿总人数", "maleDormResidentCount")),
                男宿空床位总数量=_to_int(_get(r, "男宿空床位总数量", "maleEmptyBedCount")),
                适合男新生床位数=_to_int(_get(r, "适合男新生床位数", "maleNewStudentBedCount")),
                女宿总数量=_to_int(_get(r, "女宿总数量", "femaleDormCount")),
                女宿总人数=_to_int(_get(r, "女宿总人数", "femaleDormResidentCount")),
                女宿空床位总数量=_to_int(_get(r, "女宿空床位总数量", "femaleEmptyBedCount")),
                适合女新生住宿床位=_to_int(_get(r, "适合女新生住宿床位", "femaleNewStudentBedCount")),
                计划租宿舍数量=_to_int(_get(r, "计划租宿舍数量", "planRentDormCount")),
                实际租宿舍数量=_to_int(_get(r, "实际租宿舍数量", "actualRentDormCount")),
                计划退宿舍数量=_to_int(_get(r, "计划退宿舍数量", "planQuitDormCount")),
                实际退宿舍数量=_to_int(_get(r, "实际退宿舍数量", "actualQuitDormCount")),
                备注=_get(r, "备注", "remark", text_only=True),
            )
        )
    db.flush()

