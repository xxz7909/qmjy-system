"""
根据员工职位自动分配角色脚本
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User
from app.models.role import Role
from app.models.user_role import UserRole


def auto_assign_roles_by_position(db: Session):
    """根据员工职位自动分配角色"""
    
    print("=" * 60)
    print("根据职位自动分配角色")
    print("=" * 60)
    
    # 定义职位到角色的映射关系
    position_role_mapping = {
        "董事长": "chairman",
        "学术总监": "academic_director",
        "教质总监": "teaching_director",
        "咨询总监": "consulting_director",
        "市场总监": "marketing_director",
        "人资总监": "hr_director",
        "校长": "principal",
        "学术经理": "academic_manager",
        "学术副经理": "academic_deputy_manager",
    }
    
    # 获取所有用户
    users = db.query(User).all()
    
    assigned_count = 0
    skipped_count = 0
    
    for user in users:
        if not user.position:
            continue
            
        # 查找匹配的角色
        role_code = position_role_mapping.get(user.position)
        if not role_code:
            continue
        
        # 获取角色
        role = db.query(Role).filter(Role.code == role_code).first()
        if not role:
            print(f"  ⚠️  角色不存在: {role_code}")
            continue
        
        # 检查用户是否已有该角色
        existing = db.query(UserRole).filter(
            UserRole.user_id == user.user_id,
            UserRole.role_id == role.role_id
        ).first()
        
        if existing:
            print(f"  ⏭️  用户 {user.username} ({user.real_name}) 已拥有角色: {role.name}")
            skipped_count += 1
        else:
            # 分配角色
            user_role = UserRole(user_id=user.user_id, role_id=role.role_id)
            db.add(user_role)
            print(f"  ✅ 分配角色: {user.username} ({user.real_name}, {user.position}) -> {role.name}")
            assigned_count += 1
    
    db.commit()
    
    print("\n" + "=" * 60)
    print(f"角色分配完成！")
    print(f"  新分配: {assigned_count} 个")
    print(f"  已存在: {skipped_count} 个")
    print("=" * 60)


if __name__ == "__main__":
    db = next(get_db())
    try:
        auto_assign_roles_by_position(db)
    except Exception as e:
        print(f"❌ 错误: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()
