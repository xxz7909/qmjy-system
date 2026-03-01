"""
教学质量模块 - 校区教质部口碑报名登记明细表（按月保存明细行，可编辑）
Schema: teaching_quality

维度：校区名称 + 年份 + 月份（按月覆盖写入全部行）
说明：使用“覆盖写入”策略，不依赖单行唯一键；可选地保存序号字段用于排序。
"""
from typing import List, Dict, Any, Optional
from sqlalchemy import Column, Integer, String, Text, DateTime, UniqueConstraint, Index, text
from sqlalchemy.sql import func
from sqlalchemy.orm import Session

from app.core.database import TQBase as AccountBase
from app.core.database import engine, ensure_teaching_quality_schema

# 避免在每次请求时都执行 DDL（ALTER TABLE/CREATE TABLE）导致表锁与卡顿
# 仅在进程生命周期内迁移一次
_MIGRATED = False

class 口碑报名登记明细表(AccountBase):
    __tablename__ = "口碑报名登记明细表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True)

    校区名称 = Column(String(50), nullable=False)
    年份 = Column(Integer, nullable=False, default=0)
    月份 = Column(Integer, nullable=False, default=0)

    序号 = Column(Integer, nullable=True)

    班主任姓名 = Column(String(100), nullable=True)
    口碑量姓名 = Column(String(100), nullable=True)
    口碑量电话 = Column(String(50), nullable=True)

    是否上门 = Column(String(10), nullable=True)
    是否报名 = Column(String(10), nullable=True)

    报名时间 = Column(String(50), nullable=True)
    报名专业 = Column(String(100), nullable=True)
    报名学制 = Column(String(50), nullable=True)

    应收学费 = Column(Integer, nullable=True)
    实交学费 = Column(Integer, nullable=True)

    是否过课时 = Column(String(10), nullable=True)
    是否稳定 = Column(String(10), nullable=True)
    是否退费 = Column(String(10), nullable=True)

    咨询师 = Column(String(100), nullable=True)
    介绍人姓名 = Column(String(100), nullable=True)
    口碑介绍关系 = Column(String(100), nullable=True)
    口碑来源 = Column(String(100), nullable=True)

    创建时间 = Column(DateTime, default=func.current_timestamp())
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())

    __table_args__ = (
        Index(None, "校区名称", "年份", "月份"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

def _migrate():
    global _MIGRATED
    if _MIGRATED:
        return
    ensure_teaching_quality_schema()
    AccountBase.metadata.create_all(bind=engine, tables=[口碑报名登记明细表.__table__], checkfirst=True)
    _MIGRATED = True

def init_reputation_registration_tables():
    _migrate()

def fetch_rows(db: Session, *, 校区名称: str, 年份: int, 月份: int) -> List[口碑报名登记明细表]:
    _migrate()
    return (
        db.query(口碑报名登记明细表)
        .filter(
            口碑报名登记明细表.校区名称 == 校区名称,
            口碑报名登记明细表.年份 == 年份,
            口碑报名登记明细表.月份 == 月份,
        )
        .order_by(口碑报名登记明细表.序号.asc().nullsfirst(), 口碑报名登记明细表.创建时间.asc())
        .all()
    )

def replace_rows(db: Session, *, 校区名称: str, 年份: int, 月份: int, 行列表: List[Dict[str, Any]]):
    _migrate()
    db.query(口碑报名登记明细表).filter(
        口碑报名登记明细表.校区名称 == 校区名称,
        口碑报名登记明细表.年份 == 年份,
        口碑报名登记明细表.月份 == 月份,
    ).delete()

    def _to_int(v) -> Optional[int]:
        try:
            if v in (None, ""):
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

    for i, r in enumerate(行列表, start=1):
        db.add(
            口碑报名登记明细表(
                校区名称=校区名称,
                年份=int(年份 or 0),
                月份=int(月份 or 0),
                序号=_to_int(_get(r, "序号", "serialNumber")) or i,
                班主任姓名=_get(r, "班主任姓名", "instructorName", text_only=True),
                口碑量姓名=_get(r, "口碑量姓名", "reputationName", text_only=True),
                口碑量电话=_get(r, "口碑量电话", "reputationPhone", text_only=True),
                是否上门=_get(r, "是否上门", "isVisit", text_only=True),
                是否报名=_get(r, "是否报名", "isEnroll", text_only=True),
                报名时间=_get(r, "报名时间", "enrollmentTime", text_only=True),
                报名专业=_get(r, "报名专业", "enrollmentMajor", text_only=True),
                报名学制=_get(r, "报名学制", "enrollmentDuration", text_only=True),
                应收学费=_to_int(_get(r, "应收学费", "receivableTuition")),
                实交学费=_to_int(_get(r, "实交学费", "actualTuition")),
                是否过课时=_get(r, "是否过课时", "isExceededClassHours", text_only=True),
                是否稳定=_get(r, "是否稳定", "isStable", text_only=True),
                是否退费=_get(r, "是否退费", "isRefund", text_only=True),
                咨询师=_get(r, "咨询师", "consultant", text_only=True),
                介绍人姓名=_get(r, "介绍人姓名", "introducerName", text_only=True),
                口碑介绍关系=_get(r, "口碑介绍关系", "reputationRelationship", text_only=True),
                口碑来源=_get(r, "口碑来源", "reputationSource", text_only=True),
            )
        )
    db.flush()

