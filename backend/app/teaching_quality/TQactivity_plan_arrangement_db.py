"""
教学质量模块 - 校区活动计划安排表 数据库与辅助函数
Schema: teaching_quality

表：teaching_quality."校区活动计划安排表"
- 记录ID serial PK
- 校区名称 varchar(50) not null
- 年份 int not null
- 月份 int not null (1..12)
- 序号 int not null
- 时间 varchar(100)
- 地点 varchar(100)
- 活动形式 varchar(100)
- 主要内容 text
- 负责人 varchar(50)
- 预期结果 text
- 过程关键点 text
- 实标结果 text
唯一：校区名称 + 年份 + 月份 + 序号
索引：校区名称 + 年份 + 月份
"""
from typing import List, Dict, Any
from sqlalchemy import text, Column, Integer, String, Text, DateTime, Index, UniqueConstraint
from sqlalchemy.sql import func
from sqlalchemy.orm import Session

from app.core.database import TQBase as AccountBase
from app.core.database import engine, ensure_teaching_quality_schema

class 校区活动计划安排表(AccountBase):
    __tablename__ = "校区活动计划安排表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True)
    校区名称 = Column(String(50), nullable=False)
    年份 = Column(Integer, nullable=False)
    月份 = Column(Integer, nullable=False)
    序号 = Column(Integer, nullable=False)

    时间 = Column(String(100), nullable=True)
    地点 = Column(String(100), nullable=True)
    活动形式 = Column(String(100), nullable=True)
    主要内容 = Column(Text, nullable=True)
    负责人 = Column(String(50), nullable=True)
    预期结果 = Column(Text, nullable=True)
    过程关键点 = Column(Text, nullable=True)
    实标结果 = Column(Text, nullable=True)

    创建时间 = Column(DateTime, default=func.current_timestamp())
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())

    __table_args__ = (
        UniqueConstraint("校区名称", "年份", "月份", "序号", name="uq_校区活动计划_维度序号"),
        # Index 移至 _migrate() 中手动创建，避免重复定义导致 DuplicateTable 错误
        Index("idx_校区活动计划_维度", "校区名称", "年份", "月份"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

def _migrate():
    ensure_teaching_quality_schema()
    AccountBase.metadata.create_all(bind=engine, tables=[校区活动计划安排表.__table__])
def init_activity_plan_tables():
    _migrate()

def fetch_activity_plan_rows(
    db: Session, *, 校区名称: str, 年份: int, 月份: int
) -> List[校区活动计划安排表]:
    _migrate()
    return (
        db.query(校区活动计划安排表)
        .filter(
            校区活动计划安排表.校区名称 == 校区名称,
            校区活动计划安排表.年份 == 年份,
            校区活动计划安排表.月份 == 月份,
        )
        .order_by(校区活动计划安排表.序号)
        .all()
    )

def replace_activity_plan_rows(
    db: Session,
    *,
    校区名称: str,
    年份: int,
    月份: int,
    行列表: List[Dict[str, Any]],
):
    _migrate()
    db.query(校区活动计划安排表).filter(
        校区活动计划安排表.校区名称 == 校区名称,
        校区活动计划安排表.年份 == 年份,
        校区活动计划安排表.月份 == 月份,
    ).delete()

    for row in sorted(行列表, key=lambda x: x.get("序号", 0)):
        db.add(
            校区活动计划安排表(
                校区名称=校区名称,
                年份=年份,
                月份=月份,
                序号=row.get("序号", 0),
                时间=row.get("时间"),
                地点=row.get("地点"),
                活动形式=row.get("活动形式"),
                主要内容=row.get("主要内容"),
                负责人=row.get("负责人"),
                预期结果=row.get("预期结果"),
                过程关键点=row.get("过程关键点"),
                实标结果=row.get("实标结果"),
            )
        )
    db.flush()

