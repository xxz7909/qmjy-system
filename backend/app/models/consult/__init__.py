"""
咨询部数据模型 (consult schema)
"""

from .face_to_face_check import ConsultBase, 当面标准化检查表, 当面标准化模板配置
from .phone_check import 电话标准化检查表, 电话标准化模板配置
from .entry_exit_summary import 咨询部入职离职汇总表
from .entry_exit_detail import 咨询部入职离职明细表
from .consultation_record import 咨询量主表, 咨询量明细表
from .training_weekly import 咨询部培训周度表
from .training_monthly import 咨询部培训月度表
from .meeting_record import 咨询部会议记录表
from .staff_interview import 咨询部访谈记录表
from .staffing import 咨询部职数汇总表, 咨询师人员明细表, 渠道人员明细表
from .staff_function import 员工功能分析评分表
from .hr_basic import 咨询部人员基础信息表
from .financial_income_refund import 校区月度财务数据, 管理中心核心数据汇总
from .export_approval import 导出审批人, 导出申请
from .consultant_monthly_plan import 咨询师月度计划数据
from .consultant_assignment import 咨询师月度归属记录

__all__ = [
    "ConsultBase",
    "当面标准化检查表",
    "当面标准化模板配置",
    "电话标准化检查表",
    "电话标准化模板配置",
    "咨询部入职离职汇总表",
    "咨询部入职离职明细表",
    "咨询量主表",
    "咨询量明细表",
    "咨询部培训周度表",
    "咨询部培训月度表",
    "咨询部会议记录表",
    "咨询部访谈记录表",
    "咨询部职数汇总表",
    "咨询师人员明细表",
    "渠道人员明细表",
    "员工功能分析评分表",
    "咨询部人员基础信息表",
    "校区月度财务数据",
    "管理中心核心数据汇总",
    "导出审批人",
    "导出申请",
    "咨询师月度计划数据",
    "咨询师月度归属记录",
]
