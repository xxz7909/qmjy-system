"""
Reputation key point detail model
"""

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class ReputationKeyPointDetail(AccountBase):
    """口碑招生关键点结果明细"""

    __tablename__ = "reputation_key_point_details"
    __table_args__ = {"schema": "academic"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    campus_name = Column(String(100), nullable=False, comment="校区名称")
    year = Column(Integer, nullable=False, comment="年份")
    month = Column(Integer, nullable=False, comment="月份")
    teacher_name = Column(String(100), nullable=False, comment="教员姓名")
    wechat_moments_count = Column(Integer, nullable=False, default=0, comment="朋友圈数量")
    douyin_count = Column(Integer, nullable=False, default=0, comment="抖音数量")
    kuaishou_count = Column(Integer, nullable=False, default=0, comment="快手数量")
    xiaohongshu_count = Column(Integer, nullable=False, default=0, comment="小红书数量")
    current_student_interview_count = Column(Integer, nullable=False, default=0, comment="在校生访谈")
    graduate_interview_count = Column(Integer, nullable=False, default=0, comment="毕业生访谈")
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(
        DateTime, server_default=func.now(), onupdate=func.now(), nullable=False
    )

    def __repr__(self) -> str:  # pragma: no cover - debug helper
        return (
            f"<ReputationKeyPointDetail(campus={self.campus_name}, "
            f"year={self.year}, month={self.month}, teacher={self.teacher_name})>"
        )
