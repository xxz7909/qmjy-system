"""
权限系统初始化脚本
创建默认的角色和权限数据
"""
import sys
import os

# 添加项目根目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.role import Role
from app.models.permission import Permission
from app.models.role_permission import RolePermission
from app.models.user_role import UserRole
from app.models.user import User


def init_permissions(db: Session):
    """初始化权限数据"""
    print("开始初始化权限...")
    
    permissions_data = [
        # 学术部 - 企业文化 - 宣讲计划
        {
            "code": "academic.enterprise_culture.presentation.view",
            "name": "查看企业文化宣讲计划",
            "description": "查看企业文化宣讲计划表的权限",
            "module": "academic",
            "resource": "enterprise_culture_presentation",
            "action": "view",
            "is_system": True,
        },
        {
            "code": "academic.enterprise_culture.presentation.edit",
            "name": "编辑企业文化宣讲计划",
            "description": "创建、编辑、更新企业文化宣讲计划表的权限",
            "module": "academic",
            "resource": "enterprise_culture_presentation",
            "action": "edit",
            "is_system": True,
        },
        {
            "code": "academic.enterprise_culture.presentation.delete",
            "name": "删除企业文化宣讲计划",
            "description": "删除企业文化宣讲计划表的权限",
            "module": "academic",
            "resource": "enterprise_culture_presentation",
            "action": "delete",
            "is_system": True,
        },
        {
            "code": "academic.enterprise_culture.presentation.export",
            "name": "导出企业文化宣讲计划",
            "description": "导出企业文化宣讲计划表的权限",
            "module": "academic",
            "resource": "enterprise_culture_presentation",
            "action": "export",
            "is_system": True,
        },
        
        # 学术部 - 企业文化 - 考试计划
        {
            "code": "academic.enterprise_culture.exam.view",
            "name": "查看企业文化考试计划",
            "description": "查看企业文化考试计划表的权限",
            "module": "academic",
            "resource": "enterprise_culture_exam",
            "action": "view",
            "is_system": True,
        },
        {
            "code": "academic.enterprise_culture.exam.edit",
            "name": "编辑企业文化考试计划",
            "description": "创建、编辑、更新企业文化考试计划表的权限",
            "module": "academic",
            "resource": "enterprise_culture_exam",
            "action": "edit",
            "is_system": True,
        },
        {
            "code": "academic.enterprise_culture.exam.delete",
            "name": "删除企业文化考试计划",
            "description": "删除企业文化考试计划表的权限",
            "module": "academic",
            "resource": "enterprise_culture_exam",
            "action": "delete",
            "is_system": True,
        },
        {
            "code": "academic.enterprise_culture.exam.export",
            "name": "导出企业文化考试计划",
            "description": "导出企业文化考试计划表的权限",
            "module": "academic",
            "resource": "enterprise_culture_exam",
            "action": "export",
            "is_system": True,
        },
        
        # 学术部 - 核心业务数据汇总
        {
            "code": "academic.core_dashboard.view",
            "name": "查看核心业务数据汇总",
            "description": "查看学术部核心业务数据汇总的权限",
            "module": "academic",
            "resource": "core_dashboard",
            "action": "view",
            "is_system": True,
        },
        {
            "code": "academic.core_dashboard.edit",
            "name": "编辑核心业务数据汇总",
            "description": "编辑学术部核心业务数据汇总的权限",
            "module": "academic",
            "resource": "core_dashboard",
            "action": "edit",
            "is_system": True,
        },
        
        # 通配符权限
        {
            "code": "academic.*",
            "name": "学术部全部权限",
            "description": "学术部所有模块的全部权限",
            "module": "academic",
            "resource": "*",
            "action": "*",
            "is_system": True,
        },
        {
            "code": "management.*",
            "name": "管理中心全部权限",
            "description": "管理中心所有模块的全部权限",
            "module": "management",
            "resource": "*",
            "action": "*",
            "is_system": True,
        },
        {
            "code": "teaching_quality.*",
            "name": "教质部全部权限",
            "description": "教质部所有模块的全部权限",
            "module": "teaching_quality",
            "resource": "*",
            "action": "*",
            "is_system": True,
        },
        {
            "code": "consulting.*",
            "name": "咨询部全部权限",
            "description": "咨询部所有模块的全部权限",
            "module": "consulting",
            "resource": "*",
            "action": "*",
            "is_system": True,
        },
        {
            "code": "marketing.*",
            "name": "市场部全部权限",
            "description": "市场部所有模块的全部权限",
            "module": "marketing",
            "resource": "*",
            "action": "*",
            "is_system": True,
        },
        {
            "code": "hr.*",
            "name": "人资部全部权限",
            "description": "人资部所有模块的全部权限",
            "module": "hr",
            "resource": "*",
            "action": "*",
            "is_system": True,
        },
    ]
    
    created_count = 0
    for perm_data in permissions_data:
        # 检查权限是否已存在
        existing = db.query(Permission).filter(Permission.code == perm_data["code"]).first()
        if not existing:
            permission = Permission(**perm_data)
            db.add(permission)
            created_count += 1
            print(f"  创建权限: {perm_data['code']}")
        else:
            print(f"  权限已存在: {perm_data['code']}")
    
    db.commit()
    print(f"权限初始化完成，创建了 {created_count} 个新权限\n")


