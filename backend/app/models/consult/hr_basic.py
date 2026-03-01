"""
咨询部人力资源基础信息表数据模型 (consult schema)
记录咨询部员工的基本信息：学历、籍贯、专业、毕业院校等
"""

from sqlalchemy import Column, Integer, String, Text, Index, UniqueConstraint
from datetime import datetime
from app.models.consult import ConsultBase


class 咨询部人员基础信息表(ConsultBase):
    """咨询部人员基础信息表 - 存储员工人力资源基本信息"""

    __tablename__ = "咨询部人员基础信息表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    年份 = Column(Integer, nullable=False, comment="年份")
    序号 = Column(Integer, nullable=True, comment="序号")
    
    # 员工基本信息
    员工ID = Column(String(50), nullable=True, comment="员工ID（来自public.users）")
    校区 = Column(String(50), nullable=False, comment="校区名称")
    部门 = Column(String(50), nullable=True, default="咨询部", comment="部门")
    岗位 = Column(String(50), nullable=True, comment="岗位")
    岗位类别 = Column(String(50), nullable=True, comment="岗位类别（干部/员工）")
    姓名 = Column(String(50), nullable=False, comment="姓名")
    性别 = Column(String(10), nullable=True, comment="性别")
    民族 = Column(String(20), nullable=True, comment="民族")
    联系电话 = Column(String(50), nullable=True, comment="联系电话")
    籍贯 = Column(String(100), nullable=True, comment="籍贯")
    
    # 第一学历信息
    第一学历 = Column(String(50), nullable=True, comment="第一学历")
    第一学历专业 = Column(String(100), nullable=True, comment="第一学历所学专业")
    第一学历院校 = Column(String(200), nullable=True, comment="第一学历毕业院校")
    
    # 第二学历信息
    第二学历 = Column(String(50), nullable=True, comment="第二学历")
    第二学历专业 = Column(String(100), nullable=True, comment="第二学历所学专业")
    第二学历院校 = Column(String(200), nullable=True, comment="第二学历毕业院校")
    
    # 备注
    备注 = Column(Text, nullable=True, comment="备注")

    创建时间 = Column(
        String(50),
        default=lambda: datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        comment="创建时间"
    )
    更新时间 = Column(
        String(50),
        default=lambda: datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        onupdate=lambda: datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        comment="更新时间"
    )

    __table_args__ = (
        UniqueConstraint('年份', '校区', '姓名', name='uq_hr_basic_year_campus_name'),
        Index('idx_hr_basic_年份', '年份'),
        Index('idx_hr_basic_校区', '校区'),
        Index('idx_hr_basic_姓名', '姓名'),
        Index('idx_hr_basic_员工ID', '员工ID'),
        {"schema": "consult", "comment": "咨询部人员基础信息表"}
    )

    def __repr__(self):
        return f"<咨询部人员基础信息表(记录ID={self.记录ID}, 年份={self.年份}, 校区={self.校区}, 姓名={self.姓名})>"
