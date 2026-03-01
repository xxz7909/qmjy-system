#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
验证数据库结构是否正确
"""

import sys
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

try:
    from app.core.database import engine, AccountBase, MarketBase
    from sqlalchemy import inspect
except ImportError as e:
    print(f"导入错误: {e}")
    sys.exit(1)

def verify_database_structure():
    """验证数据库结构"""
    print("=" * 60)
    print("验证数据库结构")
    print("=" * 60)
    
    # 检查AccountBase的表
    print("\nAccountBase.metadata.tables:")
    account_tables = list(AccountBase.metadata.tables.keys())
    for table_name in account_tables:
        print(f"  - {table_name}")
    
    # 检查MarketBase的表
    print("\nMarketBase.metadata.tables:")
    market_tables = list(MarketBase.metadata.tables.keys())
    for table_name in market_tables:
        print(f"  - {table_name}")
    
    # 检查实际数据库中的表
    print("\n实际数据库中的表:")
    try:
        inspector = inspect(engine)
        actual_tables = inspector.get_table_names()
        for table_name in actual_tables:
            print(f"  - {table_name}")
    except Exception as e:
        print(f"检查实际数据库失败: {e}")
    
    # 验证结果
    print("\n" + "=" * 60)
    print("验证结果:")
    print("=" * 60)
    
    # 检查是否有交叉污染
    account_has_market_tables = any("投放" in table for table in account_tables)
    market_has_user_tables = any("user" in table.lower() for table in market_tables)
    
    if account_has_market_tables:
        print("[问题] AccountBase包含了市场相关的表")
    else:
        print("[正确] AccountBase只包含用户相关表")
    
    if market_has_user_tables:
        print("[问题] MarketBase包含了用户相关的表")
    else:
        print("[正确] MarketBase只包含市场相关表")
    
    # 总结
    if not account_has_market_tables and not market_has_user_tables:
        print("\n[成功] 数据库结构正确！每个数据库只包含自己的表")
    else:
        print("\n[警告] 数据库结构存在问题，需要进一步修复")

if __name__ == "__main__":
    verify_database_structure()
