"""
Teacher KPI templates and result models
"""

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Index,
)
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class TeacherKPITemplate(AccountBase):
    """模板定义（config schema）"""

    __tablename__ = "teacher_kpi_templates"
    __table_args__ = {"schema": "config"}

    id = Column(Integer, primary_key=True, autoincrement=True, comment="模板ID")
    role = Column(String(50), nullable=False, default="教员", comment="适用角色")
    indicator = Column(String(200), nullable=False, comment="KPI 指标")
    formula = Column(String(500), nullable=True, comment="计算细则")
    data_source = Column(String(100), nullable=True, comment="数据来源/考核人")
    default_weight = Column(Numeric(6, 2), nullable=True, comment="默认权重")
    order_index = Column(Integer, nullable=False, default=0, comment="排序")
    is_active = Column(Boolean, nullable=False, default=True, comment="是否启用")
    created_at = Column(DateTime, server_default=func.now(), comment="创建时间")
    updated_at = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now(),
        comment="更新时间",
    )

    def __repr__(self) -> str:
        return f"<TeacherKPITemplate(role={self.role}, indicator={self.indicator})>"


class TeacherKPIResult(AccountBase):
    """教师 KPI 结果（academic schema）"""

    __tablename__ = "teacher_kpi_results"
    __table_args__ = (
        Index(
            "idx_kpi_result_unique",
            "campus_name",
            "year",
            "month",
            "teacher_id",
            "indicator",
            unique=False,
        ),
        {"schema": "academic"},
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    campus_name = Column(String(100), nullable=False, comment="校区名称")
    year = Column(Integer, nullable=False, comment="年份")
    month = Column(Integer, nullable=False, comment="月份")
    teacher_id = Column(
        Integer,
        ForeignKey("config.teacher_profiles.id", ondelete="SET NULL"),
        nullable=True,
        comment="教员ID",
    )
    teacher_name = Column(String(100), nullable=False, comment="教员姓名")
    role = Column(String(50), nullable=True, comment="岗位/角色")
    template_id = Column(
        Integer,
        ForeignKey("config.teacher_kpi_templates.id", ondelete="SET NULL"),
        nullable=True,
        comment="关联模板ID",
    )
    indicator = Column(String(200), nullable=False, comment="KPI指标")
    formula = Column(String(500), nullable=True, comment="计算细则")
    data_source = Column(String(100), nullable=True, comment="数据来源/考核人")
    weight = Column(Numeric(6, 2), nullable=True, comment="权重(%)")
    score = Column(Numeric(6, 2), nullable=True, comment="得分")
    kpi_value = Column(Numeric(6, 2), nullable=True, comment="KPI值")
    order_index = Column(Integer, nullable=False, default=0, comment="排序")
    created_at = Column(DateTime, server_default=func.now(), comment="创建时间")
    updated_at = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now(),
        comment="更新时间",
    )

    def __repr__(self) -> str:
        return f"<TeacherKPIResult(teacher={self.teacher_name}, year={self.year}, month={self.month})>"


class TeacherKPIAssessment(AccountBase):
    """教师 KPI 考核数据（academic schema）"""

    __tablename__ = "teacher_kpi_assessments"
    __table_args__ = (
        Index(
            "idx_kpi_assessment_unique",
            "campus_name",
            "year",
            "month",
            "teacher_name",
            unique=True,
        ),
        {"schema": "academic"},
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    campus_name = Column(String(100), nullable=False, comment="校区名称")
    year = Column(Integer, nullable=False, comment="年份")
    month = Column(Integer, nullable=False, comment="月份")
    teacher_name = Column(String(100), nullable=False, comment="教员姓名")
    department_performance = Column(Numeric(10, 2), nullable=True, comment="部门业绩")
    assignment_submit_rate = Column(Numeric(6, 2), nullable=True, comment="作业/项目提交率")
    assignment_pass_rate = Column(Numeric(6, 2), nullable=True, comment="作业/项目合格率")
    exam_pass_rate = Column(Numeric(6, 2), nullable=True, comment="考试合格率")
    employment_count = Column(Integer, nullable=True, comment="学员就业人数")
    employment_salary = Column(Numeric(10, 2), nullable=True, comment="平均就业薪资")
    attendance_rate = Column(Numeric(6, 2), nullable=True, comment="全勤率")
    old_student_loss = Column(Numeric(6, 2), nullable=True, comment="老生流失")
    new_student_loss = Column(Numeric(6, 2), nullable=True, comment="新生流失")
    satisfaction = Column(Numeric(6, 2), nullable=True, comment="学员满意度")
    recruitment_completion = Column(Numeric(6, 2), nullable=True, comment="招聘/工作完成率")
    wechat_moments = Column(Integer, nullable=True, comment="朋友圈转发")
    kuaishou_shares = Column(Integer, nullable=True, comment="快手转发")
    douyin_shares = Column(Integer, nullable=True, comment="抖音转发")
    new_media_total = Column(Integer, nullable=True, comment="新媒体转发合计")
    leader_review = Column(Numeric(6, 2), nullable=True, comment="领导评价")
    created_at = Column(DateTime, server_default=func.now(), comment="创建时间")
    updated_at = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now(),
        comment="更新时间",
    )

    def __repr__(self) -> str:
        return f"<TeacherKPIAssessment(teacher={self.teacher_name}, year={self.year}, month={self.month})>"
