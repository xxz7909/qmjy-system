# 用途: 检查升学计划汇总表与视图结构。
"""检查校区升学计划汇总表的实际字段"""
from app.core.database import engine
from sqlalchemy import text

print("=" * 60)
print("检查 teaching_quality.校区升学计划汇总表 的字段")
print("=" * 60)

with engine.begin() as conn:
    # 检查表是否存在
    result = conn.execute(text("""
        SELECT EXISTS (
            SELECT 1 FROM information_schema.tables 
            WHERE table_schema = 'teaching_quality' 
            AND table_name = '校区升学计划汇总表'
        )
    """))
    exists = result.scalar()
    
    if not exists:
        print("❌ 表不存在！")
    else:
        print("✅ 表存在")
        
        # 查询字段
        result = conn.execute(text("""
            SELECT column_name, data_type, is_nullable
            FROM information_schema.columns 
            WHERE table_schema = 'teaching_quality' 
            AND table_name = '校区升学计划汇总表'
            ORDER BY ordinal_position
        """))
        
        print("\n表字段：")
        for row in result.fetchall():
            print(f"  - {row[0]:30s} {row[1]:20s} NULL={row[2]}")
        
        # 查看视图定义
        print("\n" + "=" * 60)
        print("检查 v_personal_promotion_summary 视图")
        print("=" * 60)
        
        result = conn.execute(text("""
            SELECT EXISTS (
                SELECT 1 FROM information_schema.views 
                WHERE table_schema = 'teaching_quality' 
                AND table_name = 'v_personal_promotion_summary'
            )
        """))
        view_exists = result.scalar()
        
        if not view_exists:
            print("❌ 视图不存在！")
        else:
            print("✅ 视图存在")
            
            result = conn.execute(text("""
                SELECT column_name, data_type
                FROM information_schema.columns 
                WHERE table_schema = 'teaching_quality' 
                AND table_name = 'v_personal_promotion_summary'
                ORDER BY ordinal_position
            """))
            
            print("\n视图字段：")
            for row in result.fetchall():
                print(f"  - {row[0]:30s} {row[1]:20s}")

print("\n" + "=" * 60)
