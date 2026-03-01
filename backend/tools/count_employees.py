#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
统计各校区员工数量
"""

import sys
from pathlib import Path

# 添加tools路径到sys.path
tools_path = Path(__file__).parent
sys.path.insert(0, str(tools_path))

try:
    # 导入各个校区的员工数据
    from import_center_employees import EMPLOYEES_DATA as center_employees
    from import_shengbang_employees import SHENGBANG_EMPLOYEES as shengbang_employees  
    from import_jimei_employees import JIMEI_EMPLOYEES as jimei_employees
    from import_jinmei_employees import JINMEI_EMPLOYEES as jinmei_employees
    from import_shimei_employees import SHIMEI_EMPLOYEES as shimei_employees
    from import_yuanmei_employees import YUANMEI_EMPLOYEES as yuanmei_employees
    from import_taimei_employees import TAIMEI_EMPLOYEES as taimei_employees
    from import_guimei_employees import GUIMEI_EMPLOYEES as guimei_employees
except ImportError as e:
    print(f"导入错误: {e}")
    sys.exit(1)

def count_employees():
    """统计各校区员工数量"""
    print("各校区员工数量统计:")
    print("=" * 50)
    
    campus_data = [
        ("管理中心", center_employees),
        ("盛邦校区", shengbang_employees),
        ("冀美校区", jimei_employees),
        ("晋美校区", jinmei_employees),
        ("石美校区", shimei_employees),
        ("原美校区", yuanmei_employees),
        ("太美校区", taimei_employees),
        ("桂美校区", guimei_employees)
    ]
    
    total = 0
    for campus_name, employees in campus_data:
        count = len(employees)
        print(f"{campus_name}: {count} 人")
        total += count
    
    print("=" * 50)
    print(f"总计: {total} 人")
    
    return total

if __name__ == "__main__":
    count_employees()
