"""市场部月度市场口碑表 - SQLAlchemy Model

市场部月度数据表的第五个TAB：市场口碑表
记录每月各校区的口碑来源咨询量数据

落表 schema: market
"""

from sqlalchemy import Column, DateTime, Integer, String, Index
from sqlalchemy.sql import func

from app.models.market.base import MarketBase


class 市场部月度市场口碑表(MarketBase):
    """市场部月度市场口碑表"""
    __tablename__ = '市场部月度市场口碑表'
    __table_args__ = (
        Index('idx_月度市场口碑_年月校区', 'year', 'month', 'campus'),
        {'schema': 'market'},
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    year = Column(Integer, nullable=False, comment='年份')
    month = Column(Integer, nullable=False, comment='月份')
    campus = Column(String(50), nullable=False, comment='校区名称')

    # 口碑来源
    student_parent = Column(Integer, nullable=True, default=0, comment='生源地学员家长')
    student_friends = Column(Integer, nullable=True, default=0, comment='学员朋友介绍')
    online_reputation = Column(Integer, nullable=True, default=0, comment='线上口碑')
    campus_activity = Column(Integer, nullable=True, default=0, comment='校区活动')
    community_wechat = Column(Integer, nullable=True, default=0, comment='社区微信群')
    cross_enrollment = Column(Integer, nullable=True, default=0, comment='跨专业报名')
    other_channels = Column(Integer, nullable=True, default=0, comment='其他渠道')

    # 合计
    total_consult = Column(Integer, nullable=True, default=0, comment='合计咨询量')

    created_at = Column(DateTime, server_default=func.now(), comment='创建时间')
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), comment='更新时间')
