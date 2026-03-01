#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
清理用户相关表
"""

import sys
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

try:
    from app.core.database import engine
    from sqlalchemy import text
except ImportError as e:
    print(f"导入错误: {e}")
    sys.exit(1)

def clear_users_tables():
    """清理用户相关表"""
    try:
        with engine.connect() as conn:
            # 删除user_sessions表
            conn.execute(text("DROP TABLE IF EXISTS user_sessions"))
            print("user_sessions表已删除")
            
            # 删除users表
            conn.execute(text("DROP TABLE IF EXISTS users"))
            print("users表已删除")
            
            conn.commit()
            print("所有用户相关表已清理完成")
            
    except Exception as e:
        print(f"清理失败: {e}")
        return False
    
    return True

if __name__ == "__main__":
    clear_users_tables()
