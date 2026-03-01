# 用途: 检查应收/收入相关字段与数据。
"""检查应收相关字段"""
from app.core.database import engine
from sqlalchemy import text

print("=" * 60)
print("检查 校区升学计划汇总表 的所有字段")
print("=" * 60)

try:
    with engine.begin() as conn:
        # 查看表结构
        result = conn.execute(text("""
            SELECT column_name, data_type 
            FROM information_schema.columns 
            WHERE table_schema = 'teaching_quality' 
            AND table_name = '校区升学计划汇总表'
            ORDER BY ordinal_position
        """))
        
        print("\n字段列表：")
        columns = []
        for row in result.fetchall():
            print(f"  {row[0]} ({row[1]})")
            columns.append(row[0])
            
        # 查看所有包含"应收"或"收入"的字段
        print("\n" + "=" * 60)
        print("查看包含'应收'或'收入'的字段数据")
        print("=" * 60)
        
        relevant_cols = [col for col in columns if '应收' in col or '收入' in col or '金额' in col]
        if relevant_cols:
            cols_str = ', '.join([f'"{col}"' for col in relevant_cols])
            query = f"""
                SELECT 
                    "班主任",
                    "升学月份",
                    {cols_str}
                FROM teaching_quality."校区升学计划汇总表"
                WHERE "班主任" IS NOT NULL
                LIMIT 5
            """
            result = conn.execute(text(query))
            rows = result.fetchall()
            
            if rows:
                print(f"\n找到 {len(rows)} 条记录：")
                print("\n班主任 | 升学月份 | " + " | ".join(relevant_cols))
                print("-" * 120)
                for row in rows:
                    print(" | ".join(str(v) for v in row))
            else:
                print("\n没有数据")
        else:
            print("\n没有找到相关字段")
            
except Exception as e:
    print(f"\n❌ 错误: {e}")
    import traceback
    traceback.print_exc()
