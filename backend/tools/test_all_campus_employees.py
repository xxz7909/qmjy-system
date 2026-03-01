#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试所有校区员工数据导入功能
验证管理中心、盛邦校区、冀美校区、石美校区、晋美校区、原美校区、太美校区、桂美校区的员工数据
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

def test_campus_employee_login():
    """测试各校区员工登录功能"""
    print("测试各校区员工登录功能")
    print("=" * 50)
    
    # 测试各校区的关键员工
    test_users = [
        # 管理中心
        ("fengyu", "冯钰", "运营总监", "总部"),
        ("hanweiming", "韩维明", "市场部经理", "总部"),
        
    # 盛邦校区
    ("jinyuelian", "靳月莲", "校长", "盛邦校区"),
    ("lijinlei", "李金雷", "前端副校长", "盛邦校区"),
    ("zhanglinhua", "张林华", "咨询主管", "盛邦校区"),
        
        # 冀美校区
        ("hanjunping", "韩俊萍", "副总监", "冀美校区"),
        ("shangxiaoying", "尚笑莹", "代理校长", "冀美校区"),
        ("zhaoliang", "赵亮", "后端副校长", "冀美校区"),
        
        # 石美校区
        ("hanyaping", "韩亚萍", "校长", "石美校区"),
        ("zhaojing", "赵静", "副校长", "石美校区"),
        ("zhangzhiheng", "张志恒", "学术经理", "石美校区"),
        
        # 晋美校区
        ("xuening", "薛宁", "校长", "晋美校区"),
        ("liuhuakang", "刘华康", "副校长", "晋美校区"),
        ("wanghongjie", "王红杰", "咨询主管", "晋美校区"),
        
        # 原美校区
        ("wuqian", "吴倩", "执行副校长", "原美校区"),
        ("lixianhua", "李仙花", "副校长", "原美校区"),
        ("cuihanyu", "崔含宇", "副校长", "原美校区"),
        
        # 太美校区
        ("wangyang", "王阳", "学术经理", "太美校区"),
        ("qiaozhuangwei", "乔壮伟", "讲师", "太美校区"),
        ("fengxiaopei", "冯晓佩", "教质经理", "太美校区"),
        
        # 桂美校区
        ("chenxu", "陈旭", "校长", "桂美校区"),
        ("liujijia", "刘积家", "后端副校长", "桂美校区"),
        ("wuyao", "伍瑶", "学术经理", "桂美校区"),
    ]
    
    db = next(get_db())
    
    try:
        for username, real_name, position, campus in test_users:
            user = db.query(User).filter(User.username == username).first()
            if user:
                # 测试密码验证
                test_password = username + "123456"
                is_valid = SecurityManager.verify_password(test_password, user.password_hash)
                
                status = "通过" if is_valid else "失败"
                print(f"{status} {real_name} ({username}) - {campus} {position}")
                
                if is_valid:
                    print(f"   密码: {test_password}")
                    print(f"   角色: {user.role.value}")
                    print(f"   部门: {user.department}")
                    print(f"   状态: {user.status.value}")
            else:
                print(f"未找到用户: {username}")
            print()
    
    except Exception as e:
        print(f"测试失败: {e}")
    finally:
        db.close()

def show_all_campus_statistics():
    """显示所有校区统计信息"""
    print("所有校区员工数据统计")
    print("=" * 60)
    
    db = next(get_db())
    
    try:
        # 按校区统计
        print("校区分布:")
        campus_stats = db.execute(text("""
            SELECT campus, COUNT(*) as count 
            FROM users 
            WHERE username != 'admin' 
            GROUP BY campus 
            ORDER BY count DESC
        """)).fetchall()
        
        total_employees = 0
        for campus, count in campus_stats:
            print(f"  {campus}: {count} 人")
            total_employees += count
        
        print(f"\n总员工数: {total_employees} 人")
        
        # 按部门统计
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
        
        # 按角色统计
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
        
        # 按性别统计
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
    
    except Exception as e:
        print(f"统计失败: {e}")
    finally:
        db.close()

