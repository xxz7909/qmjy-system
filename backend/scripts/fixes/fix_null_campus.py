"""
修复校区升学计划汇总表中校区名称为NULL的历史数据
从studentsOnFile的校区键中推断校区名称
"""
from sqlalchemy import text
from app.core.database import engine

print("=" * 80)
print("修复历史数据 - 校区名称为NULL问题")
print("=" * 80)

# 1. 检查有多少条记录校区名称为NULL
print("\n1. 检查问题记录...")
with engine.connect() as conn:
    result = conn.execute(text("""
        SELECT COUNT(*) as count
        FROM teaching_quality."校区升学计划汇总表"
        WHERE "校区名称" IS NULL
    """))
    null_count = result.fetchone()[0]
    print(f"   发现 {null_count} 条记录校区名称为NULL")

if null_count == 0:
    print("\n✅ 没有需要修复的数据")
    exit(0)

# 2. 显示这些记录
print("\n2. 问题记录详情:")
with engine.connect() as conn:
    result = conn.execute(text("""
        SELECT "记录ID", "班级ID", "升学月份", "在档人数_校区数据"
        FROM teaching_quality."校区升学计划汇总表"
        WHERE "校区名称" IS NULL
        LIMIT 10
    """))
    rows = result.fetchall()
    for row in rows:
        print(f"   记录ID:{row[0]} | 班级:{row[1]} | 月份:{row[2]} | 校区数据:{row[3]}")

# 3. 尝试修复
print("\n3. 尝试修复...")
print("   策略：从在档人数_校区数据的JSONB键中提取第一个校区名")

with engine.begin() as conn:
    # 使用PostgreSQL的jsonb_object_keys函数提取键
    result = conn.execute(text("""
        WITH campus_extracted AS (
            SELECT 
                "记录ID",
                "班级ID",
                "升学月份",
                (
                    SELECT key 
                    FROM jsonb_object_keys("在档人数_校区数据") AS key
                    WHERE key != 'total'
                    LIMIT 1
                ) as extracted_campus
            FROM teaching_quality."校区升学计划汇总表"
            WHERE "校区名称" IS NULL
            AND "在档人数_校区数据" IS NOT NULL
        )
        UPDATE teaching_quality."校区升学计划汇总表" AS t
        SET "校区名称" = ce.extracted_campus
        FROM campus_extracted AS ce
        WHERE t."记录ID" = ce."记录ID"
        AND ce.extracted_campus IS NOT NULL
        RETURNING t."记录ID", t."校区名称", t."班级ID"
    """))
    updated_rows = result.fetchall()
    print(f"   ✅ 成功修复 {len(updated_rows)} 条记录")
    for row in updated_rows[:5]:
        print(f"      记录ID:{row[0]} → 校区:{row[1]} (班级:{row[2]})")

# 4. 检查还有多少未修复的
print("\n4. 检查剩余问题...")
with engine.connect() as conn:
    result = conn.execute(text("""
        SELECT COUNT(*) as count
        FROM teaching_quality."校区升学计划汇总表"
        WHERE "校区名称" IS NULL
    """))
    remaining = result.fetchone()[0]
    if remaining > 0:
        print(f"   ⚠️ 仍有 {remaining} 条记录无法自动修复（JSONB数据为空）")
        print("   这些记录需要手动指定校区名称")
    else:
        print("   ✅ 所有记录已修复")

print("\n" + "=" * 80)
print("修复完成")
print("=" * 80)
