"""市场部各校新媒体账号舆情登记表 - SQLAlchemy Model

落表 schema: market
表名: 市场部各校新媒体账号舆情登记表
"""

from sqlalchemy import Column, DateTime, Integer, String, Text, Index
from sqlalchemy.sql import func

from app.models.market.base import MarketBase


class MarketAccountSentimentRegister(MarketBase):
    __tablename__ = '市场部各校新媒体账号舆情登记表'
    __table_args__ = (
        Index('idx_市场部新媒体账号舆情_校区', 'campus_name'),
        {'schema': 'market'},
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    campus_name = Column(String(100), nullable=False)

    inchargeInside = Column(String(100), nullable=False, default='')
    inchargeOutside = Column(String(100), nullable=False, default='')
    platform = Column(String(100), nullable=False, default='')
    accountId = Column(String(100), nullable=False, default='')
    nickname = Column(String(200), nullable=False, default='')
    avatar = Column(Text, nullable=False, default='')
    remark = Column(Text, nullable=False, default='')

    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())

