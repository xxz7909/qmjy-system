from sqlalchemy import Column, Integer, String, Date, DECIMAL, UniqueConstraint, Index
from sqlalchemy.sql import func
from sqlalchemy import DateTime

from .base import MarketBase


class 新媒体平台计划表(MarketBase):
    """新媒体平台计划表 - 存储各平台的计划消费和计划收入"""
    __tablename__ = '新媒体平台计划表'

    id = Column(Integer, primary_key=True, autoincrement=True, comment='主键ID')

    # 基本信息
    校区 = Column(String(50), nullable=False, comment='校区名称')
    平台类型 = Column(String(20), nullable=False, comment='平台类型：抖音、快手、小红书、视频号、B站')
    年份 = Column(Integer, nullable=False, comment='年份')
    月份 = Column(Integer, nullable=False, comment='月份（1-12）')

    # 计划数据
    计划消费 = Column(DECIMAL(12, 2), nullable=False, default=0.00, comment='计划消费金额（元）')
    计划收入 = Column(DECIMAL(12, 2), nullable=False, default=0.00, comment='计划收入金额（元）')

    # 审计字段
    创建时间 = Column(DateTime, server_default=func.current_timestamp(), comment='创建时间')
    更新时间 = Column(DateTime, server_default=func.current_timestamp(), onupdate=func.current_timestamp(), comment='更新时间')
    创建人 = Column(String(50), nullable=True, comment='创建人')
    更新人 = Column(String(50), nullable=True, comment='更新人')

    __table_args__ = (
        # 唯一约束：同一校区、同一平台、同一年月只能有一条记录
        UniqueConstraint('校区', '平台类型', '年份', '月份', name='uq_新媒体平台计划_校区_平台_年月'),
        # 索引
        Index('idx_新媒体平台计划_校区', '校区'),
        Index('idx_新媒体平台计划_平台类型', '平台类型'),
        Index('idx_新媒体平台计划_年份月份', '年份', '月份'),
        Index('idx_新媒体平台计划_校区_平台_年月', '校区', '平台类型', '年份', '月份'),
    )

    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'campus': self.校区,
            'platform_type': self.平台类型,
            'year': self.年份,
            'month': self.月份,
            'planned_consumption': float(self.计划消费) if self.计划消费 else 0.0,
            'planned_income': float(self.计划收入) if self.计划收入 else 0.0,
            'created_at': self.创建时间.isoformat() if self.创建时间 else None,
            'updated_at': self.更新时间.isoformat() if self.更新时间 else None,
            'created_by': self.创建人,
            'updated_by': self.更新人,
        }

    def __repr__(self):
        return f"<新媒体平台计划表(id={self.id}, 校区={self.校区}, 平台={self.平台类型}, {self.年份}年{self.月份}月)>"

