"""
教学质量模块 - 教质经理KPI计划 数据库与辅助函数（PostgreSQL teaching_quality schema）
文件位置：backend/app/teaching-quality

表：teaching_quality."教质经理KPI计划表"
- 记录ID serial PK
- 校区名称 varchar(50)
- 年份 int（可选；前端未筛选时可传当前年份）
- 月份 int（可选；前端未筛选时可传当前月份或固定0）
- 序号 int          （行序）
- 姓名 varchar(50)  （可为空）
- 项目指标 varchar(50)  （业务指标/管理指标）
- KPI指标 varchar(50)
- KPI名称 varchar(200)
- 计算细则 text
- 数据来源 varchar(100)
- 权重 numeric
- 项目描述 text
- 自我打分 numeric
- 上级领导打分 numeric
- KPI值 numeric
- 备注 text
- 行类型 varchar(20) （data/total）
- 创建时间/更新时间

唯一：校区名称 + 年份 + 月份 + 姓名 + 序号
索引：校区名称 + 年份 + 月份
"""
from typing import List, Dict, Any, Optional
from sqlalchemy import Column, Integer, String, Text, DateTime, Index, UniqueConstraint, Float, text
from sqlalchemy.sql import func
from sqlalchemy.orm import Session

from app.models.user import Base as AccountBase
from app.core.database import engine, ensure_teaching_quality_schema

class 教质经理KPI计划表(AccountBase):
    __tablename__ = "教质经理KPI计划表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    校区名称 = Column(String(50), nullable=False, comment="校区名称")
    年份 = Column(Integer, nullable=True, comment="年份")
    月份 = Column(Integer, nullable=True, comment="月份(1-12)")
    序号 = Column(Integer, nullable=False, comment="序号")
    姓名 = Column(String(50), nullable=True, comment="姓名")
    项目指标 = Column(String(50), nullable=True, comment="项目指标")
    KPI指标 = Column(String(50), nullable=True, comment="KPI指标")
    KPI名称 = Column(String(200), nullable=True, comment="KPI名称")
    计算细则 = Column(Text, nullable=True, comment="计算细则")
    数据来源 = Column(String(100), nullable=True, comment="数据来源/考核")
    权重 = Column(Float, nullable=True, comment="权重")
    项目描述 = Column(Text, nullable=True, comment="项目描述")
    自我打分 = Column(Float, nullable=True, comment="自我打分")
    上级领导打分 = Column(Float, nullable=True, comment="上级领导打分")
    KPI值 = Column(Float, nullable=True, comment="KPI值")
    备注 = Column(Text, nullable=True, comment="备注")
    行类型 = Column(String(20), nullable=True, comment="行类型 data/total")

    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    __table_args__ = (
        UniqueConstraint("校区名称", "年份", "月份", "姓名", "序号", name="uq_教质经理kpi_校区年月姓名序号"),
        # Index 移至 _migrate() 中手动创建，避免重复定义
        Index("idx_教质经理kpi_校区年月", "校区名称", "年份", "月份"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

    def __repr__(self):
        return f"<教质经理KPI计划表(校区={self.校区名称},{self.年份}-{self.月份}, 序号={self.序号}, KPI名称={self.KPI名称})>"

def _migrate() -> None:
    ensure_teaching_quality_schema()
    AccountBase.metadata.create_all(bind=engine, tables=[教质经理KPI计划表.__table__], checkfirst=True)
    with engine.begin() as conn:
        conn.execute(text('ALTER TABLE teaching_quality."教质经理KPI计划表" DROP CONSTRAINT IF EXISTS uq_教质经理kpi_校区年月序号'))
        conn.execute(
            text(
                'DO $$ BEGIN\n'
                "    IF NOT EXISTS (SELECT 1 FROM pg_constraint WHERE conname = 'uq_教质经理kpi_校区年月姓名序号') THEN\n"
                '        ALTER TABLE teaching_quality."教质经理KPI计划表" ADD CONSTRAINT uq_教质经理kpi_校区年月姓名序号 UNIQUE (校区名称, 年份, 月份, 姓名, 序号);\n'
                '    END IF;\n'
                'END $$;'
            )
        )

def init_manager_kpi_tables() -> None:
    _migrate()

def fetch_rows(db: Session, *, 校区名称: str, 年份: Optional[int] = None, 月份: Optional[int] = None) -> List[教质经理KPI计划表]:
    _migrate()
    query = db.query(教质经理KPI计划表).filter(教质经理KPI计划表.校区名称 == 校区名称)
    if 年份 is not None:
        query = query.filter(教质经理KPI计划表.年份 == 年份)
    if 月份 is not None:
        query = query.filter(教质经理KPI计划表.月份 == 月份)
    return query.order_by(教质经理KPI计划表.姓名, 教质经理KPI计划表.序号).all()

def replace_rows(
    db: Session,
    *,
    校区名称: str,
    行列表: List[Dict[str, Any]],
    年份: Optional[int] = None,
    月份: Optional[int] = None,
) -> None:
    _migrate()
    # 覆盖同一维度（如仅按校区；或按校区+年；或按校区+年+月）
    query = db.query(教质经理KPI计划表).filter(教质经理KPI计划表.校区名称 == 校区名称)
    if 年份 is not None:
        query = query.filter(教质经理KPI计划表.年份 == 年份)
    if 月份 is not None:
        query = query.filter(教质经理KPI计划表.月份 == 月份)
    query.delete()

    for row in sorted(行列表, key=lambda x: (x.get("姓名") or "", x.get("序号", 0))):
        db.add(
            教质经理KPI计划表(
                校区名称=校区名称,
                年份=年份,
                月份=月份,
                序号=row.get("序号"),
                姓名=row.get("姓名"),
                项目指标=row.get("项目指标"),
                KPI指标=row.get("KPI指标"),
                KPI名称=row.get("KPI名称"),
                计算细则=row.get("计算细则"),
                数据来源=row.get("数据来源"),
                权重=row.get("权重"),
                项目描述=row.get("项目描述"),
                自我打分=row.get("自我打分"),
                上级领导打分=row.get("上级领导打分"),
                KPI值=row.get("KPI值"),
                备注=row.get("备注"),
                行类型=row.get("行类型"),
            )
        )
