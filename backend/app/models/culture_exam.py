"""
企业文化考试计划表数据库模型
"""

from sqlalchemy import Column, Integer, String, Date, DateTime, Text, Index
from sqlalchemy.sql import func
from app.models.user import Base as AccountBase


class 企业文化考试计划表(AccountBase):
    """企业文化考试计划表 - 存储考试计划数据"""
    
    __tablename__ = "企业文化考试计划表"
    
    # 主键
    计划ID = Column(Integer, primary_key=True, autoincrement=True, comment="计划ID")
    
    # 基本信息
    校区名称 = Column(String(50), nullable=False, comment="校区名称")
    年份 = Column(Integer, nullable=False, comment="年份")
    月份 = Column(Integer, nullable=False, comment="月份")
    
    # 计划明细
    序号 = Column(Integer, nullable=False, comment="序号")
    考试时间 = Column(Date, nullable=True, comment="考试时间")
    考试地点 = Column(String(200), nullable=True, comment="考试地点")
    考试方式 = Column(String(100), nullable=True, comment="考试方式")
    考试主题 = Column(String(200), nullable=True, comment="考试主题")
    考试内容概述 = Column(Text, nullable=True, comment="考试内容概述")
    考试对象 = Column(String(200), nullable=True, comment="考试对象")
    监考人 = Column(String(100), nullable=True, comment="监考人")
    考场布置 = Column(String(200), nullable=True, comment="考场布置")
    需准备资料 = Column(Text, nullable=True, comment="需准备资料")
    备注 = Column(Text, nullable=True, comment="备注")
    
    # 时间戳
    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")
    
    # 索引
    __table_args__ = (
        Index('idx_考试计划_校区年份月份', '校区名称', '年份', '月份'),
        Index('idx_考试计划_校区名称', '校区名称'),
        Index('idx_考试计划_年份月份', '年份', '月份'),
        {'schema': 'academic'},
    )
    
    def __repr__(self):
        return f"<企业文化考试计划表(计划ID={self.计划ID}, 校区名称={self.校区名称}, {self.年份}年{self.月份}月, 序号={self.序号})>"
    
    def to_dict(self):
        """转换为字典格式"""
        return {
            "计划ID": self.计划ID,
            "校区名称": self.校区名称,
            "年份": self.年份,
            "月份": self.月份,
            "序号": self.序号,
            "考试时间": self.考试时间.isoformat() if self.考试时间 else None,
            "考试地点": self.考试地点,
            "考试方式": self.考试方式,
            "考试主题": self.考试主题,
            "考试内容概述": self.考试内容概述,
            "考试对象": self.考试对象,
            "监考人": self.监考人,
            "考场布置": self.考场布置,
            "需准备资料": self.需准备资料,
            "备注": self.备注,
            "创建时间": self.创建时间.isoformat() if self.创建时间 else None,
            "更新时间": self.更新时间.isoformat() if self.更新时间 else None,
        }
