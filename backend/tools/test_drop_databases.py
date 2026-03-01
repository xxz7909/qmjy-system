#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试数据库删除功能
"""

import sys
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

try:
    from app.core.database import engine
    from app.core.config import settings, CAMPUS_CONFIGS, MODULE_CONFIGS
    from sqlalchemy import text, create_engine
except ImportError as e:
    print(f"导入错误: {e}")
    print("请确保在项目根目录运行此脚本")
    sys.exit(1)

def test_drop_database(db_name):
    """测试删除指定数据库"""
    try:
        # 连接到MySQL服务器（不指定数据库）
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

def test_drop_all_campus_databases():
    """测试删除所有校区数据库"""
    print("测试删除所有校区数据库...")
    print("=" * 60)
    
    success_count = 0
    total_count = len(CAMPUS_CONFIGS)
    
    for campus_code, config in CAMPUS_CONFIGS.items():
        db_name = config["db_name"]
        campus_name = config["name"]
        
        print(f"[{success_count + 1}/{total_count}] 删除 {campus_name} 数据库 ({db_name})...")
        
        if test_drop_database(db_name):
            success_count += 1
        else:
            print(f"[警告] {campus_name} 数据库删除失败")
    
    print("=" * 60)
    print(f"校区数据库删除完成: {success_count}/{total_count} 个成功")
    return success_count == total_count

def test_drop_all_module_databases():
    """测试删除所有功能模块数据库"""
    print("测试删除所有功能模块数据库...")
    print("=" * 60)
    
    success_count = 0
    total_count = len(MODULE_CONFIGS)
    
    for module_code, config in MODULE_CONFIGS.items():
        db_name = config["db_name"]
        module_name = config["name"]
        
        print(f"[{success_count + 1}/{total_count}] 删除 {module_name} 数据库 ({db_name})...")
        
        if test_drop_database(db_name):
            success_count += 1
        else:
            print(f"[警告] {module_name} 数据库删除失败")
    
    print("=" * 60)
    print(f"功能模块数据库删除完成: {success_count}/{total_count} 个成功")
    return success_count == total_count

def main():
    """主函数"""
    print("清美教育管理系统 - 数据库删除测试")
    print("=" * 60)
    print(f"当前配置数据库: {settings.DB_NAME}")
    print(f"数据库服务器: {settings.DB_HOST}:{settings.DB_PORT}")
    print("=" * 60)
    
    # 测试删除校区数据库
    campus_success = test_drop_all_campus_databases()
    
    # 测试删除功能模块数据库
    module_success = test_drop_all_module_databases()
    
    print("=" * 60)
    if campus_success and module_success:
        print("[完成] 所有数据库删除测试成功!")
    else:
        print("[警告] 部分数据库删除测试失败")
        sys.exit(1)

if __name__ == "__main__":
    main()
