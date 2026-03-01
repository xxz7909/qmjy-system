"""
咨询师月度校区归属记录模型 (consult schema)
记录每个咨询师每月归属哪个校区，支持跨校区调动场景。
通过月度快照方式，确保历史数据准确性。
"""

from sqlalchemy import Column, Integer, String, DateTime, Index, UniqueConstraint
from sqlalchemy.sql import func
from .face_to_face_check import ConsultBase


class 咨询师月度归属记录(ConsultBase):
    """
    咨询师月度校区归属记录表
    
    解决场景：咨询师内部调动（如1月在盛邦校区、2月调到冀美校区）
    
    工作方式：
    1. 每月首次查询时，若该月无记录，自动从 public.users 快照生成
    2. 发生调动时，更新对应月份的归属记录
    3. 003总表查询咨询师职数时，按月份从此表统计
    """

    __tablename__ = "咨询师月度归属记录"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")

    # 时间维度
    年份 = Column(Integer, nullable=False, comment="年份")
    月份 = Column(Integer, nullable=False, comment="月份(1-12)")

    # 人员信息
    咨询师姓名 = Column(String(50), nullable=False, comment="咨询师真实姓名")
    岗位 = Column(String(50), comment="岗位（咨询师/咨询助理等）")

    # 归属校区
    校区 = Column(String(50), nullable=False, comment="该月归属校区")

    # 是否在职（该月是否作为有效咨询师统计）
    是否在职 = Column(Integer, default=1, comment="该月是否在职: 1=在职 0=离职/停岗")

    # 操作信息
    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")
    操作人 = Column(String(50), comment="最后操作人")
    备注 = Column(String(200), comment="备注（如：从盛邦调入）")

    # 索引和约束
    __table_args__ = (
        # 同一年月同一咨询师只能归属一个校区
        UniqueConstraint('年份', '月份', '咨询师姓名', name='uq_consultant_assignment_year_month_name'),
        Index('idx_assignment_年份_月份_校区', '年份', '月份', '校区'),
        Index('idx_assignment_咨询师', '咨询师姓名'),
        {'schema': 'consult'},
    )
