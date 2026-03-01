"""
合作方联系方式模块数据库模型
"""

from sqlalchemy import Column, Integer, String, DateTime, Index
from sqlalchemy.sql import func
from .market import Base as MarketBase


class 合作方联系方式表(MarketBase):
    """合作方联系方式表"""
    
    __tablename__ = "合作方联系方式表"
    
    # 主键
    合作方ID = Column(Integer, primary_key=True, autoincrement=True, comment="合作方ID")
    
    # 基本信息
    公司名称 = Column(String(100), nullable=False, comment="公司名称")
    合作方类型 = Column(String(30), nullable=False, comment="合作方类型")
    电话 = Column(String(20), nullable=True, comment="电话")
    网站 = Column(String(200), nullable=True, comment="网站")
    地址 = Column(String(200), nullable=True, comment="地址")
    
    # 联系人信息
    联系人 = Column(String(50), nullable=False, comment="联系人")
    联系人手机 = Column(String(20), nullable=True, comment="联系人手机")
    QQ = Column(String(20), nullable=True, comment="QQ")
    微信 = Column(String(50), nullable=True, comment="微信")
    
    # 时间戳
    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")
    
    # 索引
    __table_args__ = (
        Index('idx_公司名称', '公司名称'),
        Index('idx_合作方类型', '合作方类型'),
    )
    
    def __repr__(self):
        return f"<合作方联系方式表(合作方ID={self.合作方ID}, 公司名称={self.公司名称})>"
    
    def to_dict(self):
        """转换为字典格式"""
        return {
            "合作方ID": self.合作方ID,
            "公司名称": self.公司名称,
            "合作方类型": self.合作方类型,
            "电话": self.电话,
            "网站": self.网站,
            "地址": self.地址,
            "联系人": self.联系人,
            "联系人手机": self.联系人手机,
            "QQ": self.QQ,
            "微信": self.微信,
            "创建时间": self.创建时间.isoformat() if self.创建时间 else None,
            "更新时间": self.更新时间.isoformat() if self.更新时间 else None,
        }
