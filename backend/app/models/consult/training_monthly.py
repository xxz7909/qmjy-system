"""
咨询部培训月度表
"""

from sqlalchemy import Column, Integer, String, DateTime, JSON, Index
from sqlalchemy.sql import func
from app.models.user import Base as AccountBase


class 咨询部培训月度表(AccountBase):
    """咨询部培训月度表（按岗位和月份存储培训数据）
    
    用于存储4个培训月度汇总表的数据：
    - 01管理中心-咨询部 校长培训计划与成绩月度汇总表 - 岗位：校长
    - 02管理中心-咨询部 咨询经理培训计划与成绩月度汇总表 - 岗位：咨询经理
    - 03管理中心-咨询部咨询师培训计划与成绩月度汇总表 - 岗位：咨询师
    - 04管理中心-咨询部 运营管理培训计划与成绩月度汇总表 - 岗位：运营
    """
    __tablename__ = "咨询部培训月度表"

    # 主键
    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")

    # 年份和岗位
    年份 = Column(Integer, nullable=False, comment="年份", index=True)
    岗位 = Column(String(50), nullable=False, comment="岗位名称（校长、咨询经理、咨询师、运营）", index=True)

    # 月度数据（JSON格式存储12个月的培训数据）
    # 每个月包含：valueTraining(价值观), campusKnowledge(校区专业知识培训), positionTraining(岗位知识培训), careerDevelopment(职业素养), remarks(备注)
    月度数据 = Column(JSON, nullable=False, comment="12个月的培训数据JSON", default=dict)

    # 关联信息
    校区 = Column(String(50), nullable=True, comment="校区")
    创建人ID = Column(Integer, nullable=True, comment="创建人ID")
    创建人姓名 = Column(String(50), nullable=True, comment="创建人姓名")

    # 时间戳
    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    __table_args__ = (
        Index("idx_培训月度_年份岗位", "年份", "岗位", unique=True),
        {"schema": "consult", "comment": "咨询部培训月度表"},
    )
