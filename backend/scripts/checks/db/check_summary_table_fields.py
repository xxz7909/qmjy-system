# 用途: 检查升学计划汇总表字段定义。
"""
检查校区升学计划汇总表的字段
"""
from sqlalchemy import text, inspect
from app.core.database import engine

print("=" * 80)
print("检查 校区升学计划汇总表 的字段")
print("=" * 80)
with engine.connect() as conn:
    result = conn.execute(text("""
        SELECT column_name, data_type 
        FROM information_schema.columns
        WHERE table_schema = 'teaching_quality' 
        AND table_name = '校区升学计划汇总表'
        ORDER BY ordinal_position
    """))
    rows = result.fetchall()
    if rows:
        print("字段列表:")
        for row in rows:
            print(f"  - {row[0]} ({row[1]})")
    else:
        print("  ❌ 表不存在或没有字段")

print("\n" + "=" * 80)
print("检查表中是否有数据")
print("=" * 80)
with engine.connect() as conn:
    result = conn.execute(text("""
        SELECT "班级ID", "升学月份", "班主任", "校区名称"
        FROM teaching_quality."校区升学计划汇总表"
        LIMIT 5
    """))
    rows = result.fetchall()
    if rows:
        print(f"找到 {len(rows)} 条记录:")
        for row in rows:
            print(f"  班级:{row[0]} | 月份:{row[1]} | 班主任:{row[2]} | 校区:{row[3]}")
    else:
        print("  ❌ 表中没有数据")
