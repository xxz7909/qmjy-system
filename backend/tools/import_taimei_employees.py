#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
太美校区员工数据导入脚本
根据太美校区花名册导入5名员工数据
确保使用bcrypt加密方式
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

# 太美校区员工数据 - 根据花名册整理
TAIMEI_EMPLOYEES = [
    # 学术部
    {"username": "wangyang", "real_name": "王阳", "department": "学术部", "position": "学术经理", "gender": "男", "entry_date": "2020-04-20"},
    {"username": "qiaozhuangwei", "real_name": "乔壮伟", "department": "学术部", "position": "讲师", "gender": "男", "entry_date": "2024-10-14"},
    {"username": "mengjiayi", "real_name": "孟嘉懿", "department": "学术部", "position": "讲师", "gender": "女", "entry_date": "2025-06-17"},
    
    # 教质部
    {"username": "fengxiaopei", "real_name": "冯晓佩", "department": "教质部", "position": "教质经理", "gender": "女", "entry_date": "2023-02-17"},
    {"username": "wangxue", "real_name": "王雪", "department": "教质部", "position": "班主任", "gender": "女", "entry_date": "2025-08-07"},
]

def parse_entry_date(entry_date_str):
    """解析入职日期字符串"""
    if not entry_date_str:
        return None
    
    try:
        # 处理不同的日期格式
        if entry_date_str.count('.') == 2:  # YYYY.M.D
            return datetime.strptime(entry_date_str, "%Y.%m.%d").date()
        elif entry_date_str.count('.') == 1:  # YYYY.M
            return datetime.strptime(entry_date_str, "%Y.%m").date()
        elif entry_date_str.count('-') == 2:  # YYYY-MM-DD
            return datetime.strptime(entry_date_str, "%Y-%m-%d").date()
        elif entry_date_str.count('/') == 2:  # YYYY/M/D
            return datetime.strptime(entry_date_str, "%Y/%m/%d").date()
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
    # 校长级别
    if "校长" in position:
        return UserRole.ADMIN
    
    # 总监级别
    if "总监" in position:
        return UserRole.ADMIN
    
    # 经理级别
    if "经理" in position:
        return UserRole.MANAGER
    
    # 主管级别
    if "主管" in position:
        return UserRole.MANAGER
    
    # 讲师和班主任
    if position in ["讲师", "班主任"]:
        return UserRole.TEACHER
    
    # 渠道经理
    if position == "渠道经理":
        return UserRole.MANAGER
    
    # 技术支持
    if position == "技术支持":
        return UserRole.STAFF
    
    # 默认员工
    return UserRole.STAFF

