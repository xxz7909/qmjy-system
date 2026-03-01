"""
完整的RBAC权限初始化脚本
根据权限矩阵初始化所有权限、角色和角色-权限关联

权限矩阵说明：
- 董事长(chairman): 全域全数据访问
- 学术总监(academic_director): 全表访问 + 全校区
- 校长(principal): 校区级访问，不含敏感人事表
- 学术经理(academic_manager): 本校区 + 学术业务数据
- 学术副经理(academic_deputy_manager): 与学术经理一致
- 学术教员(teacher): 部分表格 + 部分仅看自己的数据
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.permission import Permission
from app.models.role import Role
from app.models.role_permission import RolePermission
from app.models.user_role import UserRole
from app.models.user import User

# ==================== 权限定义 ====================
# 格式: (code, name, description, module, resource, action)
PERMISSIONS = [
    # 企业文化模块
    ("academic.enterprise_culture.presentation.view", "查看企业文化宣讲计划表", "查看企业文化宣讲计划数据", "academic", "enterprise_culture", "view"),
    ("academic.enterprise_culture.presentation.edit", "编辑企业文化宣讲计划表", "编辑企业文化宣讲计划数据", "academic", "enterprise_culture", "edit"),
    ("academic.enterprise_culture.exam.view", "查看企业文化考试计划表", "查看企业文化考试计划数据", "academic", "enterprise_culture", "view"),
    ("academic.enterprise_culture.exam.edit", "编辑企业文化考试计划表", "编辑企业文化考试计划数据", "academic", "enterprise_culture", "edit"),
    
    # 核心数据汇总
    ("academic.core_dashboard.view", "查看管理中心核心业务数据汇总", "查看管理中心·学术部·核心业务数据汇总", "academic", "core_dashboard", "view"),
    ("academic.core_dashboard.edit", "编辑管理中心核心业务数据汇总", "编辑管理中心·学术部·核心业务数据汇总", "academic", "core_dashboard", "edit"),
    ("academic.campus_core_dashboard.view", "查看校区核心业务数据汇总", "查看校区·学术部·核心业务数据汇总", "academic", "campus_core_dashboard", "view"),
    ("academic.campus_core_dashboard.edit", "编辑校区核心业务数据汇总", "编辑校区·学术部·核心业务数据汇总", "academic", "campus_core_dashboard", "edit"),
    
    # 就业相关
    ("academic.employment.goals.view", "查看就业目标与结果汇总", "查看就业目标与结果汇总表", "academic", "employment", "view"),
    ("academic.employment.goals.edit", "编辑就业目标与结果汇总", "编辑就业目标与结果汇总表", "academic", "employment", "edit"),
    ("academic.employment.class_detail.view", "查看班级就业明细", "查看班级就业明细表", "academic", "employment", "view"),
    ("academic.employment.class_detail.edit", "编辑班级就业明细", "编辑班级就业明细表", "academic", "employment", "edit"),
    
    # 招生相关
    ("academic.enrollment.reputation.view", "查看口碑招生目标与结果汇总表", "查看口碑招生目标与结果汇总", "academic", "enrollment", "view"),
    ("academic.enrollment.reputation.edit", "编辑口碑招生目标与结果汇总表", "编辑口碑招生目标与结果汇总", "academic", "enrollment", "edit"),
    ("academic.enrollment.plan.view", "查看口碑招生计划与执行统计表", "查看口碑招生计划与执行统计", "academic", "enrollment", "view"),
    ("academic.enrollment.plan.edit", "编辑口碑招生计划与执行统计表", "编辑口碑招生计划与执行统计", "academic", "enrollment", "edit"),
    ("academic.enrollment.key_results.view", "查看口碑招生关键点结果汇总表", "查看口碑招生关键点结果汇总", "academic", "enrollment", "view"),
    ("academic.enrollment.key_results.edit", "编辑口碑招生关键点结果汇总表", "编辑口碑招生关键点结果汇总", "academic", "enrollment", "edit"),
    
    # 新生维稳
    ("academic.stability.view", "查看新生维稳统计", "查看新生维稳统计表", "academic", "stability", "view"),
    ("academic.stability.edit", "编辑新生维稳统计", "编辑新生维稳统计表", "academic", "stability", "edit"),
    
    # 学术部项目
    ("academic.project_plan.view", "查看学术部项目计划表", "查看学术部项目计划", "academic", "project", "view"),
    ("academic.project_plan.edit", "编辑学术部项目计划表", "编辑学术部项目计划", "academic", "project", "edit"),
    
    # 班级相关
    ("academic.class.salary.view", "查看班薪资预估表", "查看班薪资预估数据", "academic", "class", "view"),
    ("academic.class.salary.edit", "编辑班薪资预估表", "编辑班薪资预估数据", "academic", "class", "edit"),
    ("academic.class.schedule.view", "查看班排课表", "查看班排课数据", "academic", "class", "view"),
    ("academic.class.schedule.edit", "编辑班排课表", "编辑班排课数据", "academic", "class", "edit"),
    ("academic.class.homework.view", "查看班作业成绩表", "查看班作业成绩数据", "academic", "class", "view"),
    ("academic.class.homework.edit", "编辑班作业成绩表", "编辑班作业成绩数据", "academic", "class", "edit"),
    ("academic.class.exam.view", "查看班考试成绩表", "查看班考试成绩数据", "academic", "class", "view"),
    ("academic.class.exam.edit", "编辑班考试成绩表", "编辑班考试成绩数据", "academic", "class", "edit"),
    ("academic.class.project.view", "查看班项目成绩表", "查看班项目成绩数据", "academic", "class", "view"),
    ("academic.class.project.edit", "编辑班项目成绩表", "编辑班项目成绩数据", "academic", "class", "edit"),
    ("academic.class.pressure_interview.view", "查看班压力面试成绩表", "查看班压力面试成绩数据", "academic", "class", "view"),
    ("academic.class.pressure_interview.edit", "编辑班压力面试成绩表", "编辑班压力面试成绩数据", "academic", "class", "edit"),
    
    # 学员相关
    ("academic.satisfaction.view", "查看学员满意度成绩表", "查看学员满意度成绩数据", "academic", "satisfaction", "view"),
    ("academic.satisfaction.edit", "编辑学员满意度成绩表", "编辑学员满意度成绩数据", "academic", "satisfaction", "edit"),
    ("academic.student.interview.view", "查看学员访谈记录表", "查看学员访谈记录数据", "academic", "student", "view"),
    ("academic.student.interview.edit", "编辑学员访谈记录表", "编辑学员访谈记录数据", "academic", "student", "edit"),
    
    # 听课相关
    ("academic.audit.score.view", "查看听课成绩表", "查看听课成绩数据", "academic", "audit", "view"),
    ("academic.audit.score.edit", "编辑听课成绩表", "编辑听课成绩数据", "academic", "audit", "edit"),
    ("academic.audit.grading.view", "查看听课打分表", "查看听课打分数据", "academic", "audit", "view"),
    ("academic.audit.grading.edit", "编辑听课打分表", "编辑听课打分数据", "academic", "audit", "edit"),
    
    # 教员相关
    ("academic.teacher.hours.view", "查看教员课时统计表", "查看教员课时统计数据", "academic", "teacher", "view"),
    ("academic.teacher.hours.edit", "编辑教员课时统计表", "编辑教员课时统计数据", "academic", "teacher", "edit"),
    ("academic.teacher.standardization.view", "查看教员标准化检查表", "查看教员标准化检查数据", "academic", "teacher", "view"),
    ("academic.teacher.standardization.edit", "编辑教员标准化检查表", "编辑教员标准化检查数据", "academic", "teacher", "edit"),
    ("academic.teacher.analysis.view", "查看教员功能分析总表", "查看教员功能分析数据", "academic", "teacher", "view"),
    ("academic.teacher.analysis.edit", "编辑教员功能分析总表", "编辑教员功能分析数据", "academic", "teacher", "edit"),
    ("academic.teacher.kpi.view", "查看教员KPI计划表", "查看教员KPI计划数据", "academic", "teacher", "view"),
    ("academic.teacher.kpi.edit", "编辑教员KPI计划表", "编辑教员KPI计划数据", "academic", "teacher", "edit"),
    ("academic.teacher.reward.view", "查看教员业绩奖惩表", "查看教员业绩奖惩数据", "academic", "teacher", "view"),
    ("academic.teacher.reward.edit", "编辑教员业绩奖惩表", "编辑教员业绩奖惩数据", "academic", "teacher", "edit"),
    ("academic.teacher.hours_summary.view", "查看教员课时汇总表", "查看教员课时汇总数据", "academic", "teacher", "view"),
    ("academic.teacher.hours_summary.edit", "编辑教员课时汇总表", "编辑教员课时汇总数据", "academic", "teacher", "edit"),
    ("academic.teacher.interview.view", "查看教员访谈记录表", "查看教员访谈记录数据", "academic", "teacher", "view"),
    ("academic.teacher.interview.edit", "编辑教员访谈记录表", "编辑教员访谈记录数据", "academic", "teacher", "edit"),
    ("academic.teacher.daily.view", "查看教员日工单", "查看教员日工单数据", "academic", "teacher", "view"),
    ("academic.teacher.daily.edit", "编辑教员日工单", "编辑教员日工单数据", "academic", "teacher", "edit"),
    
    # 会议记录
    ("academic.meeting.view", "查看会议记录表", "查看会议记录数据", "academic", "meeting", "view"),
    ("academic.meeting.edit", "编辑会议记录表", "编辑会议记录数据", "academic", "meeting", "edit"),
    
    # 后端新生安排
    ("academic.newbie.daily.view", "查看后端每日新生安排表", "查看后端每日新生安排数据", "academic", "newbie", "view"),
    ("academic.newbie.daily.edit", "编辑后端每日新生安排表", "编辑后端每日新生安排数据", "academic", "newbie", "edit"),
]

# ==================== 角色定义 ====================
# 格式: (code, name, description)
ROLES = [
    ("chairman", "董事长", "最高管理层，拥有全部权限"),
    ("academic_director", "学术总监", "学术部最高管理，全表访问+全校区"),
    ("principal", "校长", "校区最高管理，校区级访问"),
    ("academic_manager", "学术经理", "学术部门管理，本校区+学术业务数据"),
    ("academic_deputy_manager", "学术副经理", "学术部门副管理，与学术经理权限一致"),
    ("teacher", "学术教员", "一线教员，部分表格+部分仅看自己"),
]

# ==================== 角色-权限映射 ====================
# 格式: {role_code: [(permission_code, data_scope), ...]}
# data_scope: "all"=全部数据, "campus"=本校区, "self"=仅自己

# 董事长权限 - 全部权限，全域访问
CHAIRMAN_PERMISSIONS = [
    # 全部view权限
    ("academic.enterprise_culture.presentation.view", "all"),
    ("academic.enterprise_culture.presentation.edit", "all"),
    ("academic.enterprise_culture.exam.view", "all"),
    ("academic.enterprise_culture.exam.edit", "all"),
    ("academic.core_dashboard.view", "all"),
    ("academic.core_dashboard.edit", "all"),
    ("academic.campus_core_dashboard.view", "all"),
    ("academic.campus_core_dashboard.edit", "all"),
    ("academic.employment.goals.view", "all"),
    ("academic.employment.goals.edit", "all"),
    ("academic.employment.class_detail.view", "all"),
    ("academic.employment.class_detail.edit", "all"),
    ("academic.enrollment.reputation.view", "all"),
    ("academic.enrollment.reputation.edit", "all"),
    ("academic.enrollment.plan.view", "all"),
    ("academic.enrollment.plan.edit", "all"),
    ("academic.enrollment.key_results.view", "all"),
    ("academic.enrollment.key_results.edit", "all"),
    ("academic.stability.view", "all"),
    ("academic.stability.edit", "all"),
    ("academic.project_plan.view", "all"),
    ("academic.project_plan.edit", "all"),
    ("academic.class.salary.view", "all"),
    ("academic.class.salary.edit", "all"),
    ("academic.class.schedule.view", "all"),
    ("academic.class.schedule.edit", "all"),
    ("academic.class.homework.view", "all"),
    ("academic.class.homework.edit", "all"),
    ("academic.class.exam.view", "all"),
    ("academic.class.exam.edit", "all"),
    ("academic.class.project.view", "all"),
    ("academic.class.project.edit", "all"),
    ("academic.class.pressure_interview.view", "all"),
    ("academic.class.pressure_interview.edit", "all"),
    ("academic.satisfaction.view", "all"),
    ("academic.satisfaction.edit", "all"),
    ("academic.student.interview.view", "all"),
    ("academic.student.interview.edit", "all"),
    ("academic.audit.score.view", "all"),
    ("academic.audit.score.edit", "all"),
    ("academic.audit.grading.view", "all"),
    ("academic.audit.grading.edit", "all"),
    ("academic.teacher.hours.view", "all"),
    ("academic.teacher.hours.edit", "all"),
    ("academic.teacher.standardization.view", "all"),
    ("academic.teacher.standardization.edit", "all"),
    ("academic.teacher.analysis.view", "all"),
    ("academic.teacher.analysis.edit", "all"),
    ("academic.teacher.kpi.view", "all"),
    ("academic.teacher.kpi.edit", "all"),
    ("academic.teacher.reward.view", "all"),
    ("academic.teacher.reward.edit", "all"),
    ("academic.teacher.hours_summary.view", "all"),
    ("academic.teacher.hours_summary.edit", "all"),
    ("academic.teacher.interview.view", "all"),
    ("academic.teacher.interview.edit", "all"),
    ("academic.teacher.daily.view", "all"),
    ("academic.teacher.daily.edit", "all"),
    ("academic.meeting.view", "all"),
    ("academic.meeting.edit", "all"),
    ("academic.newbie.daily.view", "all"),
    ("academic.newbie.daily.edit", "all"),
]

# 学术总监权限 - 与董事长一致
ACADEMIC_DIRECTOR_PERMISSIONS = CHAIRMAN_PERMISSIONS.copy()

# 校长权限 - 不含管理中心汇总、教员业绩奖惩、课时汇总、访谈记录等敏感表
PRINCIPAL_PERMISSIONS = [
    ("academic.campus_core_dashboard.view", "campus"),
    ("academic.campus_core_dashboard.edit", "campus"),
    ("academic.employment.goals.view", "campus"),
    ("academic.employment.goals.edit", "campus"),
    ("academic.employment.class_detail.view", "campus"),
    ("academic.employment.class_detail.edit", "campus"),
    ("academic.enrollment.reputation.view", "campus"),
    ("academic.enrollment.reputation.edit", "campus"),
    ("academic.enrollment.plan.view", "campus"),
    ("academic.enrollment.plan.edit", "campus"),
    ("academic.enrollment.key_results.view", "campus"),
    ("academic.enrollment.key_results.edit", "campus"),
    ("academic.stability.view", "campus"),
    ("academic.stability.edit", "campus"),
    ("academic.project_plan.view", "campus"),
    ("academic.project_plan.edit", "campus"),
    ("academic.class.salary.view", "campus"),
    ("academic.class.salary.edit", "campus"),
    ("academic.class.schedule.view", "campus"),
    ("academic.class.schedule.edit", "campus"),
    ("academic.class.homework.view", "campus"),
    ("academic.class.homework.edit", "campus"),
    ("academic.class.exam.view", "campus"),
    ("academic.class.exam.edit", "campus"),
    ("academic.class.project.view", "campus"),
    ("academic.class.project.edit", "campus"),
    ("academic.class.pressure_interview.view", "campus"),
    ("academic.class.pressure_interview.edit", "campus"),
    ("academic.satisfaction.view", "campus"),
    ("academic.satisfaction.edit", "campus"),
    ("academic.student.interview.view", "campus"),
    ("academic.student.interview.edit", "campus"),
    ("academic.audit.score.view", "campus"),
    ("academic.audit.score.edit", "campus"),
    ("academic.audit.grading.view", "campus"),
    ("academic.audit.grading.edit", "campus"),
    ("academic.teacher.hours.view", "campus"),
    ("academic.teacher.hours.edit", "campus"),
    ("academic.teacher.standardization.view", "campus"),
    ("academic.teacher.standardization.edit", "campus"),
    ("academic.teacher.analysis.view", "campus"),
    ("academic.teacher.analysis.edit", "campus"),
    ("academic.teacher.kpi.view", "campus"),
    ("academic.teacher.kpi.edit", "campus"),
    ("academic.teacher.daily.view", "campus"),
    ("academic.teacher.daily.edit", "campus"),
    ("academic.meeting.view", "campus"),
    ("academic.meeting.edit", "campus"),
    ("academic.newbie.daily.view", "campus"),
    ("academic.newbie.daily.edit", "campus"),
]

# 学术经理权限 - 与校长基本一致，本校区范围
ACADEMIC_MANAGER_PERMISSIONS = PRINCIPAL_PERMISSIONS.copy()

# 学术副经理权限 - 与学术经理一致
ACADEMIC_DEPUTY_MANAGER_PERMISSIONS = ACADEMIC_MANAGER_PERMISSIONS.copy()

# 学术教员权限 - 部分表格，部分仅看自己
TEACHER_PERMISSIONS = [
    # 仅看自己的数据
    ("academic.teacher.hours.view", "self"),
    ("academic.teacher.kpi.view", "self"),
    ("academic.teacher.daily.view", "self"),
    ("academic.teacher.daily.edit", "self"),
    
    # 可以看全部（本校区）的数据
    ("academic.employment.goals.view", "campus"),
    ("academic.employment.class_detail.view", "campus"),
    ("academic.enrollment.reputation.view", "campus"),
    ("academic.enrollment.plan.view", "campus"),
    ("academic.enrollment.key_results.view", "campus"),
    ("academic.stability.view", "campus"),
    ("academic.project_plan.view", "campus"),
    ("academic.class.salary.view", "campus"),
    ("academic.class.schedule.view", "campus"),
    ("academic.class.homework.view", "campus"),
    ("academic.class.homework.edit", "campus"),
    ("academic.class.exam.view", "campus"),
    ("academic.class.exam.edit", "campus"),
    ("academic.class.project.view", "campus"),
    ("academic.class.project.edit", "campus"),
    ("academic.class.pressure_interview.view", "campus"),
    ("academic.class.pressure_interview.edit", "campus"),
    ("academic.satisfaction.view", "campus"),
    ("academic.satisfaction.edit", "campus"),
    ("academic.student.interview.view", "campus"),
    ("academic.student.interview.edit", "campus"),
    ("academic.audit.score.view", "campus"),
    ("academic.audit.grading.view", "campus"),
    ("academic.teacher.standardization.view", "campus"),
    ("academic.meeting.view", "campus"),
    ("academic.newbie.daily.view", "campus"),
]

# 角色权限映射
ROLE_PERMISSIONS_MAP = {
    "chairman": CHAIRMAN_PERMISSIONS,
    "academic_director": ACADEMIC_DIRECTOR_PERMISSIONS,
    "principal": PRINCIPAL_PERMISSIONS,
    "academic_manager": ACADEMIC_MANAGER_PERMISSIONS,
    "academic_deputy_manager": ACADEMIC_DEPUTY_MANAGER_PERMISSIONS,
    "teacher": TEACHER_PERMISSIONS,
}

# ==================== 职位到角色映射 ====================
POSITION_ROLE_MAP = {
    # 最高层
    "老板": "chairman",
    "董事长": "chairman",
    
    # 学术总监
    "学术总监": "academic_director",
    
    # 校长级别（包含各种副校长）
    "校长": "principal",
    "副校长": "principal",
    "代理校长": "principal",
    "执行副校长": "principal",
    "前端副校长": "principal",
    "后端副校长": "principal",
    "渠道副校长": "principal",
    
    # 学术经理
    "学术经理": "academic_manager",
    
    # 学术副经理
    "学术副经理": "academic_deputy_manager",
    
    # 教员/讲师（核心：实际数据库中是"讲师"）
    "讲师": "teacher",
    "学术教员": "teacher",
    "教员": "teacher",
    "Java教员": "teacher",
    "前端教员": "teacher",
    "Python教员": "teacher",
    "UI教员": "teacher",
    "大数据教员": "teacher",
    "云计算教员": "teacher",
    "网工讲师": "teacher",
    "渠道老师": "teacher",
    "班主任": "teacher",  # 班主任也算教学人员
}


def init_permissions(db: Session):
    """初始化所有权限"""
    print("\n=== 初始化权限 ===")
    created_count = 0
    updated_count = 0
    
    for code, name, description, module, resource, action in PERMISSIONS:
        existing = db.query(Permission).filter(Permission.code == code).first()
        if existing:
            # 更新现有权限
            existing.name = name
            existing.description = description
            existing.module = module
            existing.resource = resource
            existing.action = action
            existing.is_system = True
            existing.is_active = True
            updated_count += 1
        else:
            # 创建新权限
            permission = Permission(
                code=code,
                name=name,
                description=description,
                module=module,
                resource=resource,
                action=action,
                is_system=True,
                is_active=True,
            )
            db.add(permission)
            created_count += 1
    
    db.commit()
    print(f"权限: 创建 {created_count} 个, 更新 {updated_count} 个")
    return created_count, updated_count


def init_roles(db: Session):
    """初始化所有角色"""
    print("\n=== 初始化角色 ===")
    created_count = 0
    updated_count = 0
    
    for code, name, description in ROLES:
        existing = db.query(Role).filter(Role.code == code).first()
        if existing:
            # 更新现有角色
            existing.name = name
            existing.description = description
            existing.is_system = True
            existing.is_active = True
            updated_count += 1
        else:
            # 创建新角色
            role = Role(
                code=code,
                name=name,
                description=description,
                is_system=True,
                is_active=True,
            )
            db.add(role)
            created_count += 1
    
    db.commit()
    print(f"角色: 创建 {created_count} 个, 更新 {updated_count} 个")
    return created_count, updated_count


def init_role_permissions(db: Session):
    """初始化角色-权限关联"""
    print("\n=== 初始化角色-权限关联 ===")
    
    # 先清除所有现有的角色权限关联
    db.query(RolePermission).delete()
    db.commit()
    print("已清除旧的角色-权限关联")
    
    # 获取所有角色和权限的映射
    roles = {r.code: r for r in db.query(Role).all()}
    permissions = {p.code: p for p in db.query(Permission).all()}
    
    created_count = 0
    errors = []
    
    for role_code, permission_list in ROLE_PERMISSIONS_MAP.items():
        role = roles.get(role_code)
        if not role:
            errors.append(f"角色不存在: {role_code}")
            continue
        
        for perm_code, data_scope in permission_list:
            permission = permissions.get(perm_code)
            if not permission:
                errors.append(f"权限不存在: {perm_code}")
                continue
            
            rp = RolePermission(
                role_id=role.role_id,
                permission_id=permission.permission_id,
                data_scope=data_scope,
            )
            db.add(rp)
            created_count += 1
    
    db.commit()
    
    if errors:
        print(f"警告: {len(errors)} 个错误:")
        for e in errors[:10]:  # 只显示前10个错误
            print(f"  - {e}")
    
    print(f"角色-权限关联: 创建 {created_count} 个")
    return created_count


def auto_assign_roles(db: Session):
    """根据职位自动分配角色"""
    print("\n=== 自动分配角色 ===")
    
    # 获取所有角色
    roles = {r.code: r for r in db.query(Role).all()}
    
    # 获取所有用户
    users = db.query(User).filter(User.position.isnot(None)).all()
    
    assigned_count = 0
    for user in users:
        position = user.position
        if not position:
            continue
        
        # 查找匹配的角色
        role_code = POSITION_ROLE_MAP.get(position)
        if not role_code:
            # 模糊匹配
            for pos_key, r_code in POSITION_ROLE_MAP.items():
                if pos_key in position:
                    role_code = r_code
                    break
        
        if not role_code:
            continue
        
        role = roles.get(role_code)
        if not role:
            continue
        
        # 检查是否已分配
        existing = db.query(UserRole).filter(
            UserRole.user_id == user.user_id,
            UserRole.role_id == role.role_id
        ).first()
        
        if not existing:
            user_role = UserRole(
                user_id=user.user_id,
                role_id=role.role_id,
            )
            db.add(user_role)
            assigned_count += 1
            print(f"  {user.real_name} ({position}) -> {role.name}")
    
    db.commit()
    print(f"自动分配角色: {assigned_count} 个")
    return assigned_count


def print_summary(db: Session):
    """打印汇总信息"""
    print("\n" + "=" * 60)
    print("=== 权限系统汇总 ===")
    print("=" * 60)
    
    # 统计权限数量
    perm_count = db.query(Permission).count()
    print(f"\n权限总数: {perm_count}")
    
    # 按模块统计
    from sqlalchemy import func
    module_stats = db.query(
        Permission.module,
        func.count(Permission.permission_id)
    ).group_by(Permission.module).all()
    print("\n按模块统计:")
    for module, count in module_stats:
        print(f"  - {module}: {count} 个权限")
    
    # 统计角色数量
    role_count = db.query(Role).count()
    print(f"\n角色总数: {role_count}")
    
    # 角色权限统计
    print("\n各角色权限数量:")
    roles = db.query(Role).order_by(Role.role_id).all()
    for role in roles:
        rp_count = db.query(RolePermission).filter(
            RolePermission.role_id == role.role_id
        ).count()
        print(f"  - {role.name} ({role.code}): {rp_count} 个权限")
    
    # 用户角色统计
    print("\n用户角色分配:")
    for role in roles:
        user_count = db.query(UserRole).filter(
            UserRole.role_id == role.role_id
        ).count()
        if user_count > 0:
            print(f"  - {role.name}: {user_count} 个用户")


def main():
    """主函数"""
    print("=" * 60)
    print("RBAC 权限系统完整初始化")
    print("=" * 60)
    
    db = SessionLocal()
    try:
        # 1. 初始化权限
        init_permissions(db)
        
        # 2. 初始化角色
        init_roles(db)
        
        # 3. 初始化角色-权限关联
        init_role_permissions(db)
        
        # 4. 自动分配角色
        auto_assign_roles(db)
        
        # 5. 打印汇总
        print_summary(db)
        
        print("\n" + "=" * 60)
        print("✅ RBAC 权限系统初始化完成！")
        print("=" * 60)
        
    except Exception as e:
        db.rollback()
        print(f"\n❌ 初始化失败: {e}")
        import traceback
        traceback.print_exc()
        return 1
    finally:
        db.close()
    
    return 0


if __name__ == "__main__":
    exit(main())
