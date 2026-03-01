#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试修复后的员工数据导入功能
"""

import sys
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

try:
    from app.core.database import import_all_campus_employees
except ImportError as e:
    print(f"导入错误: {e}")
    print("请确保在项目根目录运行此脚本")
    sys.exit(1)

def test_import():
    """测试导入功能"""
    print("测试修复后的员工数据导入功能")
    print("=" * 60)
    
    # 执行导入
    success = import_all_campus_employees()
    
    if success:
        print("\n[成功] 所有校区员工数据导入完成!")
    else:
        print("\n[失败] 部分校区员工数据导入失败")

if __name__ == "__main__":
    test_import()
