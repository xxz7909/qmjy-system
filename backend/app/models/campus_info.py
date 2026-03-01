"""
校区信息模型 (public schema)
存储各校区的基本信息、网站地址等
"""

from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, Index
from sqlalchemy.sql import func
from app.models.user import Base  # 使用与users相同的Base（public schema）


class CampusInfo(Base):
    """校区信息表 - 存储各校区的基本信息"""

    __tablename__ = "campus_info"

    id = Column(Integer, primary_key=True, autoincrement=True, comment="校区ID")
    
    # 基本信息
    name = Column(String(50), nullable=False, unique=True, comment="校区名称")
    code = Column(String(20), nullable=True, comment="校区代码")
    
    # 网站信息
    website = Column(String(200), nullable=True, default='#', comment="PC端网站地址")
    mobile_website = Column(String(200), nullable=True, default='#', comment="移动端网站地址")
    
    # 状态
    status = Column(String(20), default='active', comment="状态：active/inactive/maintenance")
    color = Column(String(20), default='#1890ff', comment="校区主题色")
    
    # 扩展信息
    description = Column(Text, nullable=True, comment="校区描述")
    address = Column(String(200), nullable=True, comment="校区地址")
    phone = Column(String(50), nullable=True, comment="联系电话")
    email = Column(String(100), nullable=True, comment="联系邮箱")
    
    # 排序
    sort_order = Column(Integer, default=0, comment="排序序号")
    
    # 时间戳
    created_at = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    updated_at = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    __table_args__ = (
        Index('idx_campus_info_name', 'name'),
        Index('idx_campus_info_status', 'status'),
        Index('idx_campus_info_sort_order', 'sort_order'),
        {'schema': 'public'},
    )

    def __repr__(self):
        return f"<CampusInfo(id={self.id}, name={self.name})>"

    def to_dict(self):
        return {
            "id": str(self.id),
            "name": self.name,
            "code": self.code,
            "website": self.website or '#',
            "mobileWebsite": self.mobile_website or '#',
            "status": self.status,
            "color": self.color,
            "description": self.description,
            "address": self.address,
            "phone": self.phone,
            "email": self.email,
            "sortOrder": self.sort_order,
            "createdAt": self.created_at.isoformat() if self.created_at else None,
            "updatedAt": self.updated_at.isoformat() if self.updated_at else None,
        }
