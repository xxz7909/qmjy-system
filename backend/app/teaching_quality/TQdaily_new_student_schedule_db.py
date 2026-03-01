"""
教学质量模块 - 每日新生安排表 数据库与辅助函数（PostgreSQL teaching_quality schema）
一页一表：frontend 4-stu-stability/1-daily-new-student-schedule 对应此表。

表：teaching_quality."每日新生安排表"
- 记录ID serial PK
- 校区名称 varchar(50) not null
- 记录日期 date not null （页面右上角选择的日期）
- 序号 int not null（行序）
- 姓名 varchar(100)
- 年龄 int
- 性别 varchar(10)
- 所报专业 varchar(100)
- 学制 varchar(50)
- 抗拒点关注点 text
- 应收金额 double precision
- 已收金额 double precision
- 欠费金额 double precision
- 预计回款时间 date
- 授课内容 text
- 授课地点 varchar(100)
- 入学日期 date
- 上课天数 int
- 规划师 varchar(50)
- 班主任 varchar(50)
- 教员 varchar(50)
- 备注 text
- 填表人 varchar(50)
- 填表时间 date
唯一：校区名称 + 记录日期 + 序号
索引：校区名称 + 记录日期
"""
from typing import List, Dict, Any
from sqlalchemy import Column, Integer, String, Text, Date, DateTime, Index, UniqueConstraint, Float, text
from sqlalchemy.sql import func
from sqlalchemy.orm import Session

from app.core.database import TQBase as AccountBase
from app.core.database import engine, ensure_teaching_quality_schema
from datetime import date as pydate

class 每日新生安排表(AccountBase):
    __tablename__ = "每日新生安排表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True)
    校区名称 = Column(String(50), nullable=False)
    记录日期 = Column(Date, nullable=False)
    序号 = Column(Integer, nullable=False)

    姓名 = Column(String(100), nullable=True)
    年龄 = Column(Integer, nullable=True)
    性别 = Column(String(10), nullable=True)
    所报专业 = Column(String(100), nullable=True)
    学制 = Column(String(50), nullable=True)
    抗拒点关注点 = Column(Text, nullable=True)
    应收金额 = Column(Float, nullable=True)
    已收金额 = Column(Float, nullable=True)
    欠费金额 = Column(Float, nullable=True)
    预计回款时间 = Column(Date, nullable=True)
    授课内容 = Column(Text, nullable=True)
    授课地点 = Column(String(100), nullable=True)
    入学日期 = Column(Date, nullable=True)
    上课天数 = Column(Integer, nullable=True)
    规划师 = Column(String(50), nullable=True)
    班主任 = Column(String(50), nullable=True)
    教员 = Column(String(50), nullable=True)
    备注 = Column(Text, nullable=True)
    填表人 = Column(String(50), nullable=True)
    填表时间 = Column(Date, nullable=True)

    创建时间 = Column(DateTime, default=func.current_timestamp())
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())

    __table_args__ = (
        UniqueConstraint("校区名称", "记录日期", "序号", name="uq_新生安排_校区日期序号"),
        # Index 移至 _migrate() 中手动创建，避免重复定义导致 DuplicateTable 错误
        Index("idx_新生安排_校区日期", "校区名称", "记录日期"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

def _migrate():
    ensure_teaching_quality_schema()
    AccountBase.metadata.create_all(bind=engine, tables=[每日新生安排表.__table__])
def init_daily_new_student_tables():
    _migrate()

def _to_date(val):
    if isinstance(val, pydate):
        return val
    if isinstance(val, str) and val:
        try:
            return pydate.fromisoformat(val)
        except Exception:
            return None
    return None

def fetch_daily_rows(db: Session, *, 校区名称: str, 记录日期: pydate) -> List[每日新生安排表]:
    _migrate()
    return (
        db.query(每日新生安排表)
        .filter(每日新生安排表.校区名称 == 校区名称, 每日新生安排表.记录日期 == 记录日期)
        .order_by(每日新生安排表.序号)
        .all()
    )

def replace_daily_rows(
    db: Session,
    *,
    校区名称: str,
    记录日期: pydate,
    行列表: List[Dict[str, Any]],
):
    _migrate()
    db.query(每日新生安排表).filter(每日新生安排表.校区名称 == 校区名称, 每日新生安排表.记录日期 == 记录日期).delete()

    for row in sorted(行列表, key=lambda x: x.get("序号", 0)):
        db.add(
            每日新生安排表(
                校区名称=校区名称,
                记录日期=记录日期,
                序号=row.get("序号", 0),
                姓名=row.get("姓名"),
                年龄=row.get("年龄"),
                性别=row.get("性别"),
                所报专业=row.get("所报专业"),
                学制=row.get("学制"),
                抗拒点关注点=row.get("抗拒点关注点"),
                应收金额=row.get("应收金额"),
                已收金额=row.get("已收金额"),
                欠费金额=row.get("欠费金额"),
                预计回款时间=_to_date(row.get("预计回款时间")),
                授课内容=row.get("授课内容"),
                授课地点=row.get("授课地点"),
                入学日期=_to_date(row.get("入学日期")),
                上课天数=row.get("上课天数"),
                规划师=row.get("规划师"),
                班主任=row.get("班主任"),
                教员=row.get("教员"),
                备注=row.get("备注"),
                填表人=row.get("填表人"),
                填表时间=_to_date(row.get("填表时间")),
            )
        )
    db.flush()

