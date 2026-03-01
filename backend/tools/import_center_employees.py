#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
清美教育员工数据导入脚本
根据管理中心花名册导入23名员工数据
"""

import sys
import os
from datetime import datetime
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

try:
    from app.core.database import get_db
    from app.core.security import SecurityManager
    from app.models.user import User, UserRole, UserStatus
    from sqlalchemy.orm import Session
except ImportError as e:
    print(f"导入错误: {e}")
    print("请确保在项目根目录运行此脚本")
    sys.exit(1)

# 员工数据 - 根据花名册整理
EMPLOYEES_DATA = [
    # 运营部
    {"username": "fengyu", "real_name": "冯钰", "department": "运营部", "position": "运营总监", "gender": "女", "entry_date": "2020-11-18"},
    {"username": "zhangjunfeng", "real_name": "张俊峰", "department": "运营部", "position": "运营", "gender": "男", "entry_date": "2021-05-01"},
    
    # 学术部
    {"username": "dupengtao", "real_name": "杜鹏涛", "department": "学术部", "position": "学术总监", "gender": "男", "entry_date": "2009-01-01"},
    
    # 教质部
    {"username": "sunhongyan", "real_name": "孙宏岩", "department": "教质部", "position": "行政经理", "gender": "女", "entry_date": "2009-09-01"},
    
    # 人资行政部
    {"username": "shijunfang", "real_name": "石军芳", "department": "人资行政部", "position": "人事经理", "gender": "女", "entry_date": "2007-06-01"},
    {"username": "liujieqiong", "real_name": "刘洁琼", "department": "人资行政部", "position": "人事主管", "gender": "女", "entry_date": "2023-07-22"},
    {"username": "wangpeng", "real_name": "王鹏", "department": "人资行政部", "position": "司机", "gender": "男", "entry_date": "2023-10-23"},
    
    # 市场部
    {"username": "hanweiming", "real_name": "韩维明", "department": "市场部", "position": "市场部经理", "gender": "男", "entry_date": "2022-12-12"},
    {"username": "kangqing", "real_name": "康青", "department": "市场部", "position": "市场部副主管", "gender": "女", "entry_date": "2017-12-01"},
    {"username": "yinliyuan", "real_name": "殷立园", "department": "市场部", "position": "SEM竞价", "gender": "女", "entry_date": "2023-01-09"},
    {"username": "xueyuehua", "real_name": "薛跃华", "department": "市场部", "position": "SEM竞价", "gender": "男", "entry_date": "2024-11-07"},
    {"username": "zhanglichen", "real_name": "张立臣", "department": "市场部", "position": "SEM竞价", "gender": "男", "entry_date": "2025-02-12"},
    {"username": "haodongfeng", "real_name": "郝东风", "department": "市场部", "position": "SEM竞价", "gender": "男", "entry_date": "2025-02-12"},
    {"username": "lvyucen", "real_name": "吕玉策", "department": "市场部", "position": "客服主管", "gender": "女", "entry_date": "2019-04-16"},
    {"username": "liangyuchao", "real_name": "梁玉超", "department": "市场部", "position": "网聊", "gender": "女", "entry_date": "2020-09-17"},
    {"username": "shangbingyu", "real_name": "商冰雨", "department": "市场部", "position": "网络客服", "gender": "女", "entry_date": "2022-10-26"},
    {"username": "zhangxiaoxiao", "real_name": "张肖肖", "department": "市场部", "position": "网络客服", "gender": "女", "entry_date": "2023-03-20"},
    {"username": "yuwenli", "real_name": "宇文丽", "department": "市场部", "position": "网络客服", "gender": "女", "entry_date": "2023-10-30"},
    {"username": "fuzheng", "real_name": "傅政", "department": "市场部", "position": "网络客服", "gender": "男", "entry_date": "2025-07-04"},
    {"username": "wangwei", "real_name": "王伟", "department": "市场部", "position": "设计", "gender": "女", "entry_date": "2020-10-22"},
    {"username": "chenlei", "real_name": "陈雷", "department": "市场部", "position": "新媒体运营", "gender": "男", "entry_date": "2024-03-13"},
    {"username": "wangzexi", "real_name": "王泽熙", "department": "市场部", "position": "AI Agent", "gender": "男", "entry_date": "2025-09-25"},
    {"username": "zhangyuxing", "real_name": "张宇行", "department": "市场部", "position": "AI Agent", "gender": "男", "entry_date": "2025-09-22"},
    
    # 财务部
    {"username": "doujianru", "real_name": "窦建茹", "department": "财务", "position": "财务总监", "gender": "女", "entry_date": None},
    {"username": "baolingjuan", "real_name": "鲍玲娟", "department": "财务", "position": "外帐会计", "gender": "女", "entry_date": "2024-05-27"},
]

def parse_entry_date(entry_date_str):
    """解析入职日期字符串"""
    if not entry_date_str:
        return None
    
    try:
        # 处理不同的日期格式
        if entry_date_str.count('.') == 2:  # YYYY.MM.DD
            return datetime.strptime(entry_date_str, "%Y.%m.%d").date()
        elif entry_date_str.count('.') == 1:  # YYYY.MM
            return datetime.strptime(entry_date_str, "%Y.%m").date()
        elif entry_date_str.count('-') == 2:  # YYYY-MM-DD
            return datetime.strptime(entry_date_str, "%Y-%m-%d").date()
        elif len(entry_date_str) == 4:  # YYYY
            return datetime.strptime(entry_date_str, "%Y").date()
        else:
            print(f"警告: 无法解析日期格式: {entry_date_str}")
            return None
    except ValueError as e:
        print(f"警告: 日期解析错误 {entry_date_str}: {e}")
        return None

def determine_user_role(position, department):
    """根据职位和部门确定用户角色"""
    # 总监级别
    if "总监" in position:
        return UserRole.ADMIN
    
    # 经理级别
    if "经理" in position:
        return UserRole.MANAGER
    
    # 主管级别
    if "主管" in position:
        return UserRole.MANAGER
    
    # 特殊职位
    if position in ["AI Agent"]:
        return UserRole.STAFF
    
    # 默认员工
    return UserRole.STAFF

def create_employee_user(employee_data, db: Session):
    """创建员工用户"""
    try:
        # 检查用户是否已存在
        existing_user = db.query(User).filter(User.username == employee_data["username"]).first()
        if existing_user:
            print(f"用户 {employee_data['username']} 已存在，跳过创建")
            return None
        
        # 解析入职日期
        entry_date = parse_entry_date(employee_data.get("entry_date"))
        
        # 确定用户角色
        role = determine_user_role(employee_data["position"], employee_data["department"])
        
        # 生成默认密码（用户名+123456）
        default_password = employee_data["username"] + "123456"
        
        # 创建用户对象
        user = User(
            username=employee_data["username"],
            password_hash=SecurityManager.get_password_hash(default_password),
            real_name=employee_data["real_name"],
            email=f"{employee_data['username']}@example.com",
            phone="",  # 暂时为空，后续可补充
            department=employee_data["department"],
            position=employee_data["position"],
            campus="总部",  # 默认总部
            role=role,
            status=UserStatus.ACTIVE,
            is_superuser=(role == UserRole.ADMIN),  # 总监级别设为超级用户
            gender=employee_data["gender"],
            entry_date=entry_date,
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

def import_employees():
    """导入所有员工数据"""
    print("开始导入清美教育员工数据...")
    print(f"共需导入 {len(EMPLOYEES_DATA)} 名员工")
    print("-" * 50)
    
    # 获取数据库会话
    db = next(get_db())
    
    success_count = 0
    error_count = 0
    
    try:
        for i, employee_data in enumerate(EMPLOYEES_DATA, 1):
            print(f"[{i:2d}/{len(EMPLOYEES_DATA)}] 处理: {employee_data['real_name']}")
            
            user = create_employee_user(employee_data, db)
            if user:
                success_count += 1
            else:
                error_count += 1
        
        print("-" * 50)
        print(f"导入完成!")
        print(f"成功: {success_count} 名员工")
        print(f"失败: {error_count} 名员工")
        
        # 显示部门统计
        print("\n部门统计:")
        dept_stats = {}
        for emp in EMPLOYEES_DATA:
            dept = emp["department"]
            dept_stats[dept] = dept_stats.get(dept, 0) + 1
        
        for dept, count in sorted(dept_stats.items()):
            print(f"  {dept}: {count} 人")
        
        # 显示默认密码信息
        print("\n默认密码规则:")
        print("  用户名 + '123456'")
        print("  例如: admin123456, fengyu123456")
        print("\n建议员工首次登录后修改密码!")
        
    except Exception as e:
        print(f"导入过程中发生错误: {e}")
        db.rollback()
    finally:
        db.close()

def show_employee_summary():
    """显示员工数据摘要"""
    print("清美教育管理中心员工花名册摘要")
    print("=" * 50)
    print(f"总人数: {len(EMPLOYEES_DATA)} 人")
    
    # 部门统计
    dept_stats = {}
    gender_stats = {"男": 0, "女": 0}
    
    for emp in EMPLOYEES_DATA:
        dept = emp["department"]
        dept_stats[dept] = dept_stats.get(dept, 0) + 1
        gender_stats[emp["gender"]] += 1
    
    print("\n部门分布:")
    for dept, count in sorted(dept_stats.items()):
        print(f"  {dept}: {count} 人")
    
    print(f"\n性别分布:")
    print(f"  男: {gender_stats['男']} 人")
    print(f"  女: {gender_stats['女']} 人")
    
    print("\n职位分布:")
    position_stats = {}
    for emp in EMPLOYEES_DATA:
        pos = emp["position"]
        position_stats[pos] = position_stats.get(pos, 0) + 1
    
    for pos, count in sorted(position_stats.items()):
        print(f"  {pos}: {count} 人")

if __name__ == "__main__":
    print("清美教育员工数据导入工具")
    print("=" * 50)
    
    # 显示摘要
    show_employee_summary()
    
    print("\n" + "=" * 50)
    import_employees()