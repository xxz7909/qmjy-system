"""
Campus project plan model
"""

from sqlalchemy import Column, Date, DateTime, Integer, String, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class CampusProjectPlan(AccountBase):
    """Campus project plan for academic reinforcement projects."""

    __tablename__ = "campus_project_plans"
    __table_args__ = (
        UniqueConstraint(
            "campus_name",
            "class_id",
            "project_number",
            name="uq_campus_project_plan",
        ),
        {"schema": "academic"},
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    campus_name = Column(String(100), nullable=False, comment="校区名称")
    class_id = Column(String(100), nullable=False, comment="班级ID")
    class_name = Column(String(200), nullable=False, comment="班级名称")
    class_advisor = Column(String(100), nullable=True, comment="班主任")
    reinforcement_instructor = Column(String(100), nullable=True, comment="强化教员")
    project_number = Column(String(50), nullable=False, comment="项目序号")
    project_name = Column(String(200), nullable=False, comment="项目名称")
    start_date = Column(Date, nullable=True, comment="项目开始日期")
    end_date = Column(Date, nullable=True, comment="项目结束日期")
    tasks = Column(JSONB, nullable=False, default=list, comment="任务明细(JSON)")
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(
        DateTime, server_default=func.now(), onupdate=func.now(), nullable=False
    )

    def __repr__(self) -> str:  # pragma: no cover - debug helper
        return (
            f"<CampusProjectPlan(campus={self.campus_name}, class={self.class_id}, "
            f"project={self.project_number})>"
        )
