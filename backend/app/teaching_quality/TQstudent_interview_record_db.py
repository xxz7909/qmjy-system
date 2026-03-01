"""
教学质量模块 - 学员访谈记录表 数据库与辅助函数
Schema: teaching_quality

表：teaching_quality."学员访谈记录表"
- 记录ID serial PK
- 校区名称 varchar(50) not null
- 年份 int not null
- 月份 int not null (1..12)
- 访谈类型 varchar(20) not null ('学员访谈', '家长访谈', '毕业生访谈')
- 序号 int not null
- 姓名 varchar(100)
- 班级 varchar(100)
- 咨询师 varchar(50)
- 学历 varchar(50)
- 籍贯 varchar(100)
- 入学时间 date
- 访谈时间 date
- 访谈记录 text (存储多条记录的文本块)
唯一：校区名称 + 年份 + 月份 + 访谈类型 + 序号
索引：校区名称 + 年份 + 月份 + 访谈类型
"""
from typing import List, Dict, Any, Optional
from sqlalchemy import text, Column, Integer, String, Text, Date, DateTime, UniqueConstraint, Index
from sqlalchemy.sql import func
from sqlalchemy.orm import Session
from datetime import date as pydate

from app.models.user import Base as AccountBase
from app.core.database import engine, ensure_teaching_quality_schema

class 学员访谈记录表(AccountBase):
    __tablename__ = "学员访谈记录表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True)
    校区名称 = Column(String(50), nullable=False)
    年份 = Column(Integer, nullable=False)
    月份 = Column(Integer, nullable=False)
    访谈类型 = Column(String(20), nullable=False)
    序号 = Column(Integer, nullable=False)

    姓名 = Column("姓名", String(100), nullable=True)
    专业名称 = Column("专业名称", String(100), nullable=True)
    班级 = Column("班级", String(100), nullable=True)
    咨询师 = Column("咨询师", String(50), nullable=True)
    # 显式指定列名，避免不同环境/反射/编码导致取值为 None
    班主任 = Column("班主任", String(50), nullable=True)
    学历 = Column("学历", String(50), nullable=True)
    籍贯 = Column("籍贯", String(100), nullable=True)
    入学时间 = Column("入学时间", Date, nullable=True)
    访谈时间 = Column("访谈时间", Date, nullable=True)
    访谈记录 = Column("访谈记录", Text, nullable=True)

    创建时间 = Column(DateTime, default=func.current_timestamp())
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())

    __table_args__ = (
        # 唯一约束必须包含班主任字段，避免不同班主任的数据相互覆盖
        UniqueConstraint("校区名称", "年份", "月份", "访谈类型", "班主任", "序号", name="uq_访谈记录_维度序号"),
        # Index 移至 _migrate() 中手动创建，避免重复定义导致 DuplicateTable 错误
        Index("idx_访谈记录_维度", "校区名称", "年份", "月份", "访谈类型"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

def _migrate():
    ensure_teaching_quality_schema()
    AccountBase.metadata.create_all(bind=engine, tables=[学员访谈记录表.__table__])

def init_student_interview_tables():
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

def fetch_interview_rows(
    db: Session,
    *,
    校区名称: str,
    年份: int,
    月份: int,
    访谈类型: str,
    班主任: Optional[str] = None,
) -> List[学员访谈记录表]:
    _migrate()
    q = db.query(学员访谈记录表).filter(
        学员访谈记录表.校区名称 == 校区名称,
        学员访谈记录表.年份 == 年份,
        学员访谈记录表.月份 == 月份,
        学员访谈记录表.访谈类型 == 访谈类型,
    )
    if 班主任:
        q = q.filter(学员访谈记录表.班主任 == 班主任)

    return q.order_by(学员访谈记录表.序号).all()

def replace_interview_rows(
    db: Session,
    *,
    校区名称: str,
    年份: int,
    月份: int,
    访谈类型: str,
    行列表: List[Dict[str, Any]],
    班主任: Optional[str] = None,
):
    _migrate()
    # 删除时需要根据班主任进行过滤，避免覆盖其他班主任的数据
    q = db.query(学员访谈记录表).filter(
        学员访谈记录表.校区名称 == 校区名称,
        学员访谈记录表.年份 == 年份,
        学员访谈记录表.月份 == 月份,
        学员访谈记录表.访谈类型 == 访谈类型,
    )
    if 班主任:
        q = q.filter(学员访谈记录表.班主任 == 班主任)
    q.delete()

    for row in sorted(行列表, key=lambda x: x.get("序号", 0)):
        db.add(
            学员访谈记录表(
                校区名称=校区名称,
                年份=年份,
                月份=月份,
                访谈类型=访谈类型,
                序号=row.get("序号", 0),
                姓名=row.get("姓名"),
                专业名称=row.get("专业名称"),
                班级=row.get("班级"),
                咨询师=row.get("咨询师"),
                班主任=row.get("班主任"),
                学历=row.get("学历"),
                籍贯=row.get("籍贯"),
                入学时间=_to_date(row.get("入学时间")),
                访谈时间=_to_date(row.get("访谈时间")),
                访谈记录=row.get("访谈记录"),
            )
        )
    db.flush()

