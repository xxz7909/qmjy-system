"""
教学质量模块 - 校区教质部月度个人统计学员异动表（年维度保存明细行）
Schema: teaching_quality

维度：校区名称 + 年份 + 月份 + 姓名（唯一）
仅存明细行（不存合计），前端自行统计展示。
"""
from typing import List, Dict, Any, Optional
from sqlalchemy import Column, Integer, String, Text, DateTime, UniqueConstraint, Index, text
from sqlalchemy.sql import func
from sqlalchemy.orm import Session

from app.core.database import TQBase as AccountBase
from app.core.database import engine, ensure_teaching_quality_schema

class 每月个人学员异动统计表(AccountBase):
    __tablename__ = "每月个人学员异动统计表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True)

    校区名称 = Column(String(50), nullable=False)
    年份 = Column(Integer, nullable=False, default=0)
    月份 = Column(Integer, nullable=False, default=0)
    姓名 = Column(String(100), nullable=False)

    累计带生人数 = Column(Integer, nullable=True)
    新生退费人数 = Column(Integer, nullable=True)
    老生退费人数 = Column(Integer, nullable=True)
    退费总人数 = Column(Integer, nullable=True)
    休学人数 = Column(Integer, nullable=True)
    长期请假人数 = Column(Integer, nullable=True)
    长期不上课人数 = Column(Integer, nullable=True)
    寒暑假人数 = Column(Integer, nullable=True)
    其他情况人数 = Column(Integer, nullable=True)
    异动总人数 = Column(Integer, nullable=True)

    备注 = Column(Text, nullable=True)

    创建时间 = Column(DateTime, default=func.current_timestamp())
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())

    __table_args__ = (
        UniqueConstraint("校区名称", "年份", "月份", "姓名"),
        Index(None, "校区名称", "年份", "月份"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

def _migrate():
    ensure_teaching_quality_schema()
    AccountBase.metadata.create_all(bind=engine, tables=[每月个人学员异动统计表.__table__], checkfirst=True)

def init_monthly_personal_stu_movement_tables():
    _migrate()

def fetch_rows(db: Session, *, 校区名称: str, 年份: int) -> List[每月个人学员异动统计表]:
    _migrate()
    return (
        db.query(每月个人学员异动统计表)
        .filter(
            每月个人学员异动统计表.校区名称 == 校区名称,
            每月个人学员异动统计表.年份 == 年份,
        )
        .order_by(每月个人学员异动统计表.月份, 每月个人学员异动统计表.姓名)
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
    db.query(每月个人学员异动统计表).filter(
        每月个人学员异动统计表.校区名称 == 校区名称,
        每月个人学员异动统计表.年份 == 年份,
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
            每月个人学员异动统计表(
                校区名称=校区名称,
                年份=int(年份 or 0),
                月份=月份,
                姓名=姓名,
                累计带生人数=_to_int(_get(r, "累计带生人数", "totalStudents")),
                新生退费人数=_to_int(_get(r, "新生退费人数", "newRefundCount")),
                老生退费人数=_to_int(_get(r, "老生退费人数", "oldRefundCount")),
                退费总人数=_to_int(_get(r, "退费总人数", "totalRefundCount")),
                休学人数=_to_int(_get(r, "休学人数", "suspensionCount")),
                长期请假人数=_to_int(_get(r, "长期请假人数", "longLeaveCount")),
                长期不上课人数=_to_int(_get(r, "长期不上课人数", "longNoClassCount")),
                寒暑假人数=_to_int(_get(r, "寒暑假人数", "holidayCount")),
                其他情况人数=_to_int(_get(r, "其他情况人数", "otherCount")),
                异动总人数=_to_int(_get(r, "异动总人数", "totalMovementCount")),
                备注=_get(r, "备注", "remark", text_only=True),
            )
        )
    db.flush()

