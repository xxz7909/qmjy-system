"""
教学质量模块 - 校区教质部新生维稳月度个人统计表（年维度保存明细行）
Schema: teaching_quality

维度：校区名称 + 年份 + 月份 + 姓名（唯一）
仅存明细行（不存合计），前端自行统计展示。
"""
from typing import List, Dict, Any, Optional
from sqlalchemy import Column, Integer, String, Text, DateTime, UniqueConstraint, Index, text
from sqlalchemy.sql import func
from sqlalchemy.orm import Session
import threading

from app.core.database import TQBase as AccountBase
from app.core.database import engine, ensure_teaching_quality_schema

_init_lock = threading.Lock()
_initialized = False

class 每月个人新生维稳统计表(AccountBase):
    __tablename__ = "每月个人新生维稳统计表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True)

    校区名称 = Column(String(50), nullable=False)
    年份 = Column(Integer, nullable=False, default=0)
    月份 = Column(Integer, nullable=False, default=0)
    姓名 = Column(String(100), nullable=False)

    交接人数 = Column(Integer, nullable=True)
    报到人数 = Column(Integer, nullable=True)
    稳定过课时人数 = Column(Integer, nullable=True)
    未过课时人数 = Column(Integer, nullable=True)
    回全款人数 = Column(Integer, nullable=True)
    仍欠费人数 = Column(Integer, nullable=True)
    欠费总金额 = Column(Integer, nullable=True)
    退费人数 = Column(Integer, nullable=True)
    退费情况说明 = Column(Text, nullable=True)

    创建时间 = Column(DateTime, default=func.current_timestamp())
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())

    __table_args__ = (
        UniqueConstraint("校区名称", "年份", "月份", "姓名"),
        # Index 移至 _migrate() 中手动创建，避免重复定义
        Index("ix_teaching_quality_每月个人新生维稳统计表_校区名称", "校区名称", "年份", "月份"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

def _migrate():
    global _initialized
    with _init_lock:
        if _initialized:
            return
        ensure_teaching_quality_schema()
        AccountBase.metadata.create_all(bind=engine, tables=[每月个人新生维稳统计表.__table__], checkfirst=True)
        _initialized = True

def init_monthly_personal_new_stu_stability_tables():
    _migrate()

def fetch_rows(db: Session, *, 校区名称: str, 年份: int) -> List[每月个人新生维稳统计表]:
    _migrate()
    return (
        db.query(每月个人新生维稳统计表)
        .filter(
            每月个人新生维稳统计表.校区名称 == 校区名称,
            每月个人新生维稳统计表.年份 == 年份,
        )
        .order_by(每月个人新生维稳统计表.月份, 每月个人新生维稳统计表.姓名)
        .all()
    )

def replace_rows(
    db: Session,
    *,
    校区名称: str,
    年份: int,
    行列表: List[Dict[str, Any]],
):
    """覆盖写入某校区某年的所有明细行。"""
    _migrate()
    db.query(每月个人新生维稳统计表).filter(
        每月个人新生维稳统计表.校区名称 == 校区名称,
        每月个人新生维稳统计表.年份 == 年份,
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

    for r in 行列表:
        月份 = _to_int(_get(r, "月份", "month")) or 0
        姓名 = _get(r, "姓名", "name", text_only=True) or ""
        if not 月份 or not 姓名:
            continue
        db.add(
            每月个人新生维稳统计表(
                校区名称=校区名称,
                年份=int(年份 or 0),
                月份=月份,
                姓名=姓名,
                交接人数=_to_int(_get(r, "交接人数", "transferCount")),
                报到人数=_to_int(_get(r, "报到人数", "reportedCount")),
                稳定过课时人数=_to_int(_get(r, "稳定过课时人数", "stableCount")),
                未过课时人数=_to_int(_get(r, "未过课时人数", "unstableCount")),
                回全款人数=_to_int(_get(r, "回全款人数", "fullRefundCount")),
                仍欠费人数=_to_int(_get(r, "仍欠费人数", "arrearsCount")),
                欠费总金额=_to_int(_get(r, "欠费总金额", "arrearsAmount")),
                退费人数=_to_int(_get(r, "退费人数", "refundCount")),
                退费情况说明=_get(r, "退费情况说明", "refundNote", text_only=True),
            )
        )
    db.flush()

