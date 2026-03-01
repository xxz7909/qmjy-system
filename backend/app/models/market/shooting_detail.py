"""
市场部月拍摄明细表模型
"""
from sqlalchemy import Column, Integer, String, Date, Text
from sqlalchemy.sql import func

from .base import MarketBase


class 市场部月拍摄明细表(MarketBase):
    """市场部月拍摄明细表"""
    
    __tablename__ = "市场部月拍摄明细表"
    
    # 主键
    id = Column(Integer, primary_key=True, autoincrement=True, comment="主键ID")
    
    # 时间维度
    year = Column(Integer, nullable=False, comment="年份")
    month = Column(Integer, nullable=False, comment="月份")
    
    # 基本信息
    sequence = Column(Integer, nullable=False, comment="序号")
    shooting_date = Column(String(50), comment="拍摄日期")
    shooting_campus = Column(String(100), comment="拍摄校区")
    
    # 出镜老师信息
    appearing_teacher = Column(String(100), comment="出镜老师")
    appearing_reward_standard = Column(String(50), comment="出镜奖励标准")
    appearing_reward_amount = Column(Integer, default=0, comment="出镜奖励金额")
    
    # 配合拍摄老师信息
    assisting_teacher = Column(String(100), comment="配合拍摄老师")
    responsible_campus = Column(String(100), comment="承担校区")
    assisting_reward_standard = Column(String(50), comment="陪同奖励标准")
    assisting_reward_amount = Column(Integer, default=0, comment="陪同奖励金额")
    
    # 总计
    total_reward_amount = Column(Integer, default=0, comment="出镜+陪同总金额")
    
    # 备注
    remark = Column(Text, comment="备注")
    
    # 时间戳
    created_at = Column(
        "created_at",
        Date,
        nullable=False,
        server_default=func.current_date(),
        comment="创建时间"
    )
    updated_at = Column(
        "updated_at",
        Date,
        nullable=False,
        server_default=func.current_date(),
        onupdate=func.current_date(),
        comment="更新时间"
    )
