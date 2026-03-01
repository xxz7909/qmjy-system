#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
验证生成的bcrypt哈希值是否正确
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

def verify_hashes():
    """验证生成的哈希值"""
    print("验证生成的bcrypt哈希值")
    print("=" * 50)
    
    # 从SQL文件中提取的哈希值
    test_cases = [
        {
            "username": "xuening",
            "password": "xuening123456",
            "hash": "$2b$12$K7cc0RTWtWLJmBFrnByGd.GpXDql8APgR2AY1wkfBWeScL66wrX3i",
            "real_name": "薛宁"
        },
        {
            "username": "liuhuakang", 
            "password": "liuhuakang123456",
            "hash": "$2b$12$OjNdlTuIBynFrY6go1ek5eGIbBhVl2zPraRZ/Qs8yCRfSA.iKGyEm",
            "real_name": "刘华康"
        },
        {
            "username": "fengyue",
            "password": "fengyue123456", 
            "hash": "$2b$12$t61HnCQChDBfbiTGuXN5FeaEFPPEtyLoAgSz3h/7Z8JTo5IdR0meu",
            "real_name": "冯月"
        }
    ]
    
    all_valid = True
    
    for case in test_cases:
        print(f"验证 {case['real_name']} ({case['username']}):")
        print(f"  密码: {case['password']}")
        print(f"  哈希: {case['hash']}")
        
        # 验证密码
        is_valid = SecurityManager.verify_password(case['password'], case['hash'])
        print(f"  验证结果: {'通过' if is_valid else '失败'}")
        
        if not is_valid:
            all_valid = False
        
        # 测试错误密码
        wrong_password = case['password'] + "wrong"
        is_invalid = SecurityManager.verify_password(wrong_password, case['hash'])
        print(f"  错误密码测试: {'正确拒绝' if not is_invalid else '错误通过'}")
        
        if is_invalid:
            all_valid = False
        
        print("-" * 50)
    
    print(f"总体验证结果: {'所有哈希值都正确' if all_valid else '存在错误的哈希值'}")
    
    # 生成新的哈希值进行对比
    print("\n生成新的哈希值进行对比:")
    print("-" * 50)
    
    for case in test_cases:
        new_hash = SecurityManager.get_password_hash(case['password'])
        print(f"{case['real_name']} 新哈希: {new_hash}")
        print(f"  与SQL中的哈希相同: {'是' if new_hash == case['hash'] else '否'}")
        print(f"  新哈希验证: {'通过' if SecurityManager.verify_password(case['password'], new_hash) else '失败'}")
        print("-" * 30)

if __name__ == "__main__":
    verify_hashes()
