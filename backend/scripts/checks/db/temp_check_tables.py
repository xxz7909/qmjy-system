# 用途: 临时检查数据库表结构与数量。
from app.core.database import SessionLocal
from sqlalchemy import text

db = SessionLocal()
try:
    # 检查退费明细表的结构
    result = db.execute(text("""
        SELECT column_name, data_type 
        FROM information_schema.columns 
        WHERE table_schema = 'teaching_quality' AND table_name = '退费明细表'
        AND column_name IN ('退费时间', '入学时间')
    """))
    rows = result.fetchall()
    print('退费明细表 字段类型:')
    for row in rows:
        print(f'  {row[0]}: {row[1]}')
        
    # 检查班级档案表的结构
    result = db.execute(text("""
        SELECT column_name, data_type 
        FROM information_schema.columns 
        WHERE table_schema = 'teaching_quality' AND table_name = '班级档案表'
        AND column_name IN ('入学时间')
    """))
    rows = result.fetchall()
    print('\n班级档案表 字段类型:')
    for row in rows:
        print(f'  {row[0]}: {row[1]}')
finally:
    db.close()
