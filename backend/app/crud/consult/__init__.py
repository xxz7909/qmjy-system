"""
咨询部 CRUD 模块
"""

from .face_to_face_check import 当面标准化检查表CRUD, 当面标准化模板配置CRUD
from .phone_check import 电话标准化检查表CRUD, 电话标准化模板配置CRUD
from .entry_exit_summary import 咨询部入职离职汇总表CRUD
from .staff_function import 员工功能分析评分CRUD
from .hr_basic import 人员基础信息CRUD
from .financial_income_refund import 校区月度财务数据CRUD, 管理中心核心数据汇总CRUD
from .consultant_monthly_plan import consultant_monthly_plan_crud

__all__ = [
    "当面标准化检查表CRUD",
    "当面标准化模板配置CRUD",
    "电话标准化检查表CRUD",
    "电话标准化模板配置CRUD",
    "咨询部入职离职汇总表CRUD",
    "员工功能分析评分CRUD",
    "人员基础信息CRUD",
    "校区月度财务数据CRUD",
    "管理中心核心数据汇总CRUD",
    "consultant_monthly_plan_crud",
]
