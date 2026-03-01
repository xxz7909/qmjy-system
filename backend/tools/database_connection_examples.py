#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据库连接示例
展示如何在代码中通过参数控制连接哪个数据库
"""

import sys
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

from app.core.database import get_database_engine, get_database_session
from app.core.config import settings, get_campus_config

def example_1_connect_by_database_name():
    """示例1: 通过数据库名称连接"""
    print("=== 示例1: 通过数据库名称连接 ===")
    
    # 连接到account数据库
    engine = get_database_engine(db_name="account")
    print(f"连接到数据库: account")
    print(f"连接URL: {engine.url}")
    
    # 连接到shengbang_db数据库
    engine = get_database_engine(db_name="shengbang_db")
    print(f"连接到数据库: shengbang_db")
    print(f"连接URL: {engine.url}")
    
    print()

def example_2_connect_by_campus_code():
    """示例2: 通过校区代码连接"""
    print("=== 示例2: 通过校区代码连接 ===")
    
    # 连接到管理中心数据库
    engine = get_database_engine(campus_code="center")
    print(f"校区代码: center")
    print(f"校区名称: {get_campus_config('center')['name']}")
    print(f"数据库名称: {get_campus_config('center')['db_name']}")
    print(f"连接URL: {engine.url}")
    
    # 连接到盛邦校区数据库
    engine = get_database_engine(campus_code="shengbang")
    print(f"校区代码: shengbang")
    print(f"校区名称: {get_campus_config('shengbang')['name']}")
    print(f"数据库名称: {get_campus_config('shengbang')['db_name']}")
    print(f"连接URL: {engine.url}")
    
    print()

def example_3_get_database_session():
    """示例3: 获取数据库会话"""
    print("=== 示例3: 获取数据库会话 ===")
    
    try:
        # 获取盛邦校区的数据库会话
        session = get_database_session(campus_code="shengbang")
        print(f"成功获取盛邦校区数据库会话")
        
        # 这里可以进行数据库操作
        # 例如: users = session.query(User).all()
        
        session.close()
        print("数据库会话已关闭")
        
    except Exception as e:
        print(f"获取数据库会话失败: {e}")
    
    print()

def example_4_dynamic_database_connection():
    """示例4: 动态数据库连接"""
    print("=== 示例4: 动态数据库连接 ===")
    
    # 校区列表
    campuses = ["center", "shengbang", "jimei", "jinmei", "shimei", "taimei", "guimei"]
    
    for campus_code in campuses:
        try:
            config = get_campus_config(campus_code)
            engine = get_database_engine(campus_code=campus_code)
            
            print(f"校区: {config['name']} ({campus_code})")
            print(f"数据库: {config['db_name']}")
            print(f"连接状态: 成功")
            print(f"URL: {engine.url}")
            print("-" * 50)
            
        except Exception as e:
            print(f"校区: {campus_code} - 连接失败: {e}")
            print("-" * 50)

def example_5_import_script_usage():
    """示例5: 在导入脚本中的使用"""
    print("=== 示例5: 在导入脚本中的使用 ===")
    
    def import_employees_to_campus(campus_code: str, employees_data: list):
        """导入员工数据到指定校区"""
        print(f"开始导入员工数据到 {get_campus_config(campus_code)['name']}")
        
        try:
            # 获取指定校区的数据库会话
            session = get_database_session(campus_code=campus_code)
            
            # 这里可以进行员工数据导入操作
            # for emp in employees_data:
            #     user = User(**emp)
            #     session.add(user)
            # session.commit()
            
            print(f"成功导入 {len(employees_data)} 名员工到 {get_campus_config(campus_code)['name']}")
            session.close()
            
        except Exception as e:
            print(f"导入失败: {e}")
    
    # 模拟员工数据
    sample_employees = [
        {"username": "test1", "real_name": "测试用户1"},
        {"username": "test2", "real_name": "测试用户2"}
    ]
    
    # 导入到不同校区
    import_employees_to_campus("center", sample_employees)
    import_employees_to_campus("shengbang", sample_employees)

def main():
    """主函数"""
    print("数据库连接参数化示例")
    print("=" * 60)
    
    # 显示当前默认配置
    print(f"默认数据库: {settings.DB_NAME}")
    print(f"默认校区: {settings.CAMPUS_NAME}")
    print("=" * 60)
    
    # 运行示例
    example_1_connect_by_database_name()
    example_2_connect_by_campus_code()
    example_3_get_database_session()
    example_4_dynamic_database_connection()
    example_5_import_script_usage()
    
    print("=" * 60)
    print("示例完成!")

if __name__ == "__main__":
    main()
