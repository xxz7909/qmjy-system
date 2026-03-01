# 用途: 查看 teaching_quality schema 的表与视图。
from app.core.database import engine
from sqlalchemy import text

with engine.connect() as conn:
    result = conn.execute(text("""
        SELECT 
            (SELECT count(*) FROM information_schema.tables WHERE table_schema = 'teaching_quality' AND table_type = 'BASE TABLE') as tables,
            (SELECT count(*) FROM information_schema.tables WHERE table_schema = 'teaching_quality' AND table_type = 'VIEW') as views
    """))
    row = result.fetchone()
    print(f'teaching_quality schema: Tables={row[0]}, Views={row[1]}')
    
    # 列出所有表
    result = conn.execute(text("""
        SELECT table_name FROM information_schema.tables 
        WHERE table_schema = 'teaching_quality' AND table_type = 'BASE TABLE'
        ORDER BY table_name
    """))
    tables = [r[0] for r in result.fetchall()]
    print(f'\nTables: {tables}')
