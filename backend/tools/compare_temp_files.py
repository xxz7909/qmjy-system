#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
比较temp目录下两个文件的不同
"""

import os
from pathlib import Path

def compare_files():
    """比较两个文件的不同"""
    print("=" * 60)
    print("比较temp目录下两个文件的不同")
    print("=" * 60)
    
    # 文件路径
    file1_path = "backend/temp/excel_account.txt"
    file2_path = "backend/temp/数据库account.txt"
    
    # 检查文件是否存在
    if not os.path.exists(file1_path):
        print(f"错误：文件 {file1_path} 不存在！")
        return
    
    if not os.path.exists(file2_path):
        print(f"错误：文件 {file2_path} 不存在！")
        return
    
    print(f"文件1: {file1_path}")
    print(f"文件2: {file2_path}")
    print()
    
    # 读取文件内容
    try:
        with open(file1_path, 'r', encoding='utf-8') as f:
            content1 = [line.strip() for line in f.readlines()]
        
        with open(file2_path, 'r', encoding='utf-8') as f:
            content2 = [line.strip() for line in f.readlines()]
    except Exception as e:
        print(f"读取文件时出错: {e}")
        return
    
    # 文件信息
    print("文件信息对比：")
    print(f"文件1行数: {len(content1)}")
    print(f"文件2行数: {len(content2)}")
    print()
    
    # 转换为集合进行比较
    set1 = set(content1)
    set2 = set(content2)
    
    # 计算差异
    only_in_file1 = set1 - set2
    only_in_file2 = set2 - set1
    common = set1 & set2
    
    print("比较结果统计：")
    print(f"仅在文件1中存在: {len(only_in_file1)} 行")
    print(f"仅在文件2中存在: {len(only_in_file2)} 行")
    print(f"两文件共有: {len(common)} 行")
    print()
    
    # 显示详细差异
    if only_in_file1 or only_in_file2:
        print("详细差异内容：")
        print("-" * 60)
        
        if only_in_file1:
            print("仅在文件1中存在的内容：")
            for item in sorted(only_in_file1):
                print(f"  - {item}")
            print()
        
        if only_in_file2:
            print("仅在文件2中存在的内容：")
            for item in sorted(only_in_file2):
                print(f"  + {item}")
            print()
    else:
        print("两个文件内容完全相同！")
    
    # 生成报告文件
    report_file = "backend/temp/file_comparison_report.txt"
    try:
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write("文件比较报告\n")
            f.write("=" * 60 + "\n\n")
            f.write(f"文件1: {file1_path}\n")
            f.write(f"文件2: {file2_path}\n\n")
            f.write("文件信息：\n")
            f.write(f"- 文件1行数: {len(content1)}\n")
            f.write(f"- 文件2行数: {len(content2)}\n\n")
            f.write("比较结果：\n")
            f.write(f"- 仅在文件1中存在: {len(only_in_file1)} 行\n")
            f.write(f"- 仅在文件2中存在: {len(only_in_file2)} 行\n")
            f.write(f"- 两文件共有: {len(common)} 行\n\n")
            
            if only_in_file1:
                f.write("仅在文件1中存在的内容：\n")
                for item in sorted(only_in_file1):
                    f.write(f"  - {item}\n")
                f.write("\n")
            
            if only_in_file2:
                f.write("仅在文件2中存在的内容：\n")
                for item in sorted(only_in_file2):
                    f.write(f"  + {item}\n")
                f.write("\n")
        
        print(f"详细报告已保存到: {report_file}")
    except Exception as e:
        print(f"保存报告文件时出错: {e}")
    
    print("=" * 60)
    print("比较完成！")
    print("=" * 60)

if __name__ == "__main__":
    compare_files()
