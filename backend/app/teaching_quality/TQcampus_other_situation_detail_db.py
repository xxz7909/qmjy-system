"""
教学质量模块 - 校区教质部其他情况明细表（按月保存明细行，可编辑）
Schema: teaching_quality

维度：校区名称 + 年份 + 月份 + 身份证号（唯一）
前端编辑保存时按月覆盖写入。
"""
from typing import List, Dict, Any, Optional
from sqlalchemy import Column, Integer, String, Text, DateTime, UniqueConstraint, Index, text
from sqlalchemy.sql import func
from sqlalchemy.orm import Session

from app.core.database import TQBase as AccountBase
from app.core.database import engine, ensure_teaching_quality_schema

class 其他情况明细表(AccountBase):
    __tablename__ = "其他情况明细表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True)

    校区名称 = Column(String(50), nullable=False)
    年份 = Column(Integer, nullable=False, default=0)
    月份 = Column(Integer, nullable=False, default=0)

    序号 = Column(Integer, nullable=True)
    姓名 = Column(String(100), nullable=True)
    性别 = Column(String(10), nullable=True)
    入学时间 = Column(String(50), nullable=True)
    入学年龄 = Column(String(50), nullable=True)
    校区来源 = Column(String(120), nullable=True)
    咨询师 = Column(String(100), nullable=True)
    应收学费金额 = Column(Integer, nullable=True)
    身份证号 = Column(String(50), nullable=True)
    所报专业 = Column(String(100), nullable=True)
    学制 = Column(String(50), nullable=True)
    班主任姓名 = Column(String(100), nullable=True)
    学员状态 = Column(String(100), nullable=True)
    学历 = Column(String(90), nullable=True)
    专业 = Column(String(120), nullable=True)
    毕业学校 = Column(String(200), nullable=True)
    最高学历证书及性质 = Column(Text, nullable=True)
    联系电话 = Column(String(50), nullable=True)
    家长电话 = Column(String(50), nullable=True)
    通信地址 = Column(Text, nullable=True)
    户口性质 = Column(String(50), nullable=True)
    就读方式 = Column(String(50), nullable=True)
    现住址 = Column(Text, nullable=True)
    是否承诺注册学历 = Column(String(10), nullable=True)
    承诺注册学历性质级别名称 = Column(Text, nullable=True)
    是否已注册中专大专 = Column(String(10), nullable=True)
    所注册学校 = Column(String(200), nullable=True)
    已上课时数周期时长 = Column(Text, nullable=True)
    所学过的课程名称 = Column(Text, nullable=True)
    剩余没学的课程名称及剩余课时数 = Column(Text, nullable=True)
    情况说明 = Column(Text, nullable=True)
    目前学生和家长的想法 = Column(Text, nullable=True)
    下一步对他的工作计划 = Column(Text, nullable=True)
    入学协议签署情况 = Column(String(100), nullable=True)
    放弃就业声明 = Column(String(100), nullable=True)
    备注 = Column(Text, nullable=True)

    创建时间 = Column(DateTime, default=func.current_timestamp())
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())

    __table_args__ = (
        UniqueConstraint("校区名称", "年份", "月份", "身份证号"),
        Index(None, "校区名称", "年份", "月份"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

def _migrate():
    ensure_teaching_quality_schema()
    AccountBase.metadata.create_all(bind=engine, tables=[其他情况明细表.__table__], checkfirst=True)

def init_other_situation_detail_tables():
    _migrate()

def fetch_rows(db: Session, *, 校区名称: str, 年份: int, 月份: int) -> List[其他情况明细表]:
    _migrate()
    return (
        db.query(其他情况明细表)
        .filter(
            其他情况明细表.校区名称 == 校区名称,
            其他情况明细表.年份 == 年份,
            其他情况明细表.月份 == 月份,
        )
        .order_by(其他情况明细表.序号.asc().nullsfirst(), 其他情况明细表.姓名.asc())
        .all()
    )

def replace_rows(db: Session, *, 校区名称: str, 年份: int, 月份: int, 行列表: List[Dict[str, Any]]):
    _migrate()
    db.query(其他情况明细表).filter(
        其他情况明细表.校区名称 == 校区名称,
        其他情况明细表.年份 == 年份,
        其他情况明细表.月份 == 月份,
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
        姓名 = _get(r, "姓名", "studentName", text_only=True)
        身份证 = _get(r, "身份证号", "idCard", text_only=True)
        if not (姓名 or 身份证):
            continue
        db.add(
            其他情况明细表(
                校区名称=校区名称,
                年份=int(年份 or 0),
                月份=int(月份 or 0),
                序号=_to_int(_get(r, "序号", "serialNumber")),
                姓名=姓名,
                性别=_get(r, "性别", "gender", text_only=True),
                入学时间=_get(r, "入学时间", "enrollDate", text_only=True),
                入学年龄=_get(r, "入学年龄", "enrollAge", text_only=True),
                校区来源=_get(r, "校区来源", "campusSource", text_only=True),
                咨询师=_get(r, "咨询师", "consultant", text_only=True),
                应收学费金额=_to_int(_get(r, "应收学费金额", "receivableTuition")),
                身份证号=身份证,
                所报专业=_get(r, "所报专业", "reportedMajor", text_only=True),
                学制=_get(r, "学制", "educationSystem", text_only=True),
                班主任姓名=_get(r, "班主任姓名", "headTeacherName", text_only=True),
                学员状态=_get(r, "学员状态", "studentStatus", text_only=True),
                学历=_get(r, "学历", "education", text_only=True),
                专业=_get(r, "专业", "major", text_only=True),
                毕业学校=_get(r, "毕业学校", "graduatedSchool", text_only=True),
                最高学历证书及性质=_get(r, "目前所获最高学历证书及性质", "highestDegree", text_only=True),
                联系电话=_get(r, "联系电话", "contactPhone", text_only=True),
                家长电话=_get(r, "家长电话", "parentPhone", text_only=True),
                通信地址=_get(r, "通信地址", "mailingAddress", text_only=True),
                户口性质=_get(r, "户口性质", "householdType", text_only=True),
                就读方式=_get(r, "就读方式", "studyMode", text_only=True),
                现住址=_get(r, "现住址", "currentAddress", text_only=True),
                是否承诺注册学历=_get(r, "是否承诺注册学历", "hasRegistrationCommitment", text_only=True),
                承诺注册学历性质级别名称=_get(r, "承诺注册学历性质级别名称", "registrationCommitmentDetails", text_only=True),
                是否已注册中专大专=_get(r, "是否已注册中专大专", "hasRegistered", text_only=True),
                所注册学校=_get(r, "所注册学校", "registeredSchool", text_only=True),
                已上课时数周期时长=_get(r, "已上课时数、周期时长", "completedCoursesInfo", text_only=True),
                所学过的课程名称=_get(r, "所学过的课程名称", "completedCoursesNames", text_only=True),
                剩余没学的课程名称及剩余课时数=_get(r, "剩余没学的课程名称及剩余课时数", "remainingCoursesInfo", text_only=True),
                情况说明=_get(r, "学生情况说明（详细）", "situationDescription", text_only=True),
                目前学生和家长的想法=_get(r, "目前学生和家长的想法", "studentParentThoughts", text_only=True),
                下一步对他的工作计划=_get(r, "下一步对他的工作计划", "nextWorkPlan", text_only=True),
                入学协议签署情况=_get(r, "入学协议签署情况", "enrollmentAgreementStatus", text_only=True),
                放弃就业声明=_get(r, "放弃就业声明", "employmentWaiverStatement", text_only=True),
                备注=_get(r, "备注", "remarks", text_only=True),
            )
        )
    db.flush()

