"""
教学质量模块 - 班级档案表（与班级列表关联）
Schema: teaching_quality

维度：校区名称 + 班级名称
- 可选关联：班级ID -> teaching_quality."班级列表"(id)
- 记录粒度：一名学员一行，按“序号”排序

提供：
- init_class_file_tables()
- fetch_class_file_rows(db, 校区名称, 班级名称)
- replace_class_file_rows(db, 校区名称, 班级名称, 行列表)
"""
from __future__ import annotations
from typing import List, Dict, Any, Optional
from datetime import date as pydate

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Date,
    DateTime,
    Index,
    UniqueConstraint,
    ForeignKey,
    text,
    or_,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import Session

from app.core.database import TQBase as AccountBase
from app.core.database import engine, ensure_teaching_quality_schema

class 班级档案表(AccountBase):
    __tablename__ = "班级档案表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True)
    班级ID = Column(Integer, nullable=True)  # 仅存储关联ID，不加外键约束，避免跨模块装载顺序问题
    校区名称 = Column(String(50), nullable=False)
    班级名称 = Column(String(100), nullable=False)
    序号 = Column(Integer, nullable=False)

    姓名 = Column(String(100))
    性别 = Column(String(10))
    身份证号 = Column(Text)
    入学时间 = Column(Date, nullable=True)
    入学年龄 = Column(String(10))
    学历 = Column(String(50))
    毕业时间 = Column(Date, nullable=True)
    毕业年龄 = Column(String(10))
    最高学历及性质 = Column(String(200))
    校区来源 = Column(String(100))
    招生校区 = Column(String(100))
    咨询师 = Column(String(50))
    所报专业 = Column(String(100))
    学制 = Column(String(50))
    开班时间 = Column(Date, nullable=True)
    应收学费金额 = Column(String(50))  # 以文本存储，避免前端格式差异
    班主任姓名 = Column(String(50))
    往任班主任 = Column(JSONB, nullable=True)  # 存储往任班主任列表
    学员状态 = Column(String(50))
    过往专业 = Column(String(100))
    毕业学校 = Column(String(200))
    联系电话 = Column(String(50))
    家长电话 = Column(String(200))
    通信地址 = Column(Text)
    户口性质 = Column(String(50))
    就读方式 = Column(String(50))
    现住址 = Column(Text)
    是否承诺注册学历 = Column(String(10))
    承诺注册学历性质 = Column(String(50))
    承诺注册学历级别 = Column(String(50))
    学历学校名称 = Column(String(200))
    是否已注册中专或大专 = Column(String(50))
    所注册学校 = Column(String(200))
    备注 = Column(Text)
    审批无需就业 = Column(String(50))

    创建时间 = Column(DateTime, default=func.current_timestamp())
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())

    __table_args__ = (
        UniqueConstraint("校区名称", "班级名称", "序号", name="uq_班级档案_校区班级序号"),
        # Index 移至 _migrate() 中手动创建，避免重复定义
        Index("idx_班级档案_校区班级", "校区名称", "班级名称"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

# =============== 迁移 ===============

_MIGRATED = False

def _migrate():
    global _MIGRATED
    if _MIGRATED:
        return
    ensure_teaching_quality_schema()
    # 使用 checkfirst=True 确保幂等创建
    AccountBase.metadata.create_all(bind=engine, tables=[班级档案表.__table__], checkfirst=True)
    _MIGRATED = True

def init_class_file_tables():
    _migrate()

# =============== 工具 ===============

def _to_date(val) -> Optional[pydate]:
    if isinstance(val, pydate):
        return val
    if isinstance(val, str) and val:
        try:
            return pydate.fromisoformat(val)
        except Exception:
            return None
    return None

# =============== CRUD ===============

def _campus_variants(campus: str) -> List[str]:
    """兼容校区名称：支持'测试'/'测试校区'/' 测试校区 '等。"""
    c0 = (campus or "").strip()
    c1 = c0.rstrip("校区").strip()
    variants = {c0, c1, f"{c1}校区" if c1 else c0}
    return [v for v in variants if v]

def fetch_class_file_rows(db: Session, *, 校区名称: str, 班级名称: str) -> List[班级档案表]:
    _migrate()
    variants = _campus_variants(校区名称)
    return (
        db.query(班级档案表)
        .filter(
            func.trim(班级档案表.校区名称).in_(variants),
            班级档案表.班级名称 == 班级名称,
        )
        .order_by(班级档案表.序号)
        .all()
    )

def replace_class_file_rows(
    db: Session,
    *,
    校区名称: str,
    班级名称: str,
    行列表: List[Dict[str, Any]],
):
    """覆盖写入某校区某班级的班级档案。行元素兼容前端键名与中文键名。"""
    _migrate()
    variants = _campus_variants(校区名称)

    # optional: 关联班级ID
    try:
        from .class_list_db import 班级列表  # type: ignore
        cls_row = (
            db.query(班级列表)
            .filter(func.trim(班级列表.校区).in_(variants), 班级列表.班级名称 == 班级名称)
            .first()
        )
        班级ID: Optional[int] = cls_row.id if cls_row else None
    except Exception:
        班级ID = None

    # 删除同一“逻辑校区”的所有变体，避免出现 campus=测试 与 campus=测试校区 各存一份数据导致前端展示不全
    db.query(班级档案表).filter(
        func.trim(班级档案表.校区名称).in_(variants),
        班级档案表.班级名称 == 班级名称,
    ).delete(synchronize_session=False)

    def _g(d: Dict[str, Any], *keys: str) -> Any:
        for k in keys:
            if k in d and d[k] not in (None, ""):
                return d[k]
        return None

    for r in sorted(行列表, key=lambda x: int((_g(x, "serialNumber", "序号") or 0))):
        db.add(
            班级档案表(
                班级ID=班级ID,
                校区名称=校区名称,
                班级名称=班级名称,
                序号=int(_g(r, "serialNumber", "序号") or 0),
                姓名=_g(r, "name", "姓名"),
                性别=_g(r, "gender", "性别"),
                身份证号=_g(r, "idCard", "身份证号"),
                入学时间=_to_date(_g(r, "enrollmentDate", "入学时间")),
                入学年龄=str(_g(r, "enrollmentAge", "入学年龄") or ""),
                学历=_g(r, "education", "学历"),
                毕业时间=_to_date(_g(r, "graduationDate", "毕业时间")),
                毕业年龄=str(_g(r, "graduationAge", "毕业年龄") or ""),
                最高学历及性质=_g(r, "highestEducationAndType", "最高学历及性质"),
                校区来源=_g(r, "campusSource", "校区来源"),
                招生校区=_g(r, "enrollmentCampus", "招生校区"),
                咨询师=_g(r, "consultant", "咨询师"),
                所报专业=_g(r, "reportedMajor", "所报专业"),
                学制=_g(r, "schoolingLength", "学制"),
                开班时间=_to_date(_g(r, "openingDate", "开班时间")),
                应收学费金额=str(_g(r, "tuitionAmount", "应收学费金额") or ""),
                班主任姓名=_g(r, "headTeacher", "班主任姓名"),
                往任班主任=_g(r, "formerHeadTeachers", "往任班主任"),
                学员状态=_g(r, "studentStatus", "学员状态"),
                过往专业=_g(r, "previousMajor", "过往专业"),
                毕业学校=_g(r, "graduateSchool", "毕业学校"),
                联系电话=_g(r, "phone", "联系电话"),
                家长电话=_g(r, "parentPhone", "家长电话"),
                通信地址=_g(r, "address", "通信地址"),
                户口性质=_g(r, "householdType", "户口性质"),
                就读方式=_g(r, "studyMode", "就读方式"),
                现住址=_g(r, "currentAddress", "现住址"),
                是否承诺注册学历=_g(r, "promisedRegisterEducation", "是否承诺注册学历"),
                承诺注册学历性质=_g(r, "promisedEducationNature", "承诺注册学历性质"),
                承诺注册学历级别=_g(r, "promisedEducationLevel", "承诺注册学历级别"),
                学历学校名称=_g(r, "educationSchoolName", "学历学校名称"),
                是否已注册中专或大专=_g(r, "registeredSecondaryOrCollege", "是否已注册中专/大专"),
                所注册学校=_g(r, "registeredSchool", "所注册学校"),
                备注=_g(r, "remark", "备注"),
                审批无需就业=_g(r, "employmentApprovalStatus", "审批无需就业"),
            )
        )
    db.flush()

