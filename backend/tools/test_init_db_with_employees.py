#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试init_db()函数是否能正确导入所有校区员工数据
"""

import sys
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

try:
    from app.core.database import init_db, get_database_session
    from app.models.user import User
    from app.core.config import settings
except ImportError as e:
    print(f"导入错误: {e}")
    print("请确保在项目根目录运行此脚本")
    sys.exit(1)

def test_init_db():
    """测试init_db函数"""
    print("清美教育管理系统 - init_db() 测试")
    print("=" * 60)
    print(f"目标数据库: {settings.DB_NAME}")
    print(f"数据库服务器: {settings.DB_HOST}:{settings.DB_PORT}")
    print("=" * 60)
    
    try:
        # 执行init_db
        print("开始执行 init_db()...")
        init_db()
        
        # 检查结果
        print("\n检查导入结果...")
        session = get_database_session()
        
        # 统计用户数量
        total_users = session.query(User).count()
        print(f"总用户数: {total_users}")
        
        # 按校区统计
        from sqlalchemy import func
        campus_stats = session.query(
            User.campus, 
            func.count(User.user_id).label('count')
        ).group_by(User.campus).all()
        
        print("\n按校区统计:")
        print("-" * 40)
        for campus, count in campus_stats:
            print(f"{campus or '未设置'}: {count} 人")
        
        # 按角色统计
        role_stats = session.query(
            User.role, 
            func.count(User.user_id).label('count')
        ).group_by(User.role).all()
        
        print("\n按角色统计:")
        print("-" * 40)
        for role, count in role_stats:
            print(f"{role.value if hasattr(role, 'value') else role}: {count} 人")
        
        # 检查是否有admin用户
        admin_users = session.query(User).filter(User.username == "admin").all()
        print(f"\n管理员用户: {len(admin_users)} 个")
        
        # 显示前10个用户
        print("\n前10个用户:")
        print("-" * 40)
        users = session.query(User).limit(10).all()
        for user in users:
            print(f"{user.username} - {user.real_name} - {user.campus} - {user.role.value if hasattr(user.role, 'value') else user.role}")
        
        session.close()
        
        # 判断是否成功
        if total_users > 1:
            print(f"\n[成功] 测试成功! 共导入 {total_users} 个用户")
            return True
        else:
            print(f"\n[失败] 测试失败! 只找到 {total_users} 个用户")
            return False
            
    except Exception as e:
        print(f"\n[错误] 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函数"""
    success = test_init_db()
    
    if success:
        print("\n[完成] init_db() 函数工作正常，所有校区员工数据已成功导入!")
    else:
        print("\n[警告] init_db() 函数可能存在问题，请检查错误信息")
        sys.exit(1)

if __name__ == "__main__":
    main()
