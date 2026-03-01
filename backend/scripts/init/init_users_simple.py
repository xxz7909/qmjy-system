#!/usr/bin/env python3
"""
简化版用户数据初始化脚本
创建少量测试用户
"""

import sys
import os
from datetime import datetime
from typing import List, Dict

# 添加项目路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.database import SessionLocal, engine
from app.models.user import User, UserRole, UserStatus
from app.core.security import security_manager

# 简化的测试用户数据
TEST_USERS = [
    {
        "username": "admin",
        "real_name": "系统管理员",
        "email": "admin@example.com",
        "department": "管理中心",
        "position": "系统管理员",
        "campus": "总部",
        "role": UserRole.ADMIN,
        "gender": "男",
        "entry_date": "2023-01-01"
    },
    {
        "username": "mg001",
        "real_name": "张三",
        "email": "zhangsan@example.com",
        "department": "运营部",
        "position": "运营总监",
        "campus": "管理中心",
        "role": UserRole.MANAGER,
        "gender": "男",
        "entry_date": "2020-01-15"
    },
    {
        "username": "sb001",
        "real_name": "李四",
        "email": "lisi@example.com",
        "department": "咨询部",
        "position": "咨询师",
        "campus": "盛邦校区",
        "role": UserRole.CONSULTANT,
        "gender": "女",
        "entry_date": "2021-03-20"
    },
    {
        "username": "sb002",
        "real_name": "王五",
        "email": "wangwu@example.com",
        "department": "学术部",
        "position": "讲师",
        "campus": "盛邦校区",
        "role": UserRole.TEACHER,
        "gender": "男",
        "entry_date": "2019-06-10"
    },
    {
        "username": "sm001",
        "real_name": "赵六",
        "email": "zhaoliu@example.com",
        "department": "教质部",
        "position": "教质经理",
        "campus": "石美校区",
        "role": UserRole.MANAGER,
        "gender": "女",
        "entry_date": "2020-09-05"
    }
]

def create_test_users():
    """创建测试用户"""
    db = SessionLocal()
    
    try:
        created_count = 0
        skipped_count = 0
        
        print("开始创建测试用户...")
        
        for user_data in TEST_USERS:
            try:
                # 检查用户是否已存在
                existing_user = db.query(User).filter(User.username == user_data["username"]).first()
                if existing_user:
                    print(f"  跳过已存在用户: {user_data['username']} ({user_data['real_name']})")
                    skipped_count += 1
                    continue
                
                # 解析入职日期
                entry_date = None
                if user_data.get("entry_date"):
                    try:
                        entry_date = datetime.strptime(user_data["entry_date"], "%Y-%m-%d")
                    except ValueError:
                        pass
                
                # 创建用户
                user = User(
                    username=user_data["username"],
                    password_hash=security_manager.get_password_hash("123456"),  # 默认密码
                    real_name=user_data["real_name"],
                    email=user_data["email"],
                    department=user_data["department"],
                    position=user_data["position"],
                    campus=user_data["campus"],
                    role=user_data["role"],
                    status=UserStatus.ACTIVE,
                    gender=user_data["gender"],
                    entry_date=entry_date,
                    is_superuser=(user_data["role"] == UserRole.ADMIN)
                )
                
                db.add(user)
                created_count += 1
                
                print(f"  创建用户: {user_data['username']} ({user_data['real_name']}) - {user_data['position']}")
                
            except Exception as e:
                print(f"  创建用户失败: {user_data['real_name']} - {e}")
                db.rollback()
                continue
        
        db.commit()
        print(f"\n用户创建完成:")
        print(f"  新创建: {created_count} 个用户")
        print(f"  跳过: {skipped_count} 个用户")
        print(f"  默认密码: 123456")
        
    except Exception as e:
        print(f"创建用户过程中发生错误: {e}")
        db.rollback()
        raise
    finally:
        db.close()

def main():
    """主函数"""
    print("开始初始化测试用户数据...")
    print("=" * 50)
    
    try:
        # 创建用户表
        from app.models.user import Base
        Base.metadata.create_all(bind=engine)
        print("数据库表创建完成")
        
        # 创建测试用户
        create_test_users()
        
        print("\n" + "=" * 50)
        print("测试用户数据初始化完成!")
        print("\n使用说明:")
        print("  1. 默认管理员账户: admin/admin123")
        print("  2. 测试账户密码: 123456")
        print("  3. 请及时修改默认密码")
        print("  4. 可根据需要调整用户角色和权限")
        
    except Exception as e:
        print(f"\n初始化失败: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
