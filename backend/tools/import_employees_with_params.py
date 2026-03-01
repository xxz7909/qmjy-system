#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
员工数据导入脚本 - 支持参数化数据库连接
可以通过参数指定导入到哪个数据库
"""

import sys
import argparse
from datetime import datetime
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

try:
    from app.core.database import get_database_session
    from app.core.security import SecurityManager
    from app.models.user import User, UserRole, UserStatus
    from app.core.config import get_campus_config
    from sqlalchemy.orm import Session
except ImportError as e:
    print(f"导入错误: {e}")
    print("请确保在项目根目录运行此脚本")
    sys.exit(1)

# 示例员工数据
SAMPLE_EMPLOYEES = [
    {"username": "test_user1", "real_name": "测试用户1", "department": "测试部", "position": "测试员", "gender": "男", "entry_date": "2024-01-01"},
    {"username": "test_user2", "real_name": "测试用户2", "department": "测试部", "position": "测试员", "gender": "女", "entry_date": "2024-01-02"},
]

def create_employee_user(employee_data: dict, db: Session, campus_name: str):
    """创建员工用户"""
    try:
        # 检查用户是否已存在
        existing_user = db.query(User).filter(User.username == employee_data["username"]).first()
        if existing_user:
            print(f"用户 {employee_data['username']} 已存在，跳过创建")
            return None
        
        # 生成默认密码
        default_password = employee_data["username"] + "123456"
        password_hash = SecurityManager.get_password_hash(default_password)
        
        # 确定用户角色
        role = UserRole.STAFF  # 默认为员工角色
        
        # 创建用户对象
        user = User(
            username=employee_data["username"],
            password_hash=password_hash,
            real_name=employee_data["real_name"],
            email=f"{employee_data['username']}@example.com",
            phone="",
            department=employee_data["department"],
            position=employee_data["position"],
            campus=campus_name,
            role=role,
            status=UserStatus.ACTIVE,
            is_superuser=False,
            gender=employee_data["gender"],
            entry_date=datetime.strptime(employee_data["entry_date"], "%Y-%m-%d").date() if employee_data.get("entry_date") else None,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        
        # 添加到数据库
        db.add(user)
        db.commit()
        db.refresh(user)
        
        print(f"成功创建用户: {user.real_name} ({user.username}) - {user.department} {user.position}")
        return user
        
    except Exception as e:
        print(f"创建用户失败 {employee_data['username']}: {e}")
        db.rollback()
        return None

def import_employees_to_database(db_name: str = None, campus_code: str = None, employees_data: list = None):
    """导入员工数据到指定数据库"""
    
    if not employees_data:
        employees_data = SAMPLE_EMPLOYEES
    
    # 获取校区信息
    if campus_code:
        campus_config = get_campus_config(campus_code)
        campus_name = campus_config["name"]
        target_db = campus_config["db_name"]
        print(f"导入到校区: {campus_name} (代码: {campus_code})")
        print(f"目标数据库: {target_db}")
    elif db_name:
        campus_name = "测试校区"
        target_db = db_name
        print(f"导入到数据库: {db_name}")
    else:
        print("错误: 必须指定 db_name 或 campus_code 参数")
        return False
    
    print(f"共需导入 {len(employees_data)} 名员工")
    print("-" * 60)
    
    try:
        # 获取数据库会话
        session = get_database_session(db_name=db_name, campus_code=campus_code)
        
        success_count = 0
        error_count = 0
        
        for i, employee_data in enumerate(employees_data, 1):
            print(f"[{i:2d}/{len(employees_data)}] 处理: {employee_data['real_name']}")
            
            user = create_employee_user(employee_data, session, campus_name)
            if user:
                success_count += 1
            else:
                error_count += 1
        
        print("-" * 60)
        print(f"导入完成!")
        print(f"成功: {success_count} 名员工")
        print(f"失败: {error_count} 名员工")
        
        # 显示默认密码信息
        print("\n默认密码规则:")
        print("  用户名 + '123456'")
        print("  例如: test_user1123456, test_user2123456")
        
        session.close()
        return True
        
    except Exception as e:
        print(f"导入过程中发生错误: {e}")
        return False

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="员工数据导入脚本 - 支持参数化数据库连接")
    parser.add_argument("--db-name", help="数据库名称，如: account, shengbang_db")
    parser.add_argument("--campus-code", help="校区代码，如: center, shengbang, jimei")
    parser.add_argument("--list-campuses", action="store_true", help="列出所有可用的校区配置")
    
    args = parser.parse_args()
    
    # 列出校区配置
    if args.list_campuses:
        print("可用的校区配置:")
        print("-" * 50)
        from app.core.config import CAMPUS_CONFIGS
        for code, config in CAMPUS_CONFIGS.items():
            print(f"代码: {code}")
            print(f"名称: {config['name']}")
            print(f"数据库: {config['db_name']}")
            print(f"描述: {config['description']}")
            print("-" * 50)
        return
    
    # 检查参数
    if not args.db_name and not args.campus_code:
        print("错误: 必须指定 --db-name 或 --campus-code 参数")
        print("使用 --help 查看帮助信息")
        print("使用 --list-campuses 查看可用校区配置")
        return
    
    if args.db_name and args.campus_code:
        print("错误: 不能同时指定 --db-name 和 --campus-code 参数")
        return
    
    print("员工数据导入脚本 - 参数化数据库连接")
    print("=" * 60)
    
    # 执行导入
    success = import_employees_to_database(
        db_name=args.db_name,
        campus_code=args.campus_code,
        employees_data=SAMPLE_EMPLOYEES
    )
    
    if success:
        print("\n导入成功完成!")
    else:
        print("\n导入失败!")
        sys.exit(1)

if __name__ == "__main__":
    main()
