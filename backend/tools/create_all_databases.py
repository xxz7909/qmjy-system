#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
创建所有校区数据库脚本
用于初始化系统时创建所有校区的数据库
"""

import sys
import argparse
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

try:
    from app.core.database import create_all_campus_databases, create_all_module_databases, create_all_databases, create_database_if_not_exists
    from app.core.config import settings, CAMPUS_CONFIGS, MODULE_CONFIGS
except ImportError as e:
    print(f"导入错误: {e}")
    print("请确保在项目根目录运行此脚本")
    sys.exit(1)

def list_campus_databases():
    """列出所有校区数据库配置"""
    print("校区数据库配置:")
    print("-" * 60)
    print(f"{'校区代码':<12} {'校区名称':<12} {'数据库名称':<15} {'描述'}")
    print("-" * 60)
    
    for campus_code, config in CAMPUS_CONFIGS.items():
        print(f"{campus_code:<12} {config['name']:<12} {config['db_name']:<15} {config['description']}")
    
    print("-" * 60)
    print(f"总计: {len(CAMPUS_CONFIGS)} 个校区")

def list_module_databases():
    """列出所有功能模块数据库配置"""
    print("功能模块数据库配置:")
    print("-" * 60)
    print(f"{'模块代码':<12} {'模块名称':<12} {'数据库名称':<15} {'描述'}")
    print("-" * 60)
    
    for module_code, config in MODULE_CONFIGS.items():
        print(f"{module_code:<12} {config['name']:<12} {config['db_name']:<15} {config['description']}")
    
    print("-" * 60)
    print(f"总计: {len(MODULE_CONFIGS)} 个功能模块")

def list_all_databases():
    """列出所有数据库配置"""
    list_campus_databases()
    print()
    list_module_databases()

def create_single_database(db_name: str):
    """创建单个数据库"""
    print(f"创建数据库: {db_name}")
    print("-" * 40)
    
    try:
        # 临时修改配置中的数据库名称
        original_db_name = settings.DB_NAME
        settings.DB_NAME = db_name
        
        # 创建数据库
        create_database_if_not_exists()
        
        # 恢复原始配置
        settings.DB_NAME = original_db_name
        
        print(f"✅ 数据库 {db_name} 创建成功")
        return True
        
    except Exception as e:
        print(f"❌ 创建数据库 {db_name} 失败: {e}")
        return False

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="创建数据库脚本")
    parser.add_argument("--all", action="store_true", help="创建所有数据库（校区+功能模块）")
    parser.add_argument("--campus", action="store_true", help="创建所有校区数据库")
    parser.add_argument("--module", action="store_true", help="创建所有功能模块数据库")
    parser.add_argument("--db-name", help="创建指定名称的数据库")
    parser.add_argument("--list", action="store_true", help="列出所有数据库配置")
    parser.add_argument("--current", action="store_true", help="创建当前配置的数据库")
    
    args = parser.parse_args()
    
    print("清美教育管理系统 - 数据库创建工具")
    print("=" * 60)
    print(f"当前配置数据库: {settings.DB_NAME}")
    print(f"数据库服务器: {settings.DB_HOST}:{settings.DB_PORT}")
    print("=" * 60)
    
    if args.list:
        # 列出配置
        list_all_databases()
        return
    
    if args.all:
        # 创建所有数据库
        print("开始创建所有数据库...")
        try:
            create_all_databases()
            print("\n[完成] 所有数据库创建完成!")
        except Exception as e:
            print(f"\n[失败] 创建失败: {e}")
            sys.exit(1)
    
    elif args.campus:
        # 创建所有校区数据库
        print("开始创建所有校区数据库...")
        try:
            create_all_campus_databases()
            print("\n[完成] 所有校区数据库创建完成!")
        except Exception as e:
            print(f"\n[失败] 创建失败: {e}")
            sys.exit(1)
    
    elif args.module:
        # 创建所有功能模块数据库
        print("开始创建所有功能模块数据库...")
        try:
            create_all_module_databases()
            print("\n[完成] 所有功能模块数据库创建完成!")
        except Exception as e:
            print(f"\n[失败] 创建失败: {e}")
            sys.exit(1)
    
    elif args.db_name:
        # 创建指定数据库
        success = create_single_database(args.db_name)
        if not success:
            sys.exit(1)
    
    elif args.current:
        # 创建当前配置的数据库
        print(f"创建当前配置的数据库: {settings.DB_NAME}")
        try:
            create_database_if_not_exists()
            print(f"[成功] 数据库 {settings.DB_NAME} 创建成功")
        except Exception as e:
            print(f"[失败] 创建失败: {e}")
            sys.exit(1)
    
    else:
        # 显示帮助
        print("请指定操作:")
        print("  --all        创建所有数据库（校区+功能模块）")
        print("  --campus     创建所有校区数据库")
        print("  --module     创建所有功能模块数据库")
        print("  --db-name    创建指定名称的数据库")
        print("  --current    创建当前配置的数据库")
        print("  --list       列出所有数据库配置")
        print("\n使用 --help 查看详细帮助")

if __name__ == "__main__":
    main()
