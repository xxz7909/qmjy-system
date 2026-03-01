"""
添加 actual_expense 字段到 市场部口碑月度计划表

运行方式：
cd backend
python add_actual_expense_field.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("开始执行迁移脚本...")

from sqlalchemy import text
from app.core.database import engine

def add_actual_expense_column():
    """添加 actual_expense 字段"""
    print("连接数据库...")
    with engine.connect() as conn:
        # 检查字段是否已存在
        check_sql = text("""
            SELECT column_name 
            FROM information_schema.columns 
            WHERE table_name = '市场部口碑月度计划表' 
            AND column_name = 'actual_expense'
        """)
        result = conn.execute(check_sql)
        if result.fetchone():
            print("字段 actual_expense 已存在，无需添加")
            return
        
        print("添加 actual_expense 字段...")
        # 添加字段
        alter_sql = text("""
            ALTER TABLE "市场部口碑月度计划表" 
            ADD COLUMN actual_expense DECIMAL(14, 2) DEFAULT 0
        """)
        conn.execute(alter_sql)
        conn.commit()
        print("成功添加 actual_expense 字段到 市场部口碑月度计划表")

if __name__ == "__main__":
    try:
        add_actual_expense_column()
        print("迁移完成!")
    except Exception as e:
        print(f"迁移失败: {e}")
