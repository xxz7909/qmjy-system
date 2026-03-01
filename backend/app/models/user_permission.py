"""
用户-权限直接关联模型
允许管理员直接给用户分配/取消功能权限，无需经过角色中转
"""
from sqlalchemy import Column, Integer, ForeignKey, DateTime, UniqueConstraint, String
from datetime import datetime

from .user import Base


class UserPermissionDirect(Base):
    """用户-权限直接关联模型"""
    __tablename__ = "user_permissions_direct"
    __table_args__ = (
        UniqueConstraint('user_id', 'permission_code', name='uix_user_perm_direct'),
        {"schema": "public"}
    )

    id = Column(Integer, primary_key=True, autoincrement=True, comment="ID")
    user_id = Column(Integer, ForeignKey('public.users.user_id', ondelete='CASCADE'), nullable=False, comment="用户ID")
    permission_code = Column(String(200), nullable=False, comment="权限代码(即路由key)")
    granted_by = Column(String(50), nullable=True, comment="授权人")
    created_at = Column(DateTime, default=datetime.utcnow, comment="创建时间")

    def __repr__(self):
        return f"<UserPermissionDirect(user_id={self.user_id}, code={self.permission_code})>"
