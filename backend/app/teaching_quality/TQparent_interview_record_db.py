"""
教学质量模块 - 家长访谈记录表 数据库与辅助函数
Schema: teaching_quality

表：teaching_quality."家长访谈记录表"
- 记录ID serial PK
- 校区名称 varchar(50) not null
- 年份 int not null
- 月份 int not null (1..12)
- 序号 int not null
- 姓名 varchar(100)
- 咨询师 varchar(50)
- 学历 varchar(50)
- 籍贯 varchar(100)
- 入学时间 date
- 访谈记录 text (存储多条记录的文本块)
唯一：校区名称 + 年份 + 月份 + 序号
索引：校区名称 + 年份 + 月份
"""
from typing import List, Dict, Any, Optional
from sqlalchemy import text, Column, Integer, String, Text, Date, DateTime, Index, UniqueConstraint, inspect
from sqlalchemy.sql import func
from sqlalchemy.orm import Session
from datetime import date as pydate

from app.models.user import Base as AccountBase
from app.core.database import engine, ensure_teaching_quality_schema

class 家长访谈记录表(AccountBase):
    __tablename__ = "家长访谈记录表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True)
    校区名称 = Column(String(50), nullable=False)
    年份 = Column(Integer, nullable=False)
    月份 = Column(Integer, nullable=False)
    序号 = Column(Integer, nullable=False)

    姓名 = Column(String(100), nullable=True)
    咨询师 = Column(String(50), nullable=True)
    学历 = Column(String(50), nullable=True)
    籍贯 = Column(String(100), nullable=True)
    入学时间 = Column(Date, nullable=True)
    访谈时间 = Column(Date, nullable=True)
    访谈记录 = Column(Text, nullable=True)
    班主任 = Column(String(50), nullable=True)

    创建时间 = Column(DateTime, default=func.current_timestamp())
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())

    __table_args__ = (
        # 唯一约束必须包含班主任字段，避免不同班主任的数据相互覆盖
        UniqueConstraint("校区名称", "年份", "月份", "班主任", "序号", name="uq_家长访谈记录_维度序号"),
        # Index 移至 _migrate() 中手动创建，避免重复定义导致 DuplicateTable 错误
        Index("idx_家长访谈记录_维度", "校区名称", "年份", "月份"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

def _migrate():
    ensure_teaching_quality_schema()
    # 根据数据库实际状态创建表
    if not inspect(engine).has_table('家长访谈记录表', schema='teaching_quality'):
        AccountBase.metadata.create_all(bind=engine, tables=[家长访谈记录表.__table__])
    with engine.begin() as conn:
        # 检查列是否存在
        inspector = inspect(conn)
        if not inspector.has_table('家长访谈记录表', schema='teaching_quality'):
            return
        columns = [c['name'] for c in inspector.get_columns('家长访谈记录表', schema='teaching_quality')]
        if '访谈时间' not in columns:
            conn.execute(text('ALTER TABLE teaching_quality."家长访谈记录表" ADD COLUMN "访谈时间" DATE'))
        if '班主任' not in columns:
            conn.execute(text('ALTER TABLE teaching_quality."家长访谈记录表" ADD COLUMN "班主任" VARCHAR(50)'))

        
        # 删除旧的唯一约束（不包含班主任字段）
        conn.execute(text('ALTER TABLE teaching_quality."家长访谈记录表" DROP CONSTRAINT IF EXISTS "uq_家长访谈记录_维度序号"'))
        
        # 创建新的唯一约束（包含班主任字段）
        conn.execute(text('ALTER TABLE teaching_quality."家长访谈记录表" ADD CONSTRAINT "uq_家长访谈记录_维度序号" UNIQUE ("校区名称", "年份", "月份", "班主任", "序号")'))

def init_parent_interview_tables():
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
    db: Session, *, 校区名称: str, 年份: int, 月份: int, 班主任: Optional[str] = None
) -> List[家长访谈记录表]:
    _migrate()
    q = (
        db.query(家长访谈记录表)
        .filter(
            家长访谈记录表.校区名称 == 校区名称,
            家长访谈记录表.年份 == 年份,
            家长访谈记录表.月份 == 月份,
        )
    )
    if 班主任:
        q = q.filter(家长访谈记录表.班主任 == 班主任)
    return q.order_by(家长访谈记录表.序号).all()

def replace_interview_rows(
    db: Session,
    *,
    校区名称: str,
    年份: int,
    月份: int,
    行列表: List[Dict[str, Any]],
    班主任: Optional[str] = None,
):
    _migrate()
    # 删除时需要根据班主任进行过滤，避免覆盖其他班主任的数据
    q = db.query(家长访谈记录表).filter(
        家长访谈记录表.校区名称 == 校区名称,
        家长访谈记录表.年份 == 年份,
        家长访谈记录表.月份 == 月份,
    )
    if 班主任:
        q = q.filter(家长访谈记录表.班主任 == 班主任)
    q.delete()

    for row in sorted(行列表, key=lambda x: x.get("序号", 0)):
        db.add(
            家长访谈记录表(
                校区名称=校区名称,
                年份=年份,
                月份=月份,
                序号=row.get("序号", 0),
                姓名=row.get("姓名"),
                咨询师=row.get("咨询师"),
                学历=row.get("学历"),
                籍贯=row.get("籍贯"),
                入学时间=_to_date(row.get("入学时间")),
                访谈时间=_to_date(row.get("访谈时间")),
                访谈记录=row.get("访谈记录"),
                班主任=row.get("班主任"),
            )
        )
    db.flush()

