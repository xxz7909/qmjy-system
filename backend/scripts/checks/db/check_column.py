# 用途: 检查表字段类型与存在性。
"""检查班级名称字段的实际长度"""
import sys
sys.path.insert(0, '.')

from app.core.database import engine
from sqlalchemy import text

with engine.connect() as conn:
    result = conn.execute(text("""
        SELECT column_name, data_type, character_maximum_length 
        FROM information_schema.columns 
        WHERE table_schema = 'academic' 
        AND table_name = '班级就业总结表' 
        AND column_name = '班级名称'
    """))
    print("academic.班级就业总结表.班级名称:", result.fetchall())
    
    result2 = conn.execute(text("""
        SELECT column_name, data_type, character_maximum_length 
        FROM information_schema.columns 
        WHERE table_schema = 'teaching_quality' 
        AND table_name = 'QT班就业信息表' 
        AND column_name = '班级名称'
    """))
    print("teaching_quality.QT班就业信息表.班级名称:", result2.fetchall())
