#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试正确密码验证脚本
使用正确的密码来验证bcrypt哈希值是否能通过验证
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

def test_correct_password_verification():
    """测试正确密码验证"""
    print("测试正确密码验证")
    print("=" * 60)
    print("使用正确的密码来验证bcrypt哈希值")
    print("=" * 60)
    
    # 从SQL文件中提取的真实哈希值和对应的正确密码
    test_cases = [
        {
            "username": "xuening",
            "correct_password": "xuening123456",
            "hash": "$2b$12$K7cc0RTWtWLJmBFrnByGd.GpXDql8APgR2AY1wkfBWeScL66wrX3i",
            "real_name": "薛宁"
        },
        {
            "username": "liuhuakang", 
            "correct_password": "liuhuakang123456",
            "hash": "$2b$12$OjNdlTuIBynFrY6go1ek5eGIbBhVl2zPraRZ/Qs8yCRfSA.iKGyEm",
            "real_name": "刘华康"
        },
        {
            "username": "fengyue",
            "correct_password": "fengyue123456", 
            "hash": "$2b$12$t61HnCQChDBfbiTGuXN5FeaEFPPEtyLoAgSz3h/7Z8JTo5IdR0meu",
            "real_name": "冯月"
        },
        {
            "username": "jiaruimin",
            "correct_password": "jiaruimin123456",
            "hash": "$2b$12$07xMOqH56Ocz5lFixBi9Ie9tQuIlwpwdPLKcmYrTm8vY9/VSbW1ce",
            "real_name": "贾瑞敏"
        },
        {
            "username": "cuifan",
            "correct_password": "cuifan123456",
            "hash": "$2b$12$jT16332mlBzC/AvE50QCBeB8BUkm5O/bpSQgfhgC8EbEuiSQR2f8C",
            "real_name": "崔帆"
        }
    ]
    
    success_count = 0
    total_count = len(test_cases)
    
    print(f"测试 {total_count} 个用户的正确密码验证:")
    print("-" * 60)
    
    for i, case in enumerate(test_cases, 1):
        print(f"[{i:2d}/{total_count}] 测试用户: {case['real_name']} ({case['username']})")
        print(f"    正确密码: {case['correct_password']}")
        print(f"    哈希值: {case['hash']}")
        
        # 使用正确密码验证
        try:
            is_valid = SecurityManager.verify_password(case['correct_password'], case['hash'])
            
            if is_valid:
                print(f"    验证结果: 通过 - 正确密码验证成功!")
                success_count += 1
            else:
                print(f"    验证结果: 失败 - 正确密码验证失败!")
                
        except Exception as e:
            print(f"    验证结果: 错误 - {e}")
        
        print("-" * 60)
    
    # 总结
    print(f"\n验证总结:")
    print(f"总用户数: {total_count}")
    print(f"验证成功: {success_count}")
    print(f"验证失败: {total_count - success_count}")
    print(f"成功率: {(success_count/total_count)*100:.1f}%")
    
    if success_count == total_count:
        print(f"\n所有用户的正确密码都能通过验证!")
        print(f"bcrypt哈希值完全正确，可以正常使用!")
    else:
        print(f"\n有 {total_count - success_count} 个用户的密码验证失败!")
        print(f"需要检查哈希值或密码生成逻辑!")
    
    return success_count == total_count

def test_wrong_password_rejection():
    """测试错误密码被正确拒绝"""
    print(f"\n\n测试错误密码被正确拒绝")
    print("=" * 60)
    
    # 测试一个用户的错误密码
    test_case = {
        "username": "xuening",
        "correct_password": "xuening123456",
        "wrong_passwords": [
            "xuening12345",      # 少一位
            "xuening1234567",    # 多一位
            "xuening123457",     # 错一位
            "admin123456",       # 完全错误
            "password",          # 简单密码
            ""                   # 空密码
        ],
        "hash": "$2b$12$K7cc0RTWtWLJmBFrnByGd.GpXDql8APgR2AY1wkfBWeScL66wrX3i",
        "real_name": "薛宁"
    }
    
    print(f"测试用户: {test_case['real_name']} ({test_case['username']})")
    print(f"正确密码: {test_case['correct_password']}")
    print(f"哈希值: {test_case['hash']}")
    print("-" * 60)
    
    rejection_count = 0
    total_wrong = len(test_case['wrong_passwords'])
    
    for i, wrong_password in enumerate(test_case['wrong_passwords'], 1):
        print(f"[{i:2d}/{total_wrong}] 测试错误密码: '{wrong_password}'")
        
        try:
            is_valid = SecurityManager.verify_password(wrong_password, test_case['hash'])
            
            if not is_valid:
                print(f"    结果: 正确拒绝 - 错误密码被拒绝!")
                rejection_count += 1
            else:
                print(f"    结果: 错误通过 - 错误密码被错误接受!")
                
        except Exception as e:
            print(f"    结果: 验证错误 - {e}")
        
        print("-" * 30)
    
    print(f"\n错误密码拒绝测试总结:")
    print(f"测试错误密码数: {total_wrong}")
    print(f"正确拒绝数: {rejection_count}")
    print(f"错误通过数: {total_wrong - rejection_count}")
    print(f"拒绝率: {(rejection_count/total_wrong)*100:.1f}%")
    
    if rejection_count == total_wrong:
        print(f"\n所有错误密码都被正确拒绝!")
        print(f"安全验证完全正确!")
    else:
        print(f"\n有 {total_wrong - rejection_count} 个错误密码被错误接受!")
        print(f"存在安全漏洞!")
    
    return rejection_count == total_wrong

def main():
    """主函数"""
    print("bcrypt密码验证测试工具")
    print("=" * 60)
    print("测试目标: 验证正确密码能否通过bcrypt哈希验证")
    print("=" * 60)
    
    # 测试正确密码验证
    correct_password_test = test_correct_password_verification()
    
    # 测试错误密码拒绝
    wrong_password_test = test_wrong_password_rejection()
    
    # 最终结论
    print(f"\n\n最终测试结论:")
    print("=" * 60)
    
    if correct_password_test and wrong_password_test:
        print("所有测试都通过!")
        print("bcrypt哈希值完全正确，系统安全可靠!")
        print("正确密码可以正常验证通过!")
        print("错误密码被正确拒绝!")
        print("\n结论: 可以放心使用这些bcrypt哈希值!")
    else:
        print("部分测试失败!")
        if not correct_password_test:
            print("正确密码验证失败!")
        if not wrong_password_test:
            print("错误密码拒绝测试失败!")
        print("\n结论: 需要检查bcrypt哈希值或验证逻辑!")

if __name__ == "__main__":
    main()
