"""
咨询部培训周度统计表
"""

from sqlalchemy import Column, Integer, String, Date, Numeric, DateTime, Index
from sqlalchemy.sql import func
from app.models.user import Base as AccountBase


class 咨询部培训周度表(AccountBase):
    """咨询部培训计划与成绩本月/周度统计表"""
    __tablename__ = "咨询部培训周度表"

    # 主键
    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")

    # 年份
    年份 = Column(Integer, nullable=False, comment="年份", index=True)

    # 培训基本信息
    岗位 = Column(String(50), nullable=True, comment="岗位名称")
    培训时间 = Column(Date, nullable=True, comment="培训时间（年-月-日）")
    培训项目 = Column(String(200), nullable=True, comment="培训项目（价值观、校区专业知识培训、岗位知识培训、职业素养等）")
    主要内容 = Column(String(500), nullable=True, comment="主要内容（培训的标题/主题）")
    培训方式 = Column(String(50), nullable=True, comment="培训方式（演讲、互动、授课）")
    组织负责人 = Column(String(50), nullable=True, comment="组织负责人")

    # 培训统计数据
    培训人次 = Column(Integer, nullable=True, default=0, comment="培训人次")
    合格人数 = Column(Integer, nullable=True, default=0, comment="合格人数")
    考试合格率 = Column(Numeric(5, 2), nullable=True, comment="考试合格率（百分比）")
    平均成绩 = Column(Numeric(5, 2), nullable=True, comment="平均成绩")

    # 关联信息
    校区 = Column(String(50), nullable=True, comment="校区")
    创建人ID = Column(Integer, nullable=True, comment="创建人ID")
    创建人姓名 = Column(String(50), nullable=True, comment="创建人姓名")

    # 时间戳
    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    __table_args__ = (
        Index("idx_培训周度_年份", "年份"),
        Index("idx_培训周度_岗位", "岗位"),
        Index("idx_培训周度_培训时间", "培训时间"),
        {"schema": "consult", "comment": "咨询部培训计划与成绩周度统计表"},
    )
