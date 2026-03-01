"""
企业文化宣讲计划表数据库模型
"""

from sqlalchemy import Column, Integer, String, Date, DateTime, Text, Index
from sqlalchemy.sql import func
from app.models.user import Base as AccountBase


class 企业文化宣讲计划表(AccountBase):
    """企业文化宣讲计划表 - 存储宣讲计划数据"""
    
    __tablename__ = "企业文化宣讲计划表"
    
    # 主键
    计划ID = Column(Integer, primary_key=True, autoincrement=True, comment="计划ID")
    
    # 基本信息
    校区名称 = Column(String(50), nullable=False, comment="校区名称")
    年份 = Column(Integer, nullable=False, comment="年份")
    月份 = Column(Integer, nullable=False, comment="月份")
    
    # 计划明细
    序号 = Column(Integer, nullable=False, comment="序号")
    宣讲时间 = Column(Date, nullable=True, comment="宣讲时间")
    宣讲地点 = Column(String(200), nullable=True, comment="宣讲地点")
    宣讲方式 = Column(String(100), nullable=True, comment="宣讲方式")
    宣讲主题 = Column(String(200), nullable=True, comment="宣讲主题")
    宣讲内容概述 = Column(Text, nullable=True, comment="宣讲内容概述")
    宣讲对象 = Column(String(200), nullable=True, comment="宣讲对象")
    主讲人 = Column(String(100), nullable=True, comment="主讲人")
    需准备资料 = Column(Text, nullable=True, comment="需准备资料")
    备注 = Column(Text, nullable=True, comment="备注")
    
    # 时间戳
    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")
    
    # 索引
    __table_args__ = (
        Index('idx_校区年份月份', '校区名称', '年份', '月份'),
        Index('idx_校区名称', '校区名称'),
        Index('idx_年份月份', '年份', '月份'),
        {'schema': 'academic'},
    )
    
    def __repr__(self):
        return f"<企业文化宣讲计划表(计划ID={self.计划ID}, 校区名称={self.校区名称}, {self.年份}年{self.月份}月, 序号={self.序号})>"
    
    def to_dict(self):
        """转换为字典格式"""
        return {
            "计划ID": self.计划ID,
            "校区名称": self.校区名称,
            "年份": self.年份,
            "月份": self.月份,
            "序号": self.序号,
            "宣讲时间": self.宣讲时间.isoformat() if self.宣讲时间 else None,
            "宣讲地点": self.宣讲地点,
            "宣讲方式": self.宣讲方式,
            "宣讲主题": self.宣讲主题,
            "宣讲内容概述": self.宣讲内容概述,
            "宣讲对象": self.宣讲对象,
            "主讲人": self.主讲人,
            "需准备资料": self.需准备资料,
            "备注": self.备注,
            "创建时间": self.创建时间.isoformat() if self.创建时间 else None,
            "更新时间": self.更新时间.isoformat() if self.更新时间 else None,
        }
