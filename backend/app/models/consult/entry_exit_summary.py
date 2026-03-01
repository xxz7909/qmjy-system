"""
咨询部入职离职汇总表数据模型 (consult schema)
"""

from sqlalchemy import Column, Integer, String, DateTime, Index
from sqlalchemy.sql import func
from .face_to_face_check import ConsultBase


class 咨询部入职离职汇总表(ConsultBase):
    """咨询部入职离职汇总表 - 按岗位统计每月招聘和离职人数"""

    __tablename__ = "咨询部入职离职汇总表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")

    # 基本信息
    年份 = Column(Integer, nullable=False, comment="统计年份")
    岗位 = Column(String(50), nullable=False, comment="岗位名称（咨询干部/咨询/咨询助理/渠道）")
    指标类型 = Column(String(20), nullable=False, comment="指标类型（实际招聘人数/离职人数）")

    # 各月数据
    一月 = Column(Integer, default=0, comment="1月数据")
    二月 = Column(Integer, default=0, comment="2月数据")
    三月 = Column(Integer, default=0, comment="3月数据")
    四月 = Column(Integer, default=0, comment="4月数据")
    五月 = Column(Integer, default=0, comment="5月数据")
    六月 = Column(Integer, default=0, comment="6月数据")
    七月 = Column(Integer, default=0, comment="7月数据")
    八月 = Column(Integer, default=0, comment="8月数据")
    九月 = Column(Integer, default=0, comment="9月数据")
    十月 = Column(Integer, default=0, comment="10月数据")
    十一月 = Column(Integer, default=0, comment="11月数据")
    十二月 = Column(Integer, default=0, comment="12月数据")

    # 合计
    合计 = Column(Integer, default=0, comment="全年合计")

    # 操作信息
    校区 = Column(String(50), comment="校区")
    创建人ID = Column(Integer, comment="创建人ID")
    创建人姓名 = Column(String(50), comment="创建人姓名")
    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    # 索引
    __table_args__ = (
        Index('idx_entry_exit_年份_岗位_指标', '年份', '岗位', '指标类型'),
        Index('idx_entry_exit_校区', '校区'),
        {'schema': 'consult'},
    )

    def __repr__(self):
        return f"<咨询部入职离职汇总表(记录ID={self.记录ID}, 年份={self.年份}, 岗位={self.岗位}, 指标类型={self.指标类型})>"