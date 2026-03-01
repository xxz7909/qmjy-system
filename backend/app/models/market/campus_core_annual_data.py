"""校区核心年度数据表 - SQLAlchemy Model

01核心数据看板 - 2026年度河北盛邦校区市场网络中心数据表
记录每月各校区的核心运营数据，包括收入、运营、报名、上门、网推等数据
数据来源：汇总自新媒体、SEM、网络合作伙伴、口碑、免费推广5个表

落表 schema: market
"""

from sqlalchemy import Column, DateTime, Integer, String, Numeric, Index
from sqlalchemy.sql import func

from app.models.market.base import MarketBase


class 校区核心年度数据表(MarketBase):
    """校区核心年度数据表 - 01核心数据看板"""
    __tablename__ = '校区核心年度数据表'
    __table_args__ = (
        Index('idx_核心年度_年月校区', 'year', 'month', 'campus'),
        {'schema': 'market'},
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    year = Column(Integer, nullable=False, comment='年份')
    month = Column(Integer, nullable=False, comment='月份(1-12)')
    campus = Column(String(50), nullable=False, comment='校区名称')

    # 网络中心收入
    plan_income = Column(Numeric(12, 2), nullable=True, comment='网络中心计划收入')
    actual_income = Column(Numeric(12, 2), nullable=True, comment='网络中心实际收入')
    investment_ratio = Column(String(20), nullable=True, comment='投产比')

    # 校区运营
    enrollment_conversion_rate = Column(String(20), nullable=True, comment='报名转化率')
    refund_count = Column(Integer, nullable=True, default=0, comment='退费数')
    refund_rate = Column(String(20), nullable=True, comment='退费率')

    # 网络中心计划报名
    plan_enrollment = Column(Integer, nullable=True, default=0, comment='网络中心计划报名')

    # 校区报名
    gross_enrollment = Column(Integer, nullable=True, default=0, comment='毛报总数')
    net_enrollment = Column(Integer, nullable=True, default=0, comment='净报名')
    order_count = Column(Integer, nullable=True, default=0, comment='订座数')
    enrollment_progress = Column(String(20), nullable=True, comment='报名进度')
    net_cost = Column(Numeric(12, 2), nullable=True, comment='净成本')

    # 校区上门
    visit_count = Column(Integer, nullable=True, default=0, comment='上门人数')
    visit_rate = Column(String(20), nullable=True, comment='上门率')

    # 网络中心计划咨询量
    plan_consult_volume = Column(Integer, nullable=True, default=0, comment='网络中心计划咨询量')

    # 网络中心数据
    actual_consult_volume = Column(Integer, nullable=True, default=0, comment='实际总量')
    consult_completion_progress = Column(String(20), nullable=True, comment='咨询量完成进度')
    consult_cost = Column(Numeric(12, 2), nullable=True, comment='咨询量成本')

    # 网络中心计划消费
    plan_cost = Column(Numeric(12, 2), nullable=True, comment='网络中心计划消费')
    
    # 实际消费
    actual_cost = Column(Numeric(12, 2), nullable=True, comment='实际消费')

    created_at = Column(DateTime, server_default=func.now(), comment='创建时间')
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), comment='更新时间')

    def __repr__(self):
        return f"<校区核心年度数据表(id={self.id}, year={self.year}, month={self.month}, campus={self.campus})>"

