#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
清美教育员工数据快速导入脚本
简化版本，直接使用SQL插入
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

# 员工数据 - 简化版本
EMPLOYEES = [
    # 运营部
    ("fengyu", "冯钰", "运营部", "运营总监", "女", "2020-11-18", "admin"),
    ("zhangjunfeng", "张俊峰", "运营部", "运营", "男", "2021-05-01", "staff"),
    
    # 学术部
    ("dupengtao", "杜鹏涛", "学术部", "学术总监", "男", "2009-01-01", "admin"),
    
    # 教质部
    ("sunhongyan", "孙宏岩", "教质部", "行政经理", "女", "2009-09-01", "manager"),
    
    # 人资行政部
    ("shijunfang", "石军芳", "人资行政部", "人事经理", "女", "2007-06-01", "manager"),
    ("liujieqiong", "刘洁琼", "人资行政部", "人事主管", "女", "2023-07-22", "supervisor"),
    ("wangpeng", "王鹏", "人资行政部", "司机", "男", "2023-10-23", "staff"),
    
    # 市场部
    ("hanweiming", "韩维明", "市场部", "市场部经理", "男", "2022-12-12", "manager"),
    ("kangqing", "康青", "市场部", "市场部副主管", "女", "2017-12-01", "supervisor"),
    ("yinliyuan", "殷立园", "市场部", "SEM竞价", "女", "2023-01-09", "staff"),
    ("xueyuehua", "薛跃华", "市场部", "SEM竞价", "男", "2024-11-07", "staff"),
    ("zhanglichen", "张立臣", "市场部", "SEM竞价", "男", "2025-02-12", "staff"),
    ("haodongfeng", "郝东风", "市场部", "SEM竞价", "男", "2025-02-12", "staff"),
    ("lvyucen", "吕玉策", "市场部", "客服主管", "女", "2019-04-16", "supervisor"),
    ("liangyuchao", "梁玉超", "市场部", "网聊", "女", "2020-09-17", "staff"),
    ("shangbingyu", "商冰雨", "市场部", "网络客服", "女", "2022-10-26", "staff"),
    ("zhangxiaoxiao", "张肖肖", "市场部", "网络客服", "女", "2023-03-20", "staff"),
    ("yuwenli", "宇文丽", "市场部", "网络客服", "女", "2023-10-30", "staff"),
    ("fuzheng", "傅政", "市场部", "网络客服", "男", "2025-07-04", "staff"),
    ("wangwei", "王伟", "市场部", "设计", "女", "2020-10-22", "staff"),
    ("chenlei", "陈雷", "市场部", "新媒体运营", "男", "2024-03-13", "staff"),
    ("wangzexi", "王泽熙", "市场部", "AI Agent", "男", "2025-09-25", "staff"),
    ("zhangyuxing", "张宇行", "市场部", "AI Agent", "男", "2025-09-22", "staff"),
    
    # 财务部
    ("doujianru", "窦建茹", "财务", "财务总监", "女", None, "admin"),
    ("baolingjuan", "鲍玲娟", "财务", "外帐会计", "女", "2024-05-27", "staff"),
]

def quick_import():
    """快速导入员工数据"""
    print("清美教育员工数据快速导入")
    print("=" * 40)
    
    db = next(get_db())
    success_count = 0
    
    try:
        for username, real_name, department, position, gender, entry_date, role in EMPLOYEES:
            # 检查用户是否已存在
            existing = db.query(User).filter(User.username == username).first()
            if existing:
                print(f"跳过: {real_name} (已存在)")
                continue
            
            # 生成密码哈希
            password = username + "123456"
            password_hash = SecurityManager.get_password_hash(password)
            
            # 确定角色枚举
            role_enum = UserRole.ADMIN if role == "admin" else \
                       UserRole.MANAGER if role == "manager" else \
                       UserRole.SUPERVISOR if role == "supervisor" else \
                       UserRole.STAFF
            
            # 创建用户
            user = User(
                username=username,
                password_hash=password_hash,
                real_name=real_name,
                email=f"{username}@example.com",
                phone="",
                department=department,
                position=position,
                campus="总部",
                role=role_enum,
                status=UserStatus.ACTIVE,
                is_superuser=(role == "admin"),
                gender=gender,
                entry_date=entry_date
            )
            
            db.add(user)
            success_count += 1
            print(f"添加: {real_name} - {department} {position}")
        
        db.commit()
        print(f"\n导入完成! 成功添加 {success_count} 名员工")
        
        # 显示统计
        print("\n部门统计:")
        result = db.execute(text("""
            SELECT department, COUNT(*) as count 
            FROM users 
            WHERE username != 'admin' 
            GROUP BY department 
            ORDER BY department
        """)).fetchall()
        
        for row in result:
            print(f"  {row[0]}: {row[1]} 人")
        
        print(f"\n默认密码: 用户名 + '123456'")
        print("例如: fengyu123456, hanweiming123456")
        
    except Exception as e:
        print(f"导入失败: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    quick_import()
