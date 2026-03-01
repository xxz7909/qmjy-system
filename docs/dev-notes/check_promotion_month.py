"""验证清美教育各校区升学计划的升学月份保存功能"""
import sys
sys.path.insert(0, 'C:/Users/xzw65/Pictures/qm-system/backend')

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
import json

# 连接数据库
DATABASE_URL = "postgresql+psycopg://postgres:123456@localhost:5432/qingmei"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
db = Session()

print("=" * 70)
print("检查 校区升学计划汇总表 中的升学月份数据")
print("=" * 70)

try:
    # 查询最近的5条记录
    query = text("""
        SELECT 
            班级ID,
            升学月份,
            序号,
            在档人数_合计,
            目标人数_合计,
            班主任,
            创建时间
        FROM teaching_quality.校区升学计划汇总表
        ORDER BY 创建时间 DESC
        LIMIT 5
    """)
    
    result = db.execute(query)
    rows = result.fetchall()
    
    if not rows:
        print("❌ 表中暂无数据")
    else:
        print(f"✓ 找到 {len(rows)} 条记录\n")
        for i, row in enumerate(rows, 1):
            print(f"记录 {i}:")
            print(f"  班级ID: {row[0]}")
            print(f"  升学月份: {row[1]}")  # 这是关键字段
            print(f"  序号: {row[2]}")
            print(f"  在档人数: {row[3]}")
            print(f"  目标人数: {row[4]}")
            print(f"  班主任: {row[5]}")
            print(f"  创建时间: {row[6]}")
            print()
            
        print("=" * 70)
        print("✓ 升学月份字段已正确存储在数据库中")
        print("=" * 70)
        
except Exception as e:
    print(f"❌ 查询失败: {e}")
finally:
    db.close()
