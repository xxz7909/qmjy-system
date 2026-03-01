"""
咨询部职数明细表数据模型 (consult schema)
记录各校区咨询和渠道人员职数信息
"""

from sqlalchemy import Column, Integer, String, Text, Index, UniqueConstraint
from datetime import datetime
from app.models.consult import ConsultBase


class 咨询部职数汇总表(ConsultBase):
    """咨询部职数汇总表 - 各校区人员职数汇总"""

    __tablename__ = "咨询部职数汇总表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    年份 = Column(Integer, nullable=False, comment="年份")
    校区 = Column(String(50), nullable=False, comment="校区名称")
    
    # 咨询师职数
    咨询总职数 = Column(Integer, default=0, comment="咨询总职数")
    咨询干部职数 = Column(Integer, default=0, comment="咨询干部职数")
    咨询员工职数 = Column(Integer, default=0, comment="咨询员工职数")
    
    # 渠道职数
    渠道总职数 = Column(Integer, default=0, comment="渠道总职数")
    县办 = Column(Integer, default=0, comment="县办职数")
    乡办 = Column(Integer, default=0, comment="乡办职数")
    信息员 = Column(Integer, default=0, comment="信息员职数")

    创建时间 = Column(
        String(50),
        default=lambda: datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        comment="创建时间"
    )
    更新时间 = Column(
        String(50),
        default=lambda: datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        onupdate=lambda: datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        comment="更新时间"
    )

    __table_args__ = (
        UniqueConstraint('年份', '校区', name='uq_staffing_summary_year_campus'),
        Index('idx_staffing_summary_年份', '年份'),
        Index('idx_staffing_summary_校区', '校区'),
        {"schema": "consult", "comment": "咨询部职数汇总表"}
    )

    def __repr__(self):
        return f"<咨询部职数汇总表(记录ID={self.记录ID}, 年份={self.年份}, 校区={self.校区})>"


class 咨询师人员明细表(ConsultBase):
    """咨询师人员明细表 - 各校区咨询师详细信息"""

    __tablename__ = "咨询师人员明细表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    年份 = Column(Integer, nullable=False, comment="年份")
    校区 = Column(String(50), nullable=False, comment="校区名称")
    序号 = Column(Integer, nullable=False, comment="序号")
    
    姓名 = Column(String(50), nullable=True, comment="姓名")
    岗位 = Column(String(100), nullable=True, comment="岗位")
    思想 = Column(Text, nullable=True, comment="思想")
    管理 = Column(Text, nullable=True, comment="管理")
    业务 = Column(Text, nullable=True, comment="业务")

    创建时间 = Column(
        String(50),
        default=lambda: datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        comment="创建时间"
    )
    更新时间 = Column(
        String(50),
        default=lambda: datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        onupdate=lambda: datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        comment="更新时间"
    )

    __table_args__ = (
        UniqueConstraint('年份', '校区', '序号', name='uq_consultant_detail_year_campus_seq'),
        Index('idx_consultant_detail_年份', '年份'),
        Index('idx_consultant_detail_校区', '校区'),
        {"schema": "consult", "comment": "咨询师人员明细表"}
    )

    def __repr__(self):
        return f"<咨询师人员明细表(记录ID={self.记录ID}, 年份={self.年份}, 校区={self.校区}, 姓名={self.姓名})>"


class 渠道人员明细表(ConsultBase):
    """渠道人员明细表 - 各校区渠道人员详细信息"""

    __tablename__ = "渠道人员明细表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    年份 = Column(Integer, nullable=False, comment="年份")
    校区 = Column(String(50), nullable=False, comment="校区名称")
    序号 = Column(Integer, nullable=False, comment="序号")
    
    姓名 = Column(String(50), nullable=True, comment="姓名")
    岗位 = Column(String(100), nullable=True, comment="岗位")
    思想 = Column(Text, nullable=True, comment="思想")
    管理 = Column(Text, nullable=True, comment="管理")
    业务 = Column(Text, nullable=True, comment="业务")

    创建时间 = Column(
        String(50),
        default=lambda: datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        comment="创建时间"
    )
    更新时间 = Column(
        String(50),
        default=lambda: datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        onupdate=lambda: datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        comment="更新时间"
    )

    __table_args__ = (
        UniqueConstraint('年份', '校区', '序号', name='uq_channel_detail_year_campus_seq'),
        Index('idx_channel_detail_年份', '年份'),
        Index('idx_channel_detail_校区', '校区'),
        {"schema": "consult", "comment": "渠道人员明细表"}
    )

    def __repr__(self):
        return f"<渠道人员明细表(记录ID={self.记录ID}, 年份={self.年份}, 校区={self.校区}, 姓名={self.姓名})>"
