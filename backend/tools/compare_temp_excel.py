#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
比较temp.txt和excel_account.txt的差异
"""

def compare_files():
    """比较两个文件的差异"""
    print("=" * 60)
    print("比较temp.txt和excel_account.txt的差异")
    print("=" * 60)
    
    # 读取文件1: temp.txt
    try:
        with open("backend/temp/temp.txt", "r", encoding="utf-8") as f:
            temp_lines = [line.strip() for line in f.readlines() if line.strip()]
    except Exception as e:
        print(f"读取temp.txt失败: {e}")
        return
    
    # 读取文件2: excel_account.txt
    try:
        with open("backend/temp/excel_account.txt", "r", encoding="utf-8") as f:
            excel_lines = [line.strip() for line in f.readlines() if line.strip()]
    except Exception as e:
        print(f"读取excel_account.txt失败: {e}")
        return
    
    print(f"文件信息对比:")
    print(f"temp.txt行数: {len(temp_lines)}")
    print(f"excel_account.txt行数: {len(excel_lines)}")
    print()
    
    # 转换为集合进行比较
    temp_set = set(temp_lines)
    excel_set = set(excel_lines)
    
    # 找出差异
    only_in_temp = temp_set - excel_set
    only_in_excel = excel_set - temp_set
    common = temp_set & excel_set
    
    print("比较结果统计:")
    print(f"仅在temp.txt中存在: {len(only_in_temp)} 个")
    print(f"仅在excel_account.txt中存在: {len(only_in_excel)} 个")
    print(f"两个文件共有: {len(common)} 个")
    print()
    
    # 详细差异分析
    print("详细差异分析:")
    print("-" * 60)
    
    if only_in_temp:
        print("仅在temp.txt中存在的姓名:")
        for name in sorted(only_in_temp):
            print(f"  - {name}")
        print()
    
    if only_in_excel:
        print("仅在excel_account.txt中存在的姓名:")
        for name in sorted(only_in_excel):
            print(f"  + {name}")
        print()
    
    # 位置差异分析
    print("位置差异分析:")
    print("-" * 60)
    
    # 找出位置不同的姓名
    position_diffs = []
    for i, (temp_name, excel_name) in enumerate(zip(temp_lines, excel_lines)):
        if temp_name != excel_name:
            position_diffs.append((i+1, temp_name, excel_name))
    
    if position_diffs:
        print(f"发现 {len(position_diffs)} 个位置差异:")
        for pos, temp_name, excel_name in position_diffs[:10]:  # 只显示前10个
            print(f"  位置{pos}: temp.txt='{temp_name}' vs excel_account.txt='{excel_name}'")
        if len(position_diffs) > 10:
            print(f"  ... 还有 {len(position_diffs) - 10} 个差异")
    else:
        print("没有发现位置差异")
    
    print()
    print("=" * 60)
    print("比较完成")
    print("=" * 60)

if __name__ == "__main__":
    compare_files()
