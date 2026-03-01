"""
咨询量导出审批模型
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, JSON
from sqlalchemy.sql import func
from app.models.consult.face_to_face_check import ConsultBase


class 导出审批人(ConsultBase):
    """导出审批人配置表"""
    __tablename__ = "咨询量导出审批人"
    __table_args__ = {'schema': 'consult'}
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=False, comment="用户ID")
    user_name = Column(String(50), nullable=False, comment="用户名")
    real_name = Column(String(50), nullable=False, comment="真实姓名")
    is_active = Column(Boolean, default=True, comment="是否启用")
    created_at = Column(DateTime, server_default=func.now(), comment="创建时间")
    created_by = Column(Integer, comment="创建人ID")


class 导出申请(ConsultBase):
    """导出申请表"""
    __tablename__ = "咨询量导出申请"
    __table_args__ = {'schema': 'consult'}
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    applicant_id = Column(Integer, nullable=False, comment="申请人ID")
    applicant_name = Column(String(50), nullable=False, comment="申请人姓名")
    applicant_campus = Column(String(50), comment="申请人校区")
    reason = Column(Text, nullable=False, comment="申请原因")
    filters = Column(JSON, comment="筛选条件")
    total_records = Column(Integer, default=0, comment="记录总数")
    status = Column(String(20), default='pending', comment="状态: pending/approved/rejected")
    approver_id = Column(Integer, comment="审批人ID")
    approver_name = Column(String(50), comment="审批人姓名")
    approval_time = Column(DateTime, comment="审批时间")
    approval_comment = Column(Text, comment="审批意见")
    download_url = Column(String(500), comment="下载地址")
    download_expires_at = Column(DateTime, comment="下载过期时间")
    created_at = Column(DateTime, server_default=func.now(), comment="创建时间")
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), comment="更新时间")
