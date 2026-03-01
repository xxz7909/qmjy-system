#!/usr/bin/env python3
"""
快速创建admin用户的简化脚本
"""

import pymysql
import sys
import os
from datetime import datetime

# 添加backend路径到sys.path
backend_path = os.path.join(os.path.dirname(__file__), '..', 'backend')
if backend_path not in sys.path:
    sys.path.insert(0, backend_path)

try:
    from app.core.security import security_manager
except ImportError as e:
    print(f"❌ 导入安全模块失败: {e}")
    print(f"📁 尝试的路径: {backend_path}")
    print("💡 请确保在项目根目录运行此脚本")
    sys.exit(1)

def create_admin_user():
    """快速创建admin用户"""
    
    # 数据库连接参数
    config = {
        'host': 'localhost',
        'port': 3306,
        'user': 'root',
        'password': '1234',
        'database': '市场',
        'charset': 'utf8mb4'
    }
    
    admin_password = 'admin'
    
    try:
        print("生成admin密码哈希...")
        password_hash = security_manager.get_password_hash(admin_password)
        print("密码哈希生成成功")
        
        print("连接数据库...")
        connection = pymysql.connect(**config)
        
        with connection.cursor() as cursor:
            # 删除现有admin用户
            print("删除现有admin用户...")
            cursor.execute("DELETE FROM users WHERE username = 'admin'")
            
            # 创建新admin用户
            print("创建新admin用户...")
            now = datetime.now()
            cursor.execute("""
                INSERT INTO users (
                    username, password_hash, real_name, email, department,
                    position, campus, role, status, is_superuser, gender,
                    created_at, updated_at
                ) VALUES (
                    %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
                )
            """, (
                'admin', password_hash, '系统管理员', 'admin@example.com',
                '管理中心', '系统管理员', '总部', 'admin', 'active',
                True, '男', now, now
            ))
            
            connection.commit()
            print("admin用户创建成功")
            
            # 验证创建结果
            cursor.execute("SELECT username, real_name, role FROM users WHERE username = 'admin'")
            result = cursor.fetchone()
            if result:
                print(f"验证成功: {result[0]} - {result[1]} ({result[2]})")
            
        connection.close()
        
        print("=" * 50)
        print("admin用户创建完成!")
        print(f"登录信息:")
        print(f"   - 用户名: admin")
        print(f"   - 密码: {admin_password}")
        print("=" * 50)
        
    except Exception as e:
        print(f"创建失败: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = create_admin_user()
    sys.exit(0 if success else 1)
