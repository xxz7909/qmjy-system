"""
学术部日工作总结表（行=任务，含班级/备注，academic schema）
"""

from sqlalchemy import Column, Integer, String, Date, DateTime, Index
from sqlalchemy.sql import func
from app.models.user import Base as AccountBase


class 学术部日工作总结表(AccountBase):
    __tablename__ = "学术部日工作总结表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    校区名称 = Column(String(50), nullable=False, comment="校区名称")
    日期 = Column(Date, nullable=False, comment="日期")
    星期 = Column(String(20), nullable=True, comment="星期")
    执行人 = Column(String(50), nullable=True, comment="执行人")
    班级 = Column(String(50), nullable=True, comment="班级")
    序号 = Column(Integer, nullable=False, comment="任务序号")
    任务名称 = Column(String(200), nullable=True, comment="任务名称")
    任务描述 = Column(String(500), nullable=True, comment="任务描述")
    任务目标 = Column(String(500), nullable=True, comment="任务目标")
    执行时间 = Column(String(100), nullable=True, comment="执行时间")
    最后完成期限 = Column(String(100), nullable=True, comment="最后完成期限")
    权重 = Column(String(50), nullable=True, comment="权重")
    结果 = Column(String(200), nullable=True, comment="结果")
    备注 = Column(String(2000), nullable=True, comment="备注（问题/说明）")

    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    __table_args__ = (
        Index(
            "idx_日工作总结_校区日期执行人班级序号",
            "校区名称",
            "日期",
            "执行人",
            "班级",
            "序号",
            unique=True,
        ),
        {"schema": "academic"},
    )

    def __repr__(self):
        return f"<学术部日工作总结表(校区={self.校区名称}, 日期={self.日期}, 序号={self.序号})>"
