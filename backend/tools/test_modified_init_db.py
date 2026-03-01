#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试修改后的init_db()函数
"""

import sys
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

try:
    from app.core.database import init_db
except ImportError as e:
    print(f"导入错误: {e}")
    print("请确保在项目根目录运行此脚本")
    sys.exit(1)

def test_init_db():
    """测试修改后的init_db函数"""
    print("测试修改后的init_db()函数")
    print("=" * 60)
    
    try:
        # 执行数据库初始化
        success = init_db()
        
        if success:
            print("\n[成功] init_db() 函数执行成功！")
            print("所有任务都已完成：")
            print("1. [成功] 创建account数据库")
            print("2. [成功] 创建users表")
            print("3. [成功] 导入users表的全部数据")
            print("4. [成功] 创建市场数据库")
            print("5. [成功] 创建投放明细表")
        else:
            print("\n[失败] init_db() 函数执行失败！")
            print("请检查错误信息并修复问题")
            
    except Exception as e:
        print(f"\n[异常] 执行init_db()时发生异常: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_init_db()
