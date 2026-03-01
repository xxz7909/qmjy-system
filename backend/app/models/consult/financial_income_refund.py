"""
财务收入和退费数据模型 (consult schema)
007财务收入和退费 - 管理中心核心数据
"""

from sqlalchemy import Column, Integer, String, Float, DateTime, Index, Numeric
from sqlalchemy.sql import func
from .face_to_face_check import ConsultBase


class 校区月度财务数据(ConsultBase):
    """校区月度财务数据表 - 按校区、月份、数据类型存储财务和招生数据"""

    __tablename__ = "校区月度财务数据"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")

    # 基本信息
    年份 = Column(Integer, nullable=False, comment="统计年份")
    月份 = Column(Integer, nullable=False, comment="月份（1-12）")
    校区 = Column(String(50), nullable=False, comment="校区名称")
    数据类型 = Column(String(50), nullable=False, comment="数据类型（SEM/新媒体/市场口碑/合作伙伴/口碑/渠道/校区新媒体/汇总）")

    # 收入数据
    计划收入 = Column(Numeric(15, 2), default=0, comment="计划收入（元）")
    实际收入 = Column(Numeric(15, 2), default=0, comment="实际收入（元）")

    # 招生数据
    计划招生 = Column(Integer, default=0, comment="计划招生人数")
    实际招生 = Column(Integer, default=0, comment="实际招生人数")
    退费人数 = Column(Integer, default=0, comment="退费人数")

    # 操作信息
    创建人ID = Column(Integer, comment="创建人ID")
    创建人姓名 = Column(String(50), comment="创建人姓名")
    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    # 索引
    __table_args__ = (
        Index('idx_financial_年份_校区_月份_类型', '年份', '校区', '月份', '数据类型'),
        Index('idx_financial_年份_数据类型', '年份', '数据类型'),
        {'schema': 'consult'},
    )

    def __repr__(self):
        return f"<校区月度财务数据(记录ID={self.记录ID}, 年份={self.年份}, 月份={self.月份}, 校区={self.校区}, 数据类型={self.数据类型})>"


class 管理中心核心数据汇总(ConsultBase):
    """管理中心核心数据汇总表 - 按校区存储年度汇总数据（从校区月度数据汇总）"""

    __tablename__ = "管理中心核心数据汇总"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")

    # 基本信息
    年份 = Column(Integer, nullable=False, comment="统计年份")
    校区 = Column(String(50), nullable=False, comment="校区名称")
    数据类型 = Column(String(50), nullable=False, comment="数据类型（SEM/新媒体/市场口碑/合作伙伴/口碑/渠道/校区新媒体/汇总）")

    # 收入数据
    计划收入 = Column(Numeric(15, 2), default=0, comment="计划收入（元）")
    实际收入 = Column(Numeric(15, 2), default=0, comment="实际收入（元）")

    # 招生数据
    计划招生 = Column(Integer, default=0, comment="计划招生人数")
    实际招生 = Column(Integer, default=0, comment="实际招生人数")
    退费人数 = Column(Integer, default=0, comment="退费人数")

    # 操作信息
    创建人ID = Column(Integer, comment="创建人ID")
    创建人姓名 = Column(String(50), comment="创建人姓名")
    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    # 索引
    __table_args__ = (
        Index('idx_mgnt_core_年份_校区_类型', '年份', '校区', '数据类型'),
        Index('idx_mgnt_core_年份_数据类型', '年份', '数据类型'),
        {'schema': 'consult'},
    )

    def __repr__(self):
        return f"<管理中心核心数据汇总(记录ID={self.记录ID}, 年份={self.年份}, 校区={self.校区}, 数据类型={self.数据类型})>"
