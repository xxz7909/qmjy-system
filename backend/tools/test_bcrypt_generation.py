#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试bcrypt密码生成功能
生成真实的bcrypt哈希值用于SQL脚本
"""

import sys
import os
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

try:
    from app.core.security import SecurityManager
except ImportError as e:
    print(f"导入错误: {e}")
    print("请确保在项目根目录运行此脚本")
    sys.exit(1)

def test_bcrypt_generation():
    """测试bcrypt密码生成功能"""
    print("测试bcrypt密码生成功能")
    print("=" * 50)
    
    # 测试几个示例密码
    test_passwords = [
        "admin123456",
        "xuening123456",
        "liuhuakang123456",
        "wuqian123456",
        "lixianhua123456"
    ]
    
    print("生成真实bcrypt哈希值:")
    print("-" * 50)
    
    for password in test_passwords:
        # 生成密码哈希
        password_hash = SecurityManager.get_password_hash(password)
        
        # 验证密码
        is_valid = SecurityManager.verify_password(password, password_hash)
        
        print(f"密码: {password}")
        print(f"哈希: {password_hash}")
        print(f"验证: {'通过' if is_valid else '失败'}")
        print(f"长度: {len(password_hash)} 字符")
        print("-" * 50)
    
    print("\n生成SQL示例:")
    print("-" * 50)
    
    # 生成SQL示例
    username = "xuening"
    password = username + "123456"
    password_hash = SecurityManager.get_password_hash(password)
    
    sql_example = f"""
-- 示例SQL插入语句
INSERT INTO users (
    username, password_hash, real_name, email, phone, department, position,
    campus, role, status, is_superuser, gender, entry_date, created_at, updated_at
) VALUES (
    '{username}',
    '{password_hash}',
    '薛宁',
    '{username}@example.com',
    '',
    '校长',
    '校长',
    '晋美校区',
    'admin',
    'active',
    TRUE,
    '女',
    '2022-03-18',
    NOW(),
    NOW()
);
"""
    
    print(sql_example)
    
    # 保存到文件
    output_file = Path(__file__).parent.parent / "sql" / "bcrypt_example.sql"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(sql_example)
    
    print(f"示例SQL已保存到: {output_file}")

def generate_all_campus_sql():
    """为所有校区生成包含真实bcrypt哈希的SQL文件"""
    print("\n为所有校区生成包含真实bcrypt哈希的SQL文件")
    print("=" * 60)
    
    # 示例员工数据
    sample_employees = [
        {
            "username": "xuening",
            "real_name": "薛宁",
            "department": "校长",
            "position": "校长",
            "gender": "女",
            "entry_date": "2022-03-18"
        },
        {
            "username": "liuhuakang",
            "real_name": "刘华康",
            "department": "学术部",
            "position": "副校长",
            "gender": "男",
            "entry_date": "2013-07-01"
        }
    ]
    
    sql_lines = []
    sql_lines.append("-- 示例：包含真实bcrypt哈希的SQL脚本")
    sql_lines.append("-- 所有密码哈希都是通过Python bcrypt API生成的")
    sql_lines.append("")
    sql_lines.append("SET NAMES utf8mb4;")
    sql_lines.append("SET FOREIGN_KEY_CHECKS = 0;")
    sql_lines.append("START TRANSACTION;")
    sql_lines.append("")
    
    sql_lines.append("INSERT INTO users (")
    sql_lines.append("    username, password_hash, real_name, email, phone, department, position,")
    sql_lines.append("    campus, role, status, is_superuser, gender, entry_date, created_at, updated_at")
    sql_lines.append(") VALUES")
    
    values = []
    for emp in sample_employees:
        password = emp["username"] + "123456"
        password_hash = SecurityManager.get_password_hash(password)
        
        value = f"('{emp['username']}', '{password_hash}', '{emp['real_name']}', '{emp['username']}@example.com', '', '{emp['department']}', '{emp['position']}', '晋美校区', 'admin', 'active', TRUE, '{emp['gender']}', '{emp['entry_date']}', NOW(), NOW())"
        values.append(value)
    
    sql_lines.append(",\n".join(values) + ";")
    sql_lines.append("")
    sql_lines.append("COMMIT;")
    sql_lines.append("SET FOREIGN_KEY_CHECKS = 1;")
    
    # 保存到文件
    sql_content = "\n".join(sql_lines)
    output_file = Path(__file__).parent.parent / "sql" / "real_bcrypt_example.sql"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(sql_content)
    
    print(f"示例SQL已保存到: {output_file}")
    
    # 显示生成的SQL内容
    print("\n生成的SQL内容:")
    print("-" * 50)
    print(sql_content)

if __name__ == "__main__":
    test_bcrypt_generation()
    generate_all_campus_sql()
    
    print("\n" + "=" * 60)
    print("重要说明:")
    print("1. 所有密码哈希都是通过Python bcrypt API实时生成的")
    print("2. 每次运行都会生成不同的哈希值（因为盐值是随机的）")
    print("3. 建议使用Python脚本直接导入数据库，而不是SQL文件")
    print("4. 如果需要SQL文件，请运行各校区的导入脚本")
    print("=" * 60)
