"""市场部会议记录表 - SQLAlchemy Model

落表 schema: market
表名: 市场部会议记录表
"""

from sqlalchemy import Column, DateTime, Integer, String, Text, Index
from sqlalchemy.sql import func

from app.models.market.base import MarketBase


class MarketMeetingRecord(MarketBase):
    __tablename__ = '市场部会议记录表'
    __table_args__ = (
        Index('idx_市场部会议记录_时间', 'meeting_time'),
        {'schema': 'market'},
    )

    id = Column(Integer, primary_key=True, autoincrement=True)

    meeting_time = Column(String(100), nullable=False, default='', comment='时间')
    location = Column(String(200), nullable=False, default='', comment='地点')
    host = Column(String(100), nullable=False, default='', comment='主持人')
    important_leader = Column(String(200), nullable=False, default='', comment='重要领导')
    participants = Column(Text, nullable=False, default='', comment='参与人')
    agenda = Column(Text, nullable=False, default='', comment='议题')
    issues_resolved = Column(Text, nullable=False, default='', comment='会议记录人')
    issues_pending = Column(Text, nullable=False, default='', comment='备注')
    file_path = Column(String(500), nullable=False, default='', comment='会议纪要文件路径')
    file_name = Column(String(200), nullable=False, default='', comment='会议纪要文件名')

    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())

