#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试员工数据导入功能
验证导入的员工数据是否正确
"""

import sys
import os
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

try:
    from app.core.database import get_db
    from app.core.security import SecurityManager
    from app.models.user import User, UserRole, UserStatus
    from sqlalchemy.orm import Session
    from sqlalchemy import text
except ImportError as e:
    print(f"导入错误: {e}")
    print("请确保在项目根目录运行此脚本")
    sys.exit(1)

def test_employee_login():
    """测试员工登录功能"""
    print("测试员工登录功能")
    print("=" * 40)
    
    # 测试几个关键员工的登录
    test_users = [
        ("fengyu", "冯钰", "运营总监"),
        ("hanweiming", "韩维明", "市场部经理"),
        ("dupengtao", "杜鹏涛", "学术总监"),
        ("doujianru", "窦建茹", "财务总监"),
    ]
    
    db = next(get_db())
    
    try:
        for username, real_name, position in test_users:
            user = db.query(User).filter(User.username == username).first()
            if user:
                # 测试密码验证
                test_password = username + "123456"
                is_valid = SecurityManager.verify_password(test_password, user.password_hash)
                
                status = "✅ 通过" if is_valid else "❌ 失败"
                print(f"{status} {real_name} ({username}) - {position}")
                
                if is_valid:
                    print(f"   密码: {test_password}")
                    print(f"   角色: {user.role.value}")
                    print(f"   部门: {user.department}")
                    print(f"   状态: {user.status.value}")
            else:
                print(f"❌ 未找到用户: {username}")
            print()
    
    except Exception as e:
        print(f"测试失败: {e}")
    finally:
        db.close()

def show_employee_statistics():
    """显示员工统计信息"""
    print("员工数据统计")
    print("=" * 40)
    
    db = next(get_db())
    
    try:
        # 总人数
        total_count = db.query(User).filter(User.username != 'admin').count()
        print(f"总员工数: {total_count} 人")
        
        # 部门统计
        print("\n部门分布:")
        dept_stats = db.execute(text("""
            SELECT department, COUNT(*) as count 
            FROM users 
            WHERE username != 'admin' 
            GROUP BY department 
            ORDER BY count DESC
        """)).fetchall()
        
        for dept, count in dept_stats:
            print(f"  {dept}: {count} 人")
        
        # 角色统计
        print("\n角色分布:")
        role_stats = db.execute(text("""
            SELECT role, COUNT(*) as count 
            FROM users 
            WHERE username != 'admin' 
            GROUP BY role 
            ORDER BY role
        """)).fetchall()
        
        for role, count in role_stats:
            print(f"  {role}: {count} 人")
        
        # 性别统计
        print("\n性别分布:")
        gender_stats = db.execute(text("""
            SELECT gender, COUNT(*) as count 
            FROM users 
            WHERE username != 'admin' 
            GROUP BY gender 
            ORDER BY gender
        """)).fetchall()
        
        for gender, count in gender_stats:
            print(f"  {gender}: {count} 人")
        
        # 最近入职的员工
        print("\n最近入职的员工:")
        recent_employees = db.execute(text("""
            SELECT real_name, department, position, entry_date 
            FROM users 
            WHERE username != 'admin' AND entry_date IS NOT NULL
            ORDER BY entry_date DESC 
            LIMIT 5
        """)).fetchall()
        
        for name, dept, pos, date in recent_employees:
            print(f"  {name} - {dept} {pos} ({date})")
    
    except Exception as e:
        print(f"统计失败: {e}")
    finally:
        db.close()

def show_employee_list():
    """显示员工列表"""
    print("员工详细列表")
    print("=" * 80)
    
    db = next(get_db())
    
    try:
        employees = db.query(User).filter(User.username != 'admin').order_by(User.department, User.position).all()
        
        current_dept = None
        for emp in employees:
            if emp.department != current_dept:
                current_dept = emp.department
                print(f"\n【{current_dept}】")
            
            role_icon = "👑" if emp.role == UserRole.ADMIN else \
                       "👨‍💼" if emp.role == UserRole.MANAGER else \
                       "👨‍💻" if emp.role == UserRole.SUPERVISOR else "👤"
            
            print(f"  {role_icon} {emp.real_name} - {emp.position} ({emp.gender})")
    
    except Exception as e:
        print(f"列表显示失败: {e}")
    finally:
        db.close()

def test_password_reset():
    """测试密码重置功能"""
    print("测试密码重置功能")
    print("=" * 40)
    
    # 选择一个测试用户
    test_username = "fengyu"
    new_password = "newpassword123"
    
    db = next(get_db())
    
    try:
        user = db.query(User).filter(User.username == test_username).first()
        if user:
            # 更新密码
            user.password_hash = SecurityManager.get_password_hash(new_password)
            db.commit()
            
            # 验证新密码
            is_valid = SecurityManager.verify_password(new_password, user.password_hash)
            
            if is_valid:
                print(f"✅ 密码重置成功: {user.real_name}")
                print(f"   新密码: {new_password}")
                
                # 恢复原密码
                original_password = test_username + "123456"
                user.password_hash = SecurityManager.get_password_hash(original_password)
                db.commit()
                print(f"   已恢复原密码: {original_password}")
            else:
                print(f"❌ 密码重置失败: {user.real_name}")
        else:
            print(f"❌ 未找到用户: {test_username}")
    
    except Exception as e:
        print(f"密码重置测试失败: {e}")
        db.rollback()
    finally:
        db.close()

def main():
    """主函数"""
    print("清美教育员工数据导入测试")
    print("=" * 50)
    
    while True:
        print("\n请选择测试项目:")
        print("1. 显示员工统计")
        print("2. 显示员工列表")
        print("3. 测试员工登录")
        print("4. 测试密码重置")
        print("5. 运行所有测试")
        print("0. 退出")
        
        choice = input("\n请输入选择 (0-5): ").strip()
        
        if choice == "0":
            print("退出测试")
            break
        elif choice == "1":
            show_employee_statistics()
        elif choice == "2":
            show_employee_list()
        elif choice == "3":
            test_employee_login()
        elif choice == "4":
            test_password_reset()
        elif choice == "5":
            show_employee_statistics()
            show_employee_list()
            test_employee_login()
            test_password_reset()
        else:
            print("无效选择，请重新输入")

if __name__ == "__main__":
    main()
