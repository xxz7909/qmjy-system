"""
渠道代理数据模型
"""
from sqlalchemy import Column, Integer, String, BigInteger, DateTime, Index, UniqueConstraint
from sqlalchemy.sql import func
from ..user import Base


class ChannelAgentData(Base):
    """渠道代理数据表"""
    
    __tablename__ = "渠道代理数据"
    __table_args__ = (
        UniqueConstraint("年度", "校区", "月份", "渠道代理", name="uk_channel_agent_data"),
        Index("idx_channel_agent_year_campus", "年度", "校区"),
        {"schema": "consult"},
    )
    
    id = Column(BigInteger, primary_key=True, autoincrement=True, comment="主键ID")
    年度 = Column(Integer, nullable=False, comment="年度")
    校区 = Column(String(50), nullable=False, comment="校区名称")
    月份 = Column(Integer, nullable=False, comment="月份")
    渠道代理 = Column(String(50), nullable=False, comment="渠道代理姓名")
    区域数 = Column(String(50), comment="区域数")
    
    # 渠道招生数据
    咨询量 = Column(Integer, comment="咨询量")
    上门量 = Column(Integer, comment="上门量")
    订座 = Column(Integer, comment="订座")
    实际招生 = Column(Integer, comment="实际招生")
    退费人数 = Column(Integer, comment="退费人数")
    
    # 渠道职数
    渠道总职数 = Column(Integer, comment="渠道总职数")
    县办 = Column(Integer, comment="县办")
    乡办 = Column(Integer, comment="乡办")
    信息员 = Column(Integer, comment="信息员")

    created_at = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    updated_at = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")
