from sqlalchemy import Column, Date, DateTime, Integer, String, UniqueConstraint, Index
from sqlalchemy.sql import func

from .base import MarketBase


class 市场部口碑日度数据表(MarketBase):
    __tablename__ = '市场部口碑日度数据表'

    id = Column(Integer, primary_key=True, autoincrement=True)

    校区 = Column(String(50), nullable=False, comment='校区名称')
    日期 = Column(Date, nullable=False, comment='日期（年月日）')

    合作伙伴实际收入 = Column(Integer, nullable=False, default=0)
    退费数 = Column(Integer, nullable=False, default=0)
    净报名 = Column(Integer, nullable=False, default=0)
    毛报总数 = Column(Integer, nullable=False, default=0)
    订单数 = Column(Integer, nullable=False, default=0)
    上门人数 = Column(Integer, nullable=False, default=0)
    实际口碑咨询量 = Column(Integer, nullable=False, default=0)

    创建时间 = Column(DateTime, server_default=func.current_timestamp())
    更新时间 = Column(DateTime, server_default=func.current_timestamp(), onupdate=func.current_timestamp())

    __table_args__ = (
        UniqueConstraint('校区', '日期', name='uq_市场部口碑日度数据表_校区_日期'),
        Index('idx_市场部口碑日度数据表_校区', '校区'),
        Index('idx_市场部口碑日度数据表_日期', '日期'),
        Index('idx_市场部口碑日度数据表_校区_日期', '校区', '日期'),
    )

    def to_dict(self):
        return {
            'id': self.id,
            'campus': self.校区,
            'date': self.日期.isoformat() if self.日期 else None,
            'partner_income': self.合作伙伴实际收入,
            'refund_count': self.退费数,
            'net_signup': self.净报名,
            'gross_count': self.毛报总数,
            'order_count': self.订单数,
            'visit_count': self.上门人数,
            'actual_consult_count': self.实际口碑咨询量,
            'created_at': self.创建时间.isoformat() if self.创建时间 else None,
            'updated_at': self.更新时间.isoformat() if self.更新时间 else None,
        }

