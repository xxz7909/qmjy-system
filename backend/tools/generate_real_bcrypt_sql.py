#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成包含真实bcrypt哈希的SQL脚本工具
为所有校区生成包含真实bcrypt密码哈希的SQL文件
"""

import sys
import os
from datetime import datetime
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

try:
    from app.core.security import SecurityManager
    from app.models.user import UserRole
except ImportError as e:
    print(f"导入错误: {e}")
    print("请确保在项目根目录运行此脚本")
    sys.exit(1)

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
        return UserRole.SUPERVISOR
    
    # 讲师和班主任
    if position in ["讲师", "班主任"]:
        return UserRole.SUPERVISOR
    
    # 渠道经理
    if position == "渠道经理":
        return UserRole.MANAGER
    
    # 技术支持
    if position == "技术支持":
        return UserRole.SUPERVISOR
    
    # 分析规划师
    if position == "分析规划师":
        return UserRole.SUPERVISOR
    
    # 财务主管
    if position == "财务主管":
        return UserRole.SUPERVISOR
    
    # 渠道老师
    if position == "渠道老师":
        return UserRole.SUPERVISOR
    
    # 行政人员（宿管、保洁、门卫等）
    if department in ["保洁阿姨", "财务部", "行政部"]:
        return UserRole.STAFF
    
    # 默认员工
    return UserRole.STAFF

def generate_sql_for_campus(employees_data, campus_name, campus_domain, output_filename):
    """为指定校区生成包含真实bcrypt哈希的SQL语句"""
    print(f"生成{campus_name}包含真实bcrypt哈希的SQL语句...")
    
    sql_lines = []
    sql_lines.append(f"-- {campus_name}员工数据导入SQL脚本")
    sql_lines.append(f"-- 根据{campus_name}花名册导入{len(employees_data)}名员工数据")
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
    for emp in employees_data:
        dept = emp["department"]
        if dept not in departments:
            departments[dept] = []
        departments[dept].append(emp)
    
    for dept, employees in departments.items():
        sql_lines.append(f"-- {dept}员工")
        sql_lines.append("INSERT INTO users (")
        sql_lines.append("    username, password_hash, real_name, email, phone, department, position,")
        sql_lines.append("    campus, role, status, is_superuser, gender, entry_date, created_at, updated_at")
        sql_lines.append(") VALUES")
        
        values = []
        for emp in employees:
            # 生成真实密码哈希
            password = emp["username"] + "123456"
            password_hash = SecurityManager.get_password_hash(password)
            
            # 确定角色
            role = determine_user_role(emp["position"], emp["department"])
            is_superuser = "TRUE" if role == UserRole.ADMIN else "FALSE"
            
            # 解析入职日期
            entry_date = parse_entry_date(emp.get("entry_date"))
            entry_date_str = f"'{entry_date}'" if entry_date else "NULL"
            
            value = f"('{emp['username']}', '{password_hash}', '{emp['real_name']}', '{emp['username']}@{campus_domain}', '', '{emp['department']}', '{emp['position']}', '{campus_name}', '{role.value}', 'active', {is_superuser}, '{emp['gender']}', {entry_date_str}, NOW(), NOW())"
            values.append(value)
        
        sql_lines.append(",\n".join(values) + ";")
        sql_lines.append("")
    
    sql_lines.append("-- 提交事务")
    sql_lines.append("COMMIT;")
    sql_lines.append("")
    sql_lines.append(f"-- 显示导入结果统计")
    sql_lines.append(f"SELECT '{campus_name}员工数据导入完成' as '状态';")
    sql_lines.append("")
    sql_lines.append("-- 重置外键检查")
    sql_lines.append("SET FOREIGN_KEY_CHECKS = 1;")
    
    # 写入文件
    sql_content = "\n".join(sql_lines)
    output_path = Path(__file__).parent.parent / "sql" / output_filename
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(sql_content)
    
    print(f"✅ 已生成包含真实bcrypt哈希的SQL文件: {output_path}")
    return sql_content

def main():
    """主函数 - 为所有校区生成真实的bcrypt SQL文件"""
    print("生成所有校区包含真实bcrypt哈希的SQL文件")
    print("=" * 60)
    
    # 验证bcrypt功能
    test_password = "test123456"
    hashed = SecurityManager.get_password_hash(test_password)
    is_valid = SecurityManager.verify_password(test_password, hashed)
    
    if not is_valid:
        print("❌ bcrypt功能验证失败")
        return
    
    print("✅ bcrypt功能验证通过")
    print("-" * 60)
    
    # 这里需要导入各校区的员工数据
    # 由于数据量较大，建议分别运行各校区的导入脚本
    print("请分别运行各校区的导入脚本来生成对应的SQL文件：")
    print("1. python tools/import_employees.py")
    print("2. python tools/import_shengbang_employees.py")
    print("3. python tools/import_jimei_employees.py")
    print("4. python tools/import_shimei_employees.py")
    print("5. python tools/import_jinmei_employees.py")
    print("6. python tools/import_yuanmei_employees.py")
    print("\n每个脚本都会生成对应的 *_real.sql 文件")

if __name__ == "__main__":
    main()
