# 用途: 检查用户部门、职位与角色。
"""检查李建峰的部门信息"""
import sys
sys.path.insert(0, '.')

from app.core.database import SessionLocal
from app.models.user import User
from app.models.role import Role
from app.models.user_role import UserRole

db = SessionLocal()
try:
    user = db.query(User).filter(User.real_name.like('%李建峰%')).first()
    if not user:
        user = db.query(User).filter(User.real_name.like('%李健峰%')).first()
    
    if user:
        print(f'姓名: {user.real_name}')
        print(f'用户名: {user.username}')
        print(f'角色: {user.role}')
        print(f'职位: {user.position}')
        print(f'部门: {user.department}')
        print(f'校区: {user.campus}')
        
        # 检查用户的roles
        user_roles = db.query(Role).join(UserRole).filter(UserRole.user_id == user.user_id).all()
        print(f'\n用户角色列表:')
        for role in user_roles:
            print(f'  - {role.role_name} ({role.role_code})')
    else:
        print('未找到用户李建峰/李健峰')
        
        # 列出所有包含"李"的用户
        print('\n所有包含"李"的用户:')
        users = db.query(User).filter(User.real_name.like('%李%')).all()
        for u in users:
            print(f'  {u.real_name} ({u.username}) - {u.department} - {u.position}')
finally:
    db.close()
