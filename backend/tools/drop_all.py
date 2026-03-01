#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
删除所有校区数据库脚本
用于清理所有校区的数据库
"""

import sys
import argparse
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

try:
    from app.core.database import engine
    from app.core.config import settings, CAMPUS_CONFIGS
    from sqlalchemy import text
except ImportError as e:
    print(f"导入错误: {e}")
    print("请确保在项目根目录运行此脚本")
    sys.exit(1)

def list_all_databases():
    """列出所有数据库"""
    try:
        # 连接到MySQL服务器（不指定数据库）
        from sqlalchemy import create_engine
        server_engine = create_engine(
            f"mysql+pymysql://{settings.DB_USER}:{settings.DB_PASSWORD}"
            f"@{settings.DB_HOST}:{settings.DB_PORT}/"
        )
        
        with server_engine.connect() as conn:
            # 查询所有数据库
            result = conn.execute(text("SHOW DATABASES"))
            databases = [row[0] for row in result.fetchall()]
            
            # 过滤掉系统数据库
            system_dbs = {'information_schema', 'mysql', 'performance_schema', 'sys'}
            user_dbs = [db for db in databases if db not in system_dbs]
            
            return user_dbs
            
    except Exception as e:
        print(f"查询数据库列表失败: {e}")
        return []

def drop_database(db_name):
    """删除指定数据库"""
    try:
        # 连接到MySQL服务器（不指定数据库）
        from sqlalchemy import create_engine
        server_engine = create_engine(
            f"mysql+pymysql://{settings.DB_USER}:{settings.DB_PASSWORD}"
            f"@{settings.DB_HOST}:{settings.DB_PORT}/"
        )
        
        with server_engine.connect() as conn:
            # 删除数据库
            conn.execute(text(f"DROP DATABASE IF EXISTS `{db_name}`"))
            conn.commit()
            print(f"[成功] 成功删除数据库: {db_name}")
            return True
            
    except Exception as e:
        print(f"[失败] 删除数据库 {db_name} 失败: {e}")
        return False

def drop_all_campus_databases():
    """删除所有校区数据库"""
    print("开始删除所有校区数据库...")
    print("=" * 60)
    
    success_count = 0
    total_count = len(CAMPUS_CONFIGS)
    
    for campus_code, config in CAMPUS_CONFIGS.items():
        db_name = config["db_name"]
        campus_name = config["name"]
        
        print(f"[{success_count + 1}/{total_count}] 删除 {campus_name} 数据库 ({db_name})...")
        
        if drop_database(db_name):
            success_count += 1
        else:
            print(f"[警告] {campus_name} 数据库删除失败")
    
    print("=" * 60)
    print(f"校区数据库删除完成: {success_count}/{total_count} 个成功")
    return success_count == total_count

def drop_all_user_databases():
    """删除所有用户数据库（包括校区数据库和其他数据库）"""
    print("开始删除所有用户数据库...")
    print("=" * 60)
    
    # 获取所有数据库列表
    all_dbs = list_all_databases()
    
    if not all_dbs:
        print("没有找到用户数据库")
        return True
    
    print(f"发现 {len(all_dbs)} 个用户数据库:")
    for db in all_dbs:
        print(f"  - {db}")
    
    # 确认删除
    confirm = input("\n确认删除所有数据库吗？(输入 'YES' 或 'yes' 确认): ")
    if confirm.upper() != 'YES':
        print("操作已取消")
        return False
    
    success_count = 0
    total_count = len(all_dbs)
    
    for i, db_name in enumerate(all_dbs, 1):
        print(f"\n[{i}/{total_count}] 删除数据库: {db_name}")
        
        if drop_database(db_name):
            success_count += 1
        else:
            print(f"[警告] 数据库 {db_name} 删除失败")
    
    print("=" * 60)
    print(f"所有数据库删除完成: {success_count}/{total_count} 个成功")
    return success_count == total_count

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="删除数据库脚本")
    parser.add_argument("--campus", action="store_true", help="只删除校区数据库")
    parser.add_argument("--all", action="store_true", help="删除所有用户数据库")
    parser.add_argument("--list", action="store_true", help="列出所有数据库")
    parser.add_argument("--db-name", help="删除指定名称的数据库")
    
    args = parser.parse_args()
    
    print("清美教育管理系统 - 数据库删除工具")
    print("=" * 60)
    print(f"当前配置数据库: {settings.DB_NAME}")
    print(f"数据库服务器: {settings.DB_HOST}:{settings.DB_PORT}")
    print("=" * 60)
    
    if args.list:
        # 列出所有数据库
        all_dbs = list_all_databases()
        if all_dbs:
            print("所有用户数据库:")
            for db in all_dbs:
                print(f"  - {db}")
        else:
            print("没有找到用户数据库")
        return
    
    if args.campus:
        # 删除校区数据库
        success = drop_all_campus_databases()
        if success:
            print("\n[完成] 所有校区数据库删除完成!")
        else:
            print("\n[警告] 部分校区数据库删除失败")
            sys.exit(1)
    
    elif args.all:
        # 删除所有用户数据库
        success = drop_all_user_databases()
        if success:
            print("\n[完成] 所有用户数据库删除完成!")
        else:
            print("\n[警告] 部分数据库删除失败")
            sys.exit(1)
    
    elif args.db_name:
        # 删除指定数据库
        print(f"删除数据库: {args.db_name}")
        success = drop_database(args.db_name)
        if success:
            print(f"[成功] 数据库 {args.db_name} 删除成功")
        else:
            print(f"[失败] 数据库 {args.db_name} 删除失败")
            sys.exit(1)
    
    else:
        # 显示帮助
        print("请指定操作:")
        print("  --campus     删除所有校区数据库")
        print("  --all        删除所有用户数据库（需要确认）")
        print("  --db-name    删除指定名称的数据库")
        print("  --list       列出所有数据库")
        print("\n使用 --help 查看详细帮助")

if __name__ == "__main__":
    main()
