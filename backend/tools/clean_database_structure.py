#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
清理数据库结构 - 删除错误创建的表
"""

import sys
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

try:
    from app.core.database import engine, AccountBase, MarketBase
    from sqlalchemy import text
except ImportError as e:
    print(f"导入错误: {e}")
    sys.exit(1)

def clean_database_structure():
    """清理数据库结构"""
    print("=" * 60)
    print("清理数据库结构")
    print("=" * 60)
    
    try:
        with engine.connect() as conn:
            # 检查account数据库中的表
            result = conn.execute(text("SHOW TABLES FROM `account`"))
            tables = [row[0] for row in result]
            
            print(f"Account数据库中的表: {tables}")
            
            # 删除不应该在account数据库中的表
            tables_to_remove = []
            for table in tables:
                if table not in ["users", "user_sessions"]:
                    tables_to_remove.append(table)
            
            if tables_to_remove:
                print(f"\n需要删除的表: {tables_to_remove}")
                
                for table in tables_to_remove:
                    try:
                        conn.execute(text(f"DROP TABLE IF EXISTS `account`.`{table}`"))
                        print(f"[成功] 删除表: {table}")
                    except Exception as e:
                        print(f"[失败] 删除表 {table} 失败: {e}")
                
                conn.commit()
                print("\n[完成] 数据库结构清理完成")
            else:
                print("\n[完成] 数据库结构已经正确，无需清理")
                
    except Exception as e:
        print(f"[错误] 清理数据库结构失败: {e}")

if __name__ == "__main__":
    clean_database_structure()