def create_employee_user(employee_data, db: Session):
    """创建员工用户 - 使用bcrypt加密"""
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
        
        # 使用bcrypt生成密码哈希
        password_hash = SecurityManager.get_password_hash(default_password)
        
        # 创建用户对象
        user = User(
            username=employee_data["username"],
            password_hash=password_hash,  # 使用bcrypt加密的密码
            real_name=employee_data["real_name"],
            email=f"{employee_data['username']}@example.com",
            phone="",  # 暂时为空，后续可补充
            department=employee_data["department"],
            position=employee_data["position"],
            campus="太美校区",  # 设置为太美校区
            role=role,
            status=UserStatus.ACTIVE,
            is_superuser=(role == UserRole.ADMIN),  # 校长级别设为超级用户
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

def verify_bcrypt_encryption():
    """验证bcrypt加密功能"""
    print("验证bcrypt加密功能...")
    
    test_password = "test123456"
    hashed = SecurityManager.get_password_hash(test_password)
    
    print(f"测试密码: {test_password}")
    print(f"bcrypt哈希: {hashed}")
    print(f"哈希长度: {len(hashed)} 字符")
    
    # 验证密码
    is_valid = SecurityManager.verify_password(test_password, hashed)
    print(f"密码验证: {'通过' if is_valid else '失败'}")
    
    # 测试错误密码
    wrong_password = "wrong123456"
    is_invalid = SecurityManager.verify_password(wrong_password, hashed)
    print(f"错误密码验证: {'正确拒绝' if not is_invalid else '错误通过'}")
    
    return is_valid and not is_invalid

def generate_sql_with_real_bcrypt():
    """生成包含真实bcrypt哈希的SQL语句"""
    print("生成包含真实bcrypt哈希的SQL语句...")
    
    sql_lines = []
    sql_lines.append("-- 太美校区员工数据导入SQL脚本")
    sql_lines.append("-- 根据太美校区花名册导入5名员工数据")
    sql_lines.append("-- 确保使用bcrypt加密方式")
    sql_lines.append("-- 执行前请确保users表已创建")
    sql_lines.append("")
    sql_lines.append("-- 设置字符集")
    sql_lines.append("SET NAMES utf8mb4;")
    sql_lines.append("SET FOREIGN_KEY_CHECKS = 0;")
    sql_lines.append("")
    sql_lines.append("-- 开始事务")
    sql_lines.append("START TRANSACTION;")
    sql_lines.append("")
    
    # 按部门分组生成SQL
    departments = {}
    for emp in TAIMEI_EMPLOYEES:
        dept = emp["department"]
        if dept not in departments:
            departments[dept] = []
        departments[dept].append(emp)
    
    for dept_name, employees in departments.items():
        sql_lines.append(f"-- {dept_name}员工")
        sql_lines.append("INSERT INTO users (")
        sql_lines.append("    username, password_hash, real_name, email, phone, department, position,")
        sql_lines.append("    campus, role, status, is_superuser, gender, entry_date, created_at, updated_at")
        sql_lines.append(") VALUES")
        
        for i, emp in enumerate(employees):
            # 生成默认密码（用户名+123456）
            default_password = emp["username"] + "123456"
            
            # 使用bcrypt生成真实密码哈希
            password_hash = SecurityManager.get_password_hash(default_password)
            
            # 解析入职日期
            entry_date = parse_entry_date(emp.get("entry_date"))
            entry_date_str = f"'{entry_date}'" if entry_date else "NULL"
            
            # 确定用户角色
            role = determine_user_role(emp["position"], emp["department"])
            
            # 构建INSERT语句
            values = [
                f"'{emp['username']}'",
                f"'{password_hash}'",
                f"'{emp['real_name']}'",
                f"'{emp['username']}@example.com'",
                "''",
                f"'{emp['department']}'",
                f"'{emp['position']}'",
                "'太美校区'",
                f"'{role.value}'",
                "'active'",
                "TRUE" if role == UserRole.ADMIN else "FALSE",
                f"'{emp['gender']}'",
                entry_date_str,
                "NOW()",
                "NOW()"
            ]
            
            sql_lines.append(f"({', '.join(values)})" + ("," if i < len(employees) - 1 else ";"))
        
        sql_lines.append("")
    
    sql_lines.append("-- 提交事务")
    sql_lines.append("COMMIT;")
    sql_lines.append("")
    sql_lines.append("-- 恢复外键检查")
    sql_lines.append("SET FOREIGN_KEY_CHECKS = 1;")
    sql_lines.append("")
    sql_lines.append("-- 导入完成")
    sql_lines.append(f"-- 共导入 {len(TAIMEI_EMPLOYEES)} 名员工")
    sql_lines.append("-- 默认密码规则: 用户名 + '123456'")
    sql_lines.append("-- 所有密码均使用bcrypt加密存储")
    
    # 写入文件
    sql_content = "\n".join(sql_lines)
    with open("../sql/insert_taimei_employees_real.sql", "w", encoding="utf-8") as f:
        f.write(sql_content)
    
    print("已生成包含真实bcrypt哈希的SQL文件: sql/insert_taimei_employees_real.sql")
    return sql_content

def import_taimei_employees():
    """导入太美校区员工数据"""
    print("开始导入太美校区员工数据...")
    print(f"共需导入 {len(TAIMEI_EMPLOYEES)} 名员工")
    print("-" * 60)
    
    # 首先验证bcrypt功能
    if not verify_bcrypt_encryption():
        print("bcrypt加密功能验证失败，停止导入")
        return
    
    print("bcrypt加密功能验证通过")
    print("-" * 60)
    
    # 生成包含真实bcrypt哈希的SQL文件
    generate_sql_with_real_bcrypt()
    
    # 连接数据库
    db = next(get_db())
    
    success_count = 0
    error_count = 0
    
    try:
        for i, employee_data in enumerate(TAIMEI_EMPLOYEES, 1):
            print(f"[{i:2d}/{len(TAIMEI_EMPLOYEES)}] 处理: {employee_data['real_name']}")
            
            user = create_employee_user(employee_data, db)
            if user:
                success_count += 1
            else:
                error_count += 1
        
        print("-" * 60)
        print(f"导入完成!")
        print(f"成功: {success_count} 名员工")
        print(f"失败: {error_count} 名员工")
        
        # 显示部门统计
        print("\n部门统计:")
        dept_stats = {}
        for emp in TAIMEI_EMPLOYEES:
            dept = emp["department"]
            dept_stats[dept] = dept_stats.get(dept, 0) + 1
        
        for dept, count in sorted(dept_stats.items()):
            print(f"  {dept}: {count} 人")
        
        # 显示默认密码信息
        print("\n默认密码规则:")
        print("  用户名 + '123456'")
        print("  例如: wangyang123456, qiaozhuangwei123456")
        print("\n所有密码均使用bcrypt加密存储!")
        print("建议员工首次登录后修改密码!")
        
    except Exception as e:
        print(f"导入过程中发生错误: {e}")
        db.rollback()
    finally:
        db.close()

def show_employee_summary():
    """显示员工数据摘要"""
    print("太美校区员工花名册摘要")
    print("=" * 50)
    print(f"总人数: {len(TAIMEI_EMPLOYEES)} 人")
    
    # 部门统计
    dept_stats = {}
    gender_stats = {"男": 0, "女": 0}
    
    for emp in TAIMEI_EMPLOYEES:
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
    for emp in TAIMEI_EMPLOYEES:
        pos = emp["position"]
        position_stats[pos] = position_stats.get(pos, 0) + 1
    
    for pos, count in sorted(position_stats.items()):
        print(f"  {pos}: {count} 人")

if __name__ == "__main__":
    print("太美校区员工数据导入工具")
    print("=" * 50)
    print("使用bcrypt加密方式")
    print("=" * 50)
    
    # 显示摘要
    show_employee_summary()
    
    print("\n" + "=" * 50)
    print("自动开始导入太美校区员工数据...")
    import_taimei_employees()
