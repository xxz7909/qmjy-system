#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试bcrypt加密功能
验证密码加密和验证是否正常工作
"""

import sys
import os
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

try:
    from app.core.security import SecurityManager
    import bcrypt
except ImportError as e:
    print(f"导入错误: {e}")
    print("请确保在项目根目录运行此脚本")
    sys.exit(1)

def test_bcrypt_basic():
    """测试bcrypt基本功能"""
    print("测试bcrypt基本功能")
    print("=" * 40)
    
    test_passwords = [
        "admin123456",
        "jinyuelian123456",
        "lijinlei123456",
        "password123",
        "test@123",
        "强密码123!@#"
    ]
    
    for password in test_passwords:
        print(f"\n测试密码: {password}")
        
        # 生成哈希
        hashed = SecurityManager.get_password_hash(password)
        print(f"bcrypt哈希: {hashed}")
        print(f"哈希长度: {len(hashed)} 字符")
        print(f"哈希前缀: {hashed[:7]}")  # bcrypt哈希通常以$2b$开头
        
        # 验证正确密码
        is_valid = SecurityManager.verify_password(password, hashed)
        print(f"正确密码验证: {'✅ 通过' if is_valid else '❌ 失败'}")
        
        # 验证错误密码
        wrong_password = password + "wrong"
        is_invalid = SecurityManager.verify_password(wrong_password, hashed)
        print(f"错误密码验证: {'✅ 正确拒绝' if not is_invalid else '❌ 错误通过'}")
        
        if not (is_valid and not is_invalid):
            print("❌ 测试失败!")
            return False
    
    print("\n✅ 所有基本功能测试通过!")
    return True

def test_bcrypt_consistency():
    """测试bcrypt一致性"""
    print("\n测试bcrypt一致性")
    print("=" * 40)
    
    password = "test123456"
    
    # 生成多个哈希
    hashes = []
    for i in range(5):
        hashed = SecurityManager.get_password_hash(password)
        hashes.append(hashed)
        print(f"哈希 {i+1}: {hashed}")
    
    # 检查所有哈希都不同（因为盐值不同）
    unique_hashes = set(hashes)
    if len(unique_hashes) == len(hashes):
        print("✅ 每次生成的哈希都不同（盐值随机化正常）")
    else:
        print("❌ 生成的哈希有重复（盐值随机化异常）")
        return False
    
    # 验证所有哈希都能正确验证原密码
    for i, hashed in enumerate(hashes):
        is_valid = SecurityManager.verify_password(password, hashed)
        if not is_valid:
            print(f"❌ 哈希 {i+1} 验证失败")
            return False
    
    print("✅ 所有哈希都能正确验证原密码")
    return True

def test_bcrypt_performance():
    """测试bcrypt性能"""
    print("\n测试bcrypt性能")
    print("=" * 40)
    
    import time
    
    password = "performance_test123456"
    
    # 测试哈希生成时间
    start_time = time.time()
    hashed = SecurityManager.get_password_hash(password)
    hash_time = time.time() - start_time
    
    print(f"哈希生成时间: {hash_time:.4f} 秒")
    
    # 测试验证时间
    start_time = time.time()
    is_valid = SecurityManager.verify_password(password, hashed)
    verify_time = time.time() - start_time
    
    print(f"密码验证时间: {verify_time:.4f} 秒")
    
    if is_valid:
        print("✅ 性能测试通过")
        return True
    else:
        print("❌ 性能测试失败")
        return False

def test_bcrypt_edge_cases():
    """测试bcrypt边界情况"""
    print("\n测试bcrypt边界情况")
    print("=" * 40)
    
    edge_cases = [
        "",  # 空密码
        "a",  # 单字符
        "1234567890" * 10,  # 长密码
        "特殊字符!@#$%^&*()",
        "中文密码123",
        "  空格密码  ",
    ]
    
    for password in edge_cases:
        print(f"\n测试边界情况: '{password}' (长度: {len(password)})")
        
        try:
            # 生成哈希
            hashed = SecurityManager.get_password_hash(password)
            print(f"哈希生成: ✅ 成功")
            
            # 验证密码
            is_valid = SecurityManager.verify_password(password, hashed)
            print(f"密码验证: {'✅ 通过' if is_valid else '❌ 失败'}")
            
        except Exception as e:
            print(f"❌ 处理失败: {e}")
            return False
    
    print("\n✅ 所有边界情况测试通过!")
    return True

def test_bcrypt_vs_other_methods():
    """测试bcrypt与其他方法的区别"""
    print("\n测试bcrypt与其他方法的区别")
    print("=" * 40)
    
    password = "comparison_test123"
    
    # bcrypt哈希
    bcrypt_hash = SecurityManager.get_password_hash(password)
    print(f"bcrypt哈希: {bcrypt_hash}")
    print(f"bcrypt长度: {len(bcrypt_hash)} 字符")
    
    # 简单的MD5哈希（仅用于对比，不推荐用于生产）
    import hashlib
    md5_hash = hashlib.md5(password.encode()).hexdigest()
    print(f"MD5哈希: {md5_hash}")
    print(f"MD5长度: {len(md5_hash)} 字符")
    
    # 验证bcrypt安全性
    bcrypt_valid = SecurityManager.verify_password(password, bcrypt_hash)
    print(f"bcrypt验证: {'✅ 通过' if bcrypt_valid else '❌ 失败'}")
    
    # 尝试用MD5验证bcrypt（应该失败）
    try:
        md5_valid = SecurityManager.verify_password(password, md5_hash)
        print(f"MD5验证bcrypt: {'❌ 错误通过' if md5_valid else '✅ 正确拒绝'}")
    except:
        print("MD5验证bcrypt: ✅ 正确拒绝（异常）")
    
    return bcrypt_valid

def test_employee_passwords():
    """测试员工密码格式"""
    print("\n测试员工密码格式")
    print("=" * 40)
    
    # 模拟员工密码
    employee_passwords = [
        "jinyuelian123456",  # 靳月莲
        "lijinlei123456",    # 李金雷
        "zhangshaobo123456", # 张少波
        "yanmenglei123456",  # 闫梦雷
        "lijun123456",       # 李军
    ]
    
    for password in employee_passwords:
        print(f"\n测试员工密码: {password}")
        
        # 生成哈希
        hashed = SecurityManager.get_password_hash(password)
        print(f"哈希: {hashed[:20]}...")
        
        # 验证密码
        is_valid = SecurityManager.verify_password(password, hashed)
        print(f"验证: {'✅ 通过' if is_valid else '❌ 失败'}")
        
        if not is_valid:
            return False
    
    print("\n✅ 所有员工密码格式测试通过!")
    return True

def main():
    """主测试函数"""
    print("bcrypt加密功能测试")
    print("=" * 50)
    print("确保所有密码都使用bcrypt加密方式")
    print("=" * 50)
    
    tests = [
        ("基本功能测试", test_bcrypt_basic),
        ("一致性测试", test_bcrypt_consistency),
        ("性能测试", test_bcrypt_performance),
        ("边界情况测试", test_bcrypt_edge_cases),
        ("方法对比测试", test_bcrypt_vs_other_methods),
        ("员工密码测试", test_employee_passwords),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        try:
            if test_func():
                passed += 1
                print(f"✅ {test_name} 通过")
            else:
                print(f"❌ {test_name} 失败")
        except Exception as e:
            print(f"❌ {test_name} 异常: {e}")
    
    print("\n" + "="*50)
    print(f"测试结果: {passed}/{total} 通过")
    
    if passed == total:
        print("🎉 所有测试通过! bcrypt加密功能正常")
        return True
    else:
        print("⚠️ 部分测试失败，请检查bcrypt配置")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
