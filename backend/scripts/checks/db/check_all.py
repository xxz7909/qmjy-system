# 用途: 查看 config.classes 结构与班级就业总结数据。
"""查看config.classes表结构和宇宙测试校区的班级"""
import sys
sys.path.insert(0, '.')

from app.core.database import engine
from sqlalchemy import text

with engine.connect() as conn:
    # 查看表结构
    result = conn.execute(text("""
        SELECT column_name, data_type, character_maximum_length 
        FROM information_schema.columns 
        WHERE table_schema = 'config' AND table_name = 'classes'
    """))
    print("config.classes表结构:")
    for row in result.fetchall():
        print(f"  {row}")
    
    # 查看所有班级
    result2 = conn.execute(text("""
        SELECT * FROM config.classes LIMIT 10
    """))
    print("\nconfig.classes数据:")
    for row in result2.fetchall():
        print(f"  {row}")
        
    # 查看academic.班级就业总结表所有数据
    result3 = conn.execute(text("""
        SELECT "总结ID", "校区", "班级名称", "年份", "月份" 
        FROM academic."班级就业总结表"
    """))
    print("\nacademic.班级就业总结表数据:")
    for row in result3.fetchall():
        print(f"  {row}")
