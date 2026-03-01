"""
校区学术部员工业绩逐月统计表（academic schema）
"""

from sqlalchemy import Column, Integer, String, DateTime, Index, UniqueConstraint, Numeric
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class 校区学术部员工业绩逐月统计表(AccountBase):
    """校区学术部员工业绩逐月统计表"""

    __tablename__ = "校区学术部员工业绩逐月统计表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    校区名称 = Column(String(50), nullable=False, comment="校区名称")
    年份 = Column(Integer, nullable=False, comment="年份")
    月份 = Column(Integer, nullable=False, comment="月份 (1-12)")
    教员姓名 = Column(String(50), nullable=False, comment="教员姓名")
    
    # 作业相关
    作业提交率 = Column(Numeric(5, 2), nullable=True, default=0, comment="作业提交率 (%)")
    作业合格率 = Column(Numeric(5, 2), nullable=True, default=0, comment="作业合格率 (%)")
    
    # 考试相关
    考试合格率 = Column(Numeric(5, 2), nullable=True, default=0, comment="考试合格率 (%)")
    
    # 项目相关
    项目合格率 = Column(Numeric(5, 2), nullable=True, default=0, comment="项目合格率 (%)")
    
    # 满意度
    学员满意度 = Column(Numeric(5, 2), nullable=True, default=0, comment="学员满意度 (%)")
    
    # 违纪
    学员违纪 = Column(Integer, nullable=True, default=0, comment="学员违纪次数")
    
    # 就业相关
    就业率 = Column(Numeric(5, 2), nullable=True, default=0, comment="就业率 (%)")
    就业薪资 = Column(Numeric(10, 2), nullable=True, default=0, comment="就业薪资 (元)")
    
    # 口碑相关
    口碑报名 = Column(Integer, nullable=True, default=0, comment="口碑报名人数")
    口碑收入 = Column(Numeric(12, 2), nullable=True, default=0, comment="口碑收入 (元)")
    
    # 新生相关
    带新生人数 = Column(Integer, nullable=True, default=0, comment="带新生人数")
    退费人数 = Column(Integer, nullable=True, default=0, comment="退费人数")

    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    __table_args__ = (
        UniqueConstraint("校区名称", "年份", "月份", "教员姓名", name="uq_员工业绩逐月_校区年月教员"),
        Index("idx_员工业绩逐月_校区年月", "校区名称", "年份", "月份"),
        Index("idx_员工业绩逐月_教员", "教员姓名"),
        {"schema": "academic"},
    )

    def __repr__(self):
        return f"<校区学术部员工业绩逐月统计表(校区={self.校区名称}, 年份={self.年份}, 月份={self.月份}, 教员={self.教员姓名})>"
