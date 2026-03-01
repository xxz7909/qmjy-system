from sqlalchemy import Column, Integer, String, DateTime, Enum, Boolean, Text, Index
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
from enum import Enum as PyEnum

# 为account数据库创建独立的Base
Base = declarative_base()

class UserRole(PyEnum):
    """用户角色枚举"""
    ADMIN = "admin"           # 系统管理员
    MANAGER = "manager"       # 部门经理
    TEACHER = "teacher"       # 教师
    CONSULTANT = "consultant" # 咨询师
    STAFF = "staff"          # 普通员工
    VIEWER = "viewer"        # 只读用户

class UserStatus(PyEnum):
    """用户状态枚举"""
    ACTIVE = "active"         # 活跃
    INACTIVE = "inactive"     # 非活跃
    SUSPENDED = "suspended"   # 暂停
    PENDING = "pending"       # 待激活

class User(Base):
    """用户模型"""
    __tablename__ = "users"
    __table_args__ = (
        Index('ix_users_campus', 'campus'),
        Index('ix_users_status', 'status'),
        Index('ix_users_department', 'department'),
        {"schema": "public"}
    )
    
    # 主键
    user_id = Column(Integer, primary_key=True, autoincrement=True, comment="用户ID")
    
    # 基本信息
    username = Column(String(50), unique=True, nullable=False, comment="用户名")
    password_hash = Column(String(255), nullable=False, comment="密码哈希")
    real_name = Column(String(50), nullable=False, comment="真实姓名")
    email = Column(String(100), unique=True, nullable=True, comment="邮箱")
    phone = Column(String(20), nullable=True, comment="手机号")
    
    # 组织信息
    department = Column(String(50), nullable=True, comment="部门")
    position = Column(String(50), nullable=True, comment="岗位")
    campus = Column(String(50), nullable=True, comment="校区")
    
    # 权限和状态
    role = Column(Enum(UserRole), default=UserRole.STAFF, comment="用户角色")
    status = Column(Enum(UserStatus), default=UserStatus.ACTIVE, comment="用户状态")
    is_superuser = Column(Boolean, default=False, comment="是否超级用户")
    
    # 时间信息
    created_at = Column(DateTime, default=datetime.utcnow, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, comment="更新时间")
    last_login = Column(DateTime, nullable=True, comment="最后登录时间")
    
    # 其他信息
    gender = Column(String(10), nullable=True, comment="性别")
    entry_date = Column(DateTime, nullable=True, comment="入职时间")
    notes = Column(Text, nullable=True, comment="备注")
    
    def __repr__(self):
        return f"<User(username='{self.username}', real_name='{self.real_name}', role='{self.role.value}')>"
    
    def to_dict(self):
        """转换为字典格式"""
        return {
            "user_id": self.user_id,
            "username": self.username,
            "real_name": self.real_name,
            "email": self.email,
            "phone": self.phone,
            "department": self.department,
            "position": self.position,
            "campus": self.campus,
            "role": self.role.value,
            "status": self.status.value,
            "is_superuser": self.is_superuser,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "last_login": self.last_login.isoformat() if self.last_login else None,
            "gender": self.gender,
            "entry_date": self.entry_date.isoformat() if self.entry_date else None,
            "notes": self.notes
        }

class UserSession(Base):
    """用户会话模型"""
    __tablename__ = "user_sessions"
    __table_args__ = (
        Index('ix_user_sessions_user_id', 'user_id'),
        Index('ix_user_sessions_expires_at', 'expires_at'),
        Index('ix_user_sessions_is_active', 'is_active'),
        {"schema": "public"}
    )
    
    session_id = Column(String(255), primary_key=True, comment="会话ID")
    user_id = Column(Integer, nullable=False, comment="用户ID")
    token = Column(String(500), nullable=False, comment="JWT Token")
    expires_at = Column(DateTime, nullable=False, comment="过期时间")
    created_at = Column(DateTime, default=datetime.utcnow, comment="创建时间")
    is_active = Column(Boolean, default=True, comment="是否活跃")
    
    def __repr__(self):
        return f"<UserSession(user_id={self.user_id}, expires_at='{self.expires_at}')>"
