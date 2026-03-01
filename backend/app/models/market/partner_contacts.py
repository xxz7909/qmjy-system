from sqlalchemy import Column, DateTime, Integer, String, Text, Index
from sqlalchemy.sql import func

from .base import MarketBase


class MarketPartnerContact(MarketBase):
    __tablename__ = '市场部合作方联系信息'

    id = Column(Integer, primary_key=True, autoincrement=True)

    campus = Column(String(100), nullable=False, index=True)

    partner_name = Column(String(200), nullable=False, default='')
    official_website = Column(String(300), nullable=False, default='')
    partner_address = Column(String(500), nullable=False, default='')
    landline = Column(String(50), nullable=False, default='')
    contact_person = Column(String(100), nullable=False, default='')
    phone = Column(String(50), nullable=False, default='')
    wechat = Column(String(100), nullable=False, default='')
    contract_signer = Column(String(100), nullable=False, default='')
    contract_sign_date = Column(String(10), nullable=False, default='')
    contract_expire_date = Column(String(10), nullable=False, default='')
    negotiation_key_points = Column(Text, nullable=False, default='')
    notes = Column(Text, nullable=False, default='')

    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    __table_args__ = (
        Index('idx_市场部合作方联系信息_campus', 'campus'),
    )

