"""
学术部教员标准化检查表（按日期记录每日检查项的完成情况）
"""

from sqlalchemy import Column, Integer, String, Date, Boolean, DateTime, Index, Text
from sqlalchemy.sql import func
from app.models.user import Base as AccountBase


class 学术部标准化检查表(AccountBase):
    __tablename__ = "学术部标准化检查表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    校区名称 = Column(String(50), nullable=False, comment="校区名称")
    日期 = Column(Date, nullable=False, comment="日期")
    序号 = Column(Integer, nullable=False, comment="项目序号")
    项目名称 = Column(String(100), nullable=False, comment="检查项目")

    需要日期JSON = Column(Text, nullable=True, comment="该项目哪些日期需要检查（JSON，默认全需要）")

    问题JSON = Column(Text, nullable=True, comment="每日问题/备注（JSON，例如：{\"day3\":\"迟到\"}；为空表示无问题）")

    day1 = Column(Boolean, default=False, comment="1日")
    day2 = Column(Boolean, default=False, comment="2日")
    day3 = Column(Boolean, default=False, comment="3日")
    day4 = Column(Boolean, default=False, comment="4日")
    day5 = Column(Boolean, default=False, comment="5日")
    day6 = Column(Boolean, default=False, comment="6日")
    day7 = Column(Boolean, default=False, comment="7日")
    day8 = Column(Boolean, default=False, comment="8日")
    day9 = Column(Boolean, default=False, comment="9日")
    day10 = Column(Boolean, default=False, comment="10日")
    day11 = Column(Boolean, default=False, comment="11日")
    day12 = Column(Boolean, default=False, comment="12日")
    day13 = Column(Boolean, default=False, comment="13日")
    day14 = Column(Boolean, default=False, comment="14日")
    day15 = Column(Boolean, default=False, comment="15日")
    day16 = Column(Boolean, default=False, comment="16日")
    day17 = Column(Boolean, default=False, comment="17日")
    day18 = Column(Boolean, default=False, comment="18日")
    day19 = Column(Boolean, default=False, comment="19日")
    day20 = Column(Boolean, default=False, comment="20日")
    day21 = Column(Boolean, default=False, comment="21日")
    day22 = Column(Boolean, default=False, comment="22日")
    day23 = Column(Boolean, default=False, comment="23日")
    day24 = Column(Boolean, default=False, comment="24日")
    day25 = Column(Boolean, default=False, comment="25日")
    day26 = Column(Boolean, default=False, comment="26日")
    day27 = Column(Boolean, default=False, comment="27日")
    day28 = Column(Boolean, default=False, comment="28日")
    day29 = Column(Boolean, default=False, comment="29日")
    day30 = Column(Boolean, default=False, comment="30日")
    day31 = Column(Boolean, default=False, comment="31日")

    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    __table_args__ = (
        Index("idx_标准化检查_校区日期序号", "校区名称", "日期", "序号", unique=True),
        {"schema": "academic"},
    )
