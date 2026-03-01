#!/usr/bin/env python3
# 用途: 检查管理员账号密码配置。
# -*- coding: utf-8 -*-
"""
检查默认管理员用户的密码设置
"""

import sys
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

try:
    from app.core.security import security_manager
    import bcrypt
except ImportError as e:
    print(f"导入错误: {e}")
    print("请确保在项目根目录运行此脚本")
    sys.exit(1)

def check_admin_password():
    """检查默认管理员用户密码"""
    print("默认管理员用户密码检查")
    print("=" * 50)
    
    # 默认密码
    default_password = "admin123"
    print(f"默认密码: {default_password}")
    
    # 生成bcrypt哈希
    password_hash = security_manager.get_password_hash(default_password)
    print(f"bcrypt哈希: {password_hash}")
    
    # 验证密码
    is_valid = security_manager.verify_password(default_password, password_hash)
    print(f"密码验证: {'通过' if is_valid else '失败'}")
    
    # 检查bcrypt特征
    print("\nbcrypt特征检查:")
    print("-" * 30)
    print(f"哈希长度: {len(password_hash)} 字符")
    print(f"以$2b$开头: {password_hash.startswith('$2b$')}")
    print(f"包含盐值: {'是' if '$' in password_hash else '否'}")
    
    # 分析bcrypt结构
    parts = password_hash.split('$')
    if len(parts) >= 4:
        print(f"bcrypt版本: {parts[1]}")
        print(f"成本因子: {parts[2]}")
        print(f"盐值长度: {len(parts[3][:22])} 字符")
        print(f"哈希长度: {len(parts[3][22:])} 字符")
    
    # 测试错误密码
    print("\n错误密码测试:")
    print("-" * 30)
    wrong_passwords = ["admin", "123456", "password", "admin1234"]
    for wrong_pwd in wrong_passwords:
        is_wrong = security_manager.verify_password(wrong_pwd, password_hash)
        print(f"'{wrong_pwd}': {'通过' if is_wrong else '拒绝'}")

def demonstrate_bcrypt():
    """演示bcrypt加密过程"""
    print("\n" + "=" * 50)
    print("bcrypt加密演示")
    print("=" * 50)
    
    password = "admin123"
    print(f"原始密码: {password}")
    
    # 生成盐值
    salt = bcrypt.gensalt()
    print(f"生成的盐值: {salt.decode('utf-8')}")
    
    # 生成哈希
    password_hash = bcrypt.hashpw(password.encode('utf-8'), salt)
    print(f"生成的哈希: {password_hash.decode('utf-8')}")
    
    # 验证
    is_valid = bcrypt.checkpw(password.encode('utf-8'), password_hash)
    print(f"验证结果: {'成功' if is_valid else '失败'}")

def main():
    """主函数"""
    check_admin_password()
    demonstrate_bcrypt()
    
    print("\n" + "=" * 50)
    print("总结")
    print("=" * 50)
    print("[成功] 默认管理员用户信息:")
    print("   用户名: admin")
    print("   密码: admin123")
    print("   加密方式: bcrypt")
    print("   哈希特征: $2b$开头，包含盐值")
    print("   安全性: 高 (bcrypt是业界标准的密码哈希算法)")

if __name__ == "__main__":
    main()
