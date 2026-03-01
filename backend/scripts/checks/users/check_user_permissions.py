# 用途: 检查用户权限分配。
"""
检查用户权限脚本
用于调试权限系统
"""
import sys
import os

# 添加项目根目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.permissions import permission_manager
from app.models.user import User
from app.models.role import Role
from app.models.user_role import UserRole


def check_user_permissions(username: str):
    """检查指定用户的权限"""
    db = next(get_db())
    
    try:
        # 查找用户
        user = db.query(User).filter(User.username == username).first()
        
        if not user:
            print(f"❌ 用户 '{username}' 不存在")
            return
        
        print("=" * 60)
        print(f"用户信息检查：{username}")
        print("=" * 60)
        
        # 用户基本信息
        print(f"\n📋 基本信息：")
        print(f"  - 用户ID: {user.user_id}")
        print(f"  - 用户名: {user.username}")
        print(f"  - 真实姓名: {user.real_name}")
        print(f"  - 部门: {user.department}")
        print(f"  - 职位: {user.position}")
        print(f"  - 是否超级用户: {user.is_superuser}")
        print(f"  - 旧版角色字段: {user.role.value if user.role else 'None'}")
        
        # 用户的角色
        user_roles = permission_manager.get_user_roles(db, user)
        print(f"\n🎭 分配的角色（{len(user_roles)}个）：")
        if user_roles:
            for role in user_roles:
                print(f"  - {role.name} ({role.code})")
        else:
            print("  ⚠️  未分配任何角色")
        
        # 用户的权限
        permissions = permission_manager.get_user_permissions(db, user)
        print(f"\n🔑 拥有的权限（{len(permissions)}个）：")
        if permissions:
            if "*" in permissions:
                print("  ✅ 超级用户 - 拥有所有权限")
            else:
                for perm in sorted(permissions):
                    print(f"  - {perm}")
        else:
            print("  ⚠️  没有任何权限")
        
        # 检查企业文化相关权限
        print(f"\n🎯 敏感表格权限检查：")
        required_perms = [
            "academic.enterprise_culture.presentation.view",
            "academic.enterprise_culture.exam.view",
            "academic.core_dashboard.view",
        ]
        
        for perm in required_perms:
            has_perm = permission_manager.check_permission(permissions, perm)
            status = "✅ 有权限" if has_perm else "❌ 无权限"
            print(f"  {perm}: {status}")
        
        print("\n" + "=" * 60)
        
    except Exception as e:
        print(f"❌ 错误: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()


def list_all_users():
    """列出所有用户"""
    db = next(get_db())
    
    try:
        users = db.query(User).all()
        
        print("=" * 60)
        print(f"系统中所有用户（{len(users)}个）")
        print("=" * 60)
        
        for user in users:
            # 获取角色
            user_roles = permission_manager.get_user_roles(db, user)
            roles_str = ", ".join([r.name for r in user_roles]) if user_roles else "无角色"
            
            print(f"\n用户ID {user.user_id}: {user.username} ({user.real_name})")
            print(f"  部门: {user.department or '未设置'}")
            print(f"  职位: {user.position or '未设置'}")
            print(f"  超级用户: {'是' if user.is_superuser else '否'}")
            print(f"  角色: {roles_str}")
        
        print("\n" + "=" * 60)
        
    finally:
        db.close()


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("用法:")
        print("  python check_user_permissions.py <用户名>  # 检查指定用户")
        print("  python check_user_permissions.py --all      # 列出所有用户")
        sys.exit(1)
    
    if sys.argv[1] == "--all":
        list_all_users()
    else:
        check_user_permissions(sys.argv[1])