def init_roles(db: Session):
    """初始化角色数据"""
    print("开始初始化角色...")
    
    roles_data = [
        {
            "code": "chairman",
            "name": "董事长",
            "description": "公司最高管理者，拥有所有权限",
            "is_system": True,
        },
        {
            "code": "academic_director",
            "name": "学术总监",
            "description": "学术部负责人，拥有学术部全部权限",
            "is_system": True,
        },
        {
            "code": "teaching_director",
            "name": "教质总监",
            "description": "教质部负责人，拥有教质部全部权限",
            "is_system": True,
        },
        {
            "code": "consulting_director",
            "name": "咨询总监",
            "description": "咨询部负责人，拥有咨询部全部权限",
            "is_system": True,
        },
        {
            "code": "marketing_director",
            "name": "市场总监",
            "description": "市场部负责人，拥有市场部全部权限",
            "is_system": True,
        },
        {
            "code": "hr_director",
            "name": "人资总监",
            "description": "人资部负责人，拥有人资部全部权限",
            "is_system": True,
        },
        {
            "code": "principal",
            "name": "校长",
            "description": "校区负责人，拥有所在校区全部权限",
            "is_system": True,
        },
        {
            "code": "academic_manager",
            "name": "学术经理",
            "description": "学术部经理，负责学术事务管理",
            "is_system": True,
        },
        {
            "code": "academic_deputy_manager",
            "name": "学术副经理",
            "description": "学术部副经理，协助学术事务管理",
            "is_system": True,
        },
        {
            "code": "department_manager",
            "name": "部门经理",
            "description": "部门管理者",
            "is_system": True,
        },
        {
            "code": "staff",
            "name": "普通员工",
            "description": "普通员工角色",
            "is_system": True,
        },
    ]
    
    created_count = 0
    for role_data in roles_data:
        # 检查角色是否已存在
        existing = db.query(Role).filter(Role.code == role_data["code"]).first()
        if not existing:
            role = Role(**role_data)
            db.add(role)
            created_count += 1
            print(f"  创建角色: {role_data['name']} ({role_data['code']})")
        else:
            print(f"  角色已存在: {role_data['name']} ({role_data['code']})")
    
    db.commit()
    print(f"角色初始化完成，创建了 {created_count} 个新角色\n")


def init_role_permissions(db: Session):
    """初始化角色权限关联"""
    print("开始初始化角色权限关联...")
    
    # 定义角色-权限映射
    role_permission_mapping = {
        "chairman": [
            "academic.*",
            "management.*",
            "teaching_quality.*",
            "consulting.*",
            "marketing.*",
            "hr.*",
        ],
        "academic_director": [
            "academic.*",
        ],
        "principal": [
            "academic.core_dashboard.view",
            "academic.core_dashboard.edit",
        ],
        "academic_manager": [
            "academic.core_dashboard.view",
            "academic.core_dashboard.edit",
        ],
        "academic_deputy_manager": [
            "academic.core_dashboard.view",
        ],
        "teaching_director": [
            "teaching_quality.*",
        ],
        "consulting_director": [
            "consulting.*",
        ],
        "marketing_director": [
            "marketing.*",
        ],
        "hr_director": [
            "hr.*",
        ],
    }
    
    created_count = 0
    for role_code, permission_codes in role_permission_mapping.items():
        role = db.query(Role).filter(Role.code == role_code).first()
        if not role:
            print(f"  警告: 角色 {role_code} 不存在，跳过")
            continue
        
        for perm_code in permission_codes:
            permission = db.query(Permission).filter(Permission.code == perm_code).first()
            if not permission:
                print(f"  警告: 权限 {perm_code} 不存在，跳过")
                continue
            
            # 检查关联是否已存在
            existing = db.query(RolePermission).filter(
                RolePermission.role_id == role.role_id,
                RolePermission.permission_id == permission.permission_id
            ).first()
            
            if not existing:
                role_perm = RolePermission(
                    role_id=role.role_id,
                    permission_id=permission.permission_id
                )
                db.add(role_perm)
                created_count += 1
                print(f"  分配权限: {role.name} <- {permission.name}")
            else:
                print(f"  权限已分配: {role.name} <- {permission.name}")
    
    db.commit()
    print(f"角色权限关联初始化完成，创建了 {created_count} 个新关联\n")


def assign_user_roles(db: Session):
    """为已有用户分配角色（示例）"""
    print("开始为用户分配角色...")
    
    # 这里可以根据实际情况为用户分配角色
    # 示例：为admin用户分配董事长角色
    admin_user = db.query(User).filter(User.username == "admin").first()
    if admin_user:
        chairman_role = db.query(Role).filter(Role.code == "chairman").first()
        if chairman_role:
            existing = db.query(UserRole).filter(
                UserRole.user_id == admin_user.user_id,
                UserRole.role_id == chairman_role.role_id
            ).first()
            
            if not existing:
                user_role = UserRole(
                    user_id=admin_user.user_id,
                    role_id=chairman_role.role_id
                )
                db.add(user_role)
                db.commit()
                print(f"  为用户 {admin_user.username} 分配角色: {chairman_role.name}")
            else:
                print(f"  用户 {admin_user.username} 已拥有角色: {chairman_role.name}")
    else:
        print("  警告: 未找到admin用户")
    
    print("用户角色分配完成\n")


def main():
    """主函数"""
    print("=" * 60)
    print("权限系统初始化脚本")
    print("=" * 60)
    print()
    
    # 获取数据库会话
    db = next(get_db())
    
    try:
        # 1. 初始化权限
        init_permissions(db)
        
        # 2. 初始化角色
        init_roles(db)
        
        # 3. 初始化角色权限关联
        init_role_permissions(db)
        
        # 4. 为用户分配角色（可选）
        assign_user_roles(db)
        
        print("=" * 60)
        print("权限系统初始化完成！")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n错误: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()
