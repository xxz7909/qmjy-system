"""重新创建 v_personal_promotion_summary 视图"""
from app.core.database import engine
from sqlalchemy import text

print("=" * 60)
print("重新创建 v_personal_promotion_summary 视图")
print("=" * 60)

try:
    with engine.begin() as conn:
        # 删除旧视图
        print("\n1. 删除旧视图...")
        conn.execute(text("""
            DROP VIEW IF EXISTS teaching_quality."v_personal_promotion_summary" CASCADE
        """))
        print("   ✅ 旧视图已删除")
        
        # 创建新视图
        print("\n2. 创建新视图...")
        conn.execute(text("""
            CREATE OR REPLACE VIEW teaching_quality."v_personal_promotion_summary" AS
            SELECT
                EXTRACT(YEAR FROM TO_DATE("升学月份", 'YYYY年MM月'))::INTEGER AS "年份",
                "班主任" AS "姓名",
                COUNT(DISTINCT "班级ID") AS "升学班级总数",
                SUM(COALESCE("在档人数_合计", 0)) AS "在档总人数",
                SUM(COALESCE("目标人数_合计", 0)) AS "预计升学总人数",
                SUM(COALESCE("实际升学人数", 0)) AS "实际升学总人数",
                SUM(COALESCE("应收_合计", 0)) AS "应收",
                SUM(COALESCE("预计升学金额_合计", 0)) AS "预计升学收入",
                SUM(COALESCE("实际升学金额", 0)) AS "实际升学收入"
            FROM
                teaching_quality."校区升学计划汇总表"
            WHERE
                "班主任" IS NOT NULL AND "升学月份" IS NOT NULL
            GROUP BY
                EXTRACT(YEAR FROM TO_DATE("升学月份", 'YYYY年MM月')), "班主任"
        """))
        print("   ✅ 新视图已创建")
        
        # 验证新视图
        print("\n3. 验证新视图...")
        result = conn.execute(text("""
            SELECT column_name, data_type
            FROM information_schema.columns 
            WHERE table_schema = 'teaching_quality' 
            AND table_name = 'v_personal_promotion_summary'
            ORDER BY ordinal_position
        """))
        
        print("   视图字段：")
        for row in result.fetchall():
            print(f"     - {row[0]:30s} {row[1]:20s}")
        
        # 测试查询
        print("\n4. 测试查询 (year=2026)...")
        result = conn.execute(text("""
            SELECT * FROM teaching_quality."v_personal_promotion_summary"
            WHERE "年份" = 2026
            LIMIT 3
        """))
        
        rows = result.fetchall()
        if rows:
            print(f"   ✅ 找到 {len(rows)} 条记录（显示前3条）：")
            for row in rows:
                print(f"     {row}")
        else:
            print("   ⚠️  没有找到数据")
    
    print("\n" + "=" * 60)
    print("✅ 视图重新创建成功！")
    print("=" * 60)
    
except Exception as e:
    print(f"\n❌ 错误: {e}")
    import traceback
    traceback.print_exc()
