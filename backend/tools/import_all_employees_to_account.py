#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
清美教育所有校区员工数据导入到Account数据库
通过执行各个校区的独立导入脚本来完成数据导入
"""

import subprocess
import sys
from pathlib import Path

def run_import_script(script_name, campus_name):
    """运行指定的导入脚本"""
    print(f"开始执行 {campus_name} 员工数据导入...")
    print("-" * 50)
    
    try:
        # 构建脚本路径
        script_path = Path(__file__).parent / script_name
        
        # 执行Python脚本
        result = subprocess.run([
            sys.executable, str(script_path)
        ], capture_output=True, text=True, encoding='gbk', errors='ignore')
        
        if result.returncode == 0:
            print(f"[成功] {campus_name} 导入成功")
            if result.stdout and result.stdout.strip():
                print("输出信息:")
                print(result.stdout)
            else:
                print("(无输出信息)")
        else:
            print(f"[失败] {campus_name} 导入失败")
            print(f"错误代码: {result.returncode}")
            if result.stderr and result.stderr.strip():
                print(f"错误信息: {result.stderr}")
            if result.stdout and result.stdout.strip():
                print(f"输出信息: {result.stdout}")
            
        return result.returncode == 0
        
    except Exception as e:
        print(f"[错误] 执行 {script_name} 时发生错误: {e}")
        return False

def main():
    """主函数"""
    print("清美教育所有校区员工数据导入到Account数据库")
    print("通过执行各校区独立导入脚本完成数据导入")
    print("=" * 60)
    
    # 定义要执行的脚本列表
    import_scripts = [
        ("import_center_employees.py", "管理中心"),
        ("import_shengbang_employees.py", "盛邦校区"),
        ("import_jimei_employees.py", "冀美校区"),
        ("import_jinmei_employees.py", "晋美校区"),
        ("import_shimei_employees.py", "石美校区"),
        ("import_taimei_employees.py", "太美校区"),
        ("import_guimei_employees.py", "桂美校区"),
    ]
    
    success_count = 0
    total_count = len(import_scripts)
    
    # 依次执行各个导入脚本
    for script_name, campus_name in import_scripts:
        print(f"\n[{success_count + 1}/{total_count}] 执行 {campus_name} 导入脚本")
        
        if run_import_script(script_name, campus_name):
            success_count += 1
        else:
            print(f"⚠️  {campus_name} 导入失败，继续执行下一个...")
        
        print("-" * 50)
    
    # 显示最终结果
    print("\n" + "=" * 60)
    print(f"所有校区导入完成!")
    print(f"成功: {success_count}/{total_count} 个校区")
    print(f"失败: {total_count - success_count}/{total_count} 个校区")
    
    if success_count == total_count:
        print("[完成] 所有校区员工数据已成功导入到Account数据库!")
    else:
        print("[警告] 部分校区导入失败，请检查错误信息")

if __name__ == "__main__":
    main()