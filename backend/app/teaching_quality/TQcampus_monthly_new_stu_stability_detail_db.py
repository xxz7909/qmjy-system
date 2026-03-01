"""
教学质量模块 - 校区教质部当月新生维稳明细表（按月保存明细行，可编辑）
Schema: teaching_quality

维度：校区名称 + 年份 + 月份 + 序号（唯一）
前端编辑保存时按月覆盖写入。
"""
from typing import List, Dict, Any, Optional
from sqlalchemy import Column, Integer, String, Text, DateTime, UniqueConstraint, Index, text
from sqlalchemy.sql import func
from sqlalchemy.orm import Session

from app.core.database import TQBase as AccountBase
from app.core.database import engine, ensure_teaching_quality_schema

class 当月新生维稳明细表(AccountBase):
    __tablename__ = "当月新生维稳明细表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True)

    校区名称 = Column(String(50), nullable=False)
    年份 = Column(Integer, nullable=False, default=0)
    月份 = Column(Integer, nullable=False, default=0)

    序号 = Column(Integer, nullable=True)
    班主任姓名 = Column(String(100), nullable=True)
    新生姓名 = Column(String(100), nullable=True)
    报名时间 = Column(String(50), nullable=True)
    报道时间 = Column(String(50), nullable=True)
    报名专业 = Column(String(100), nullable=True)
    报名学制 = Column(String(50), nullable=True)
    应收学费 = Column(Integer, nullable=True)
    报名交费金额 = Column(Integer, nullable=True)
    补款金额 = Column(Integer, nullable=True)
    仍欠费金额 = Column(Integer, nullable=True)
    是否全款 = Column(String(10), nullable=True)
    是否贷款 = Column(String(10), nullable=True)
    是否过课时 = Column(String(10), nullable=True)
    试学周期 = Column(String(100), nullable=True)
    是否退费 = Column(String(10), nullable=True)
    退费时间 = Column(String(50), nullable=True)
    退费情况说明 = Column(Text, nullable=True)
    咨询师 = Column(String(100), nullable=True)
    教员 = Column(String(100), nullable=True)  # 新增教员字段
    是否住宿 = Column(String(10), nullable=True)
    宿舍名 = Column(String(200), nullable=True)
    备注 = Column(Text, nullable=True)

    创建时间 = Column(DateTime, default=func.current_timestamp())
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())

    __table_args__ = (
        UniqueConstraint("校区名称", "年份", "月份", "序号"),
        # Index 移至 _migrate() 中手动创建，避免重复定义
        Index("ix_teaching_quality_当月新生维稳明细表_校区名称", "校区名称", "年份", "月份"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

def _migrate():
    ensure_teaching_quality_schema()
    AccountBase.metadata.create_all(bind=engine, tables=[当月新生维稳明细表.__table__], checkfirst=True)

def init_monthly_new_stu_stability_detail_tables():
    _migrate()

def init_new_stu_arrears_detail_tables():
    _migrate()

def fetch_rows(db: Session, *, 校区名称: str, 年份: int, 月份: int) -> List[当月新生维稳明细表]:
    _migrate()
    return (
        db.query(当月新生维稳明细表)
        .filter(
            当月新生维稳明细表.校区名称 == 校区名称,
            当月新生维稳明细表.年份 == 年份,
            当月新生维稳明细表.月份 == 月份,
        )
        .order_by(当月新生维稳明细表.序号.asc().nullsfirst(), 当月新生维稳明细表.新生姓名.asc().nullsfirst())
        .all()
    )

def fetch_rows_by_year(db: Session, *, 校区名称: str, 年份: int) -> List[当月新生维稳明细表]:
    """获取某校区某年全年的明细行（跨月份）。"""
    _migrate()
    return (
        db.query(当月新生维稳明细表)
        .filter(
            当月新生维稳明细表.校区名称 == 校区名称,
            当月新生维稳明细表.年份 == 年份,
        )
        .order_by(
            当月新生维稳明细表.月份.asc().nullsfirst(),
            当月新生维稳明细表.序号.asc().nullsfirst(),
            当月新生维稳明细表.新生姓名.asc().nullsfirst(),
        )
        .all()
    )

def fetch_arrears_rows(db: Session, *, 校区名称: str) -> List[当月新生维稳明细表]:
    """获取某校区所有仍欠费金额 != 0 的明细行（跨年月）。"""
    _migrate()
    return (
        db.query(当月新生维稳明细表)
        .filter(
            当月新生维稳明细表.校区名称 == 校区名称,
            当月新生维稳明细表.仍欠费金额.isnot(None),
            当月新生维稳明细表.仍欠费金额 != 0,
        )
        .order_by(
            当月新生维稳明细表.年份.desc(),
            当月新生维稳明细表.月份.desc(),
            当月新生维稳明细表.序号.asc().nullsfirst(),
        )
        .all()
    )

def replace_rows(db: Session, *, 校区名称: str, 年份: int, 月份: int, 行列表: List[Dict[str, Any]]):
    _migrate()
    # 覆盖写入：先删后插
    db.query(当月新生维稳明细表).filter(
        当月新生维稳明细表.校区名称 == 校区名称,
        当月新生维稳明细表.年份 == 年份,
        当月新生维稳明细表.月份 == 月份,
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
        姓名 = _get(r, "新生姓名", "studentName", text_only=True)
        if not 姓名 and not _get(r, "班主任姓名", "classTeacherName", text_only=True):
            # 跳过完全空白行
            continue
        db.add(
            当月新生维稳明细表(
                校区名称=校区名称,
                年份=int(年份 or 0),
                月份=int(月份 or 0),
                序号=_to_int(_get(r, "序号", "serialNumber")),
                班主任姓名=_get(r, "班主任姓名", "classTeacherName", text_only=True),
                新生姓名=_get(r, "新生姓名", "studentName", text_only=True),
                报名时间=_get(r, "报名时间", "signUpDate", text_only=True),
                报道时间=_get(r, "报道时间", "reportDate", text_only=True),
                报名专业=_get(r, "报名专业", "major", text_only=True),
                报名学制=_get(r, "报名学制", "programLength", text_only=True),
                应收学费=_to_int(_get(r, "应收学费", "tuitionShould")),
                报名交费金额=_to_int(_get(r, "报名交费金额", "tuitionPaid")),
                补款金额=_to_int(_get(r, "补款金额", "additionalPayment")),
                仍欠费金额=_to_int(_get(r, "仍欠费金额", "arrearsAmount")),
                是否全款=_get(r, "是否全款", "isFullPayment", text_only=True),
                是否贷款=_get(r, "是否贷款", "isLoan", text_only=True),
                是否过课时=_get(r, "是否过课时", "hasAttendedClass", text_only=True),
                试学周期=_get(r, "试学周期", "trialPeriod", text_only=True),
                是否退费=_get(r, "是否退费", "isRefund", text_only=True),
                退费时间=_get(r, "退费时间", "refundTime", text_only=True),
                退费情况说明=_get(r, "退费情况说明", "refundNote", text_only=True),
                咨询师=_get(r, "咨询师", "consultant", text_only=True),
                教员=_get(r, "教员", "instructor", text_only=True),
                是否住宿=_get(r, "是否住宿", "hasAccommodation", text_only=True),
                宿舍名=_get(r, "宿舍名", "dormName", text_only=True),
                备注=_get(r, "备注", "remark", text_only=True),
            )
        )
    db.flush()