def show_campus_employee_lists():
    """显示各校区员工列表"""
    print("各校区员工详细列表")
    print("=" * 80)
    
    db = next(get_db())
    
    try:
        # 按校区分组显示员工
        campus_list = db.execute(text("""
            SELECT DISTINCT campus 
            FROM users 
            WHERE username != 'admin' 
            ORDER BY campus
        """)).fetchall()
        
        for (campus,) in campus_list:
            print(f"\n【{campus}】")
            
            employees = db.query(User).filter(
                User.campus == campus,
                User.username != 'admin'
            ).order_by(User.department, User.position).all()
            
            current_dept = None
            for emp in employees:
                if emp.department != current_dept:
                    current_dept = emp.department
                    print(f"\n  {current_dept}:")
                
                role_icon = "👑" if emp.role == UserRole.ADMIN else \
                           "👨‍💼" if emp.role == UserRole.MANAGER else \
                           "👨‍💻" if emp.role == UserRole.SUPERVISOR else "👤"
                
                print(f"    {role_icon} {emp.real_name} - {emp.position} ({emp.gender})")
    
    except Exception as e:
        print(f"列表显示失败: {e}")
    finally:
        db.close()

def test_bcrypt_consistency():
    """测试bcrypt一致性"""
    print("测试bcrypt加密一致性")
    print("=" * 40)
    
    db = next(get_db())
    
    try:
        # 检查所有用户的密码哈希格式
        users = db.query(User).filter(User.username != 'admin').all()
        
        bcrypt_count = 0
        invalid_count = 0
        
        for user in users:
            hash_value = user.password_hash
            
            # 检查bcrypt格式
            if hash_value.startswith('$2b$') and len(hash_value) == 60:
                bcrypt_count += 1
            else:
                invalid_count += 1
                print(f"无效哈希格式: {user.username} - {hash_value[:20]}...")
        
        print(f"bcrypt格式正确: {bcrypt_count} 人")
        if invalid_count > 0:
            print(f"格式异常: {invalid_count} 人")
        else:
            print("所有密码都使用bcrypt加密!")
    
    except Exception as e:
        print(f"一致性检查失败: {e}")
    finally:
        db.close()

def test_password_verification():
    """测试密码验证功能"""
    print("测试密码验证功能")
    print("=" * 40)
    
    db = next(get_db())
    
    try:
        # 随机选择几个用户测试密码验证
        test_usernames = ["fengyu", "jinyuelian", "hanjunping", "shangxiaoying"]
        
        for username in test_usernames:
            user = db.query(User).filter(User.username == username).first()
            if user:
                # 测试正确密码
                correct_password = username + "123456"
                is_valid = SecurityManager.verify_password(correct_password, user.password_hash)
                
                # 测试错误密码
                wrong_password = username + "wrong"
                is_invalid = SecurityManager.verify_password(wrong_password, user.password_hash)
                
                status = "通过" if (is_valid and not is_invalid) else "失败"
                print(f"{status} {user.real_name} ({username}) - 密码验证正常")
            else:
                print(f"未找到用户: {username}")
    
    except Exception as e:
        print(f"密码验证测试失败: {e}")
    finally:
        db.close()

def show_recent_employees():
    """显示最近入职的员工"""
    print("最近入职的员工")
    print("=" * 40)
    
    db = next(get_db())
    
    try:
        recent_employees = db.execute(text("""
            SELECT real_name, campus, department, position, entry_date 
            FROM users 
            WHERE username != 'admin' AND entry_date IS NOT NULL
            ORDER BY entry_date DESC 
            LIMIT 10
        """)).fetchall()
        
        for name, campus, dept, pos, date in recent_employees:
            print(f"  {name} - {campus} {dept} {pos} ({date})")
    
    except Exception as e:
        print(f"显示最近员工失败: {e}")
    finally:
        db.close()

def main():
    """主测试函数"""
    print("清美教育所有校区员工数据测试")
    print("=" * 60)
    print("测试管理中心、盛邦校区、冀美校区、石美校区、晋美校区、原美校区、太美校区、桂美校区的员工数据")
    print("=" * 60)
    
    tests = [
        ("校区员工登录测试", test_campus_employee_login),
        ("所有校区统计", show_all_campus_statistics),
        ("各校区员工列表", show_campus_employee_lists),
        ("bcrypt一致性检查", test_bcrypt_consistency),
        ("密码验证测试", test_password_verification),
        ("最近入职员工", show_recent_employees),
    ]
    
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        try:
            test_func()
        except Exception as e:
            print(f"{test_name} 异常: {e}")
    
    print("\n" + "="*60)
    print("所有校区员工数据测试完成!")

if __name__ == "__main__":
    main()
