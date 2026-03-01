"""
教员功能分析总表数据库模型
"""

from sqlalchemy import Column, Integer, String, Float, DateTime, Index
from sqlalchemy.sql import func
from app.models.user import Base as AccountBase


class 教员功能分析总表(AccountBase):
    """存储各校区各年月的教员功能分析数据"""

    __tablename__ = "教员功能分析总表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    校区名称 = Column(String(50), nullable=False, comment="校区名称")
    年份 = Column(Integer, nullable=False, comment="年份")
    月份 = Column(Integer, nullable=False, comment="月份")
    序号 = Column(Integer, nullable=False, comment="序号")
    姓名 = Column(String(100), nullable=True, comment="教师姓名")

    就业率 = Column(Float, nullable=True, comment="就业率")
    就业薪资 = Column(Float, nullable=True, comment="就业薪资")
    口碑人数 = Column(Float, nullable=True, comment="口碑人数")
    口碑收入 = Column(Float, nullable=True, comment="口碑收入")
    带新生人数 = Column(Float, nullable=True, comment="带新生人数")
    新生流失人数 = Column(Float, nullable=True, comment="新生流失人数")
    作业提交率 = Column(Float, nullable=True, comment="作业提交率")
    作业合格率 = Column(Float, nullable=True, comment="作业合格率")
    考试合格率 = Column(Float, nullable=True, comment="考试合格率")
    项目提交率 = Column(Float, nullable=True, comment="项目提交率")
    项目合格率 = Column(Float, nullable=True, comment="项目合格率")
    学员满意度 = Column(Float, nullable=True, comment="学员满意度")
    学员违纪 = Column(Float, nullable=True, comment="学员违纪")
    上级听课 = Column(Float, nullable=True, comment="上级听课")
    教员平均 = Column(Float, nullable=True, comment="教员平均")

    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    __table_args__ = (
        Index("idx_教员功能分析_校区年月", "校区名称", "年份", "月份"),
        Index("idx_教员功能分析_校区", "校区名称"),
        {'schema': 'academic'},
    )

    def __repr__(self):
        return f"<教员功能分析总表(记录ID={self.记录ID}, 校区={self.校区名称}, {self.年份}-{self.月份}, 序号={self.序号})>"
