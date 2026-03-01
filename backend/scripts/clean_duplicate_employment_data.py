"""
清理重复的班级就业数据
保留最新年份的数据，删除其他年份的相同班级数据

使用方法：
1. 先备份数据库
2. 运行此脚本查看重复数据统计
3. 确认无误后取消注释 db.commit() 行执行清理
"""
import sys
from pathlib import Path

# 添加项目路径
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# 连接教学质量数据库
engine = create_engine(settings.TEACHING_QUALITY_DATABASE_URL)
Session = sessionmaker(bind=engine)
db = Session()

print("=" * 80)
print("开始分析重复的班级就业数据...")
print("=" * 80)

# 查找重复数据（同一班级在多个年份有数据）
query = text("""
    SELECT 校区名称, 班级名称, COUNT(DISTINCT 年份) as year_count, 
           STRING_AGG(DISTINCT 年份::TEXT, ', ' ORDER BY 年份::TEXT DESC) as years,
           COUNT(*) as total_records
    FROM teaching_quality."QT班就业信息表"
    GROUP BY 校区名称, 班级名称
    HAVING COUNT(DISTINCT 年份) > 1
    ORDER BY 校区名称, 班级名称
""")

duplicates = db.execute(query).fetchall()

if not duplicates:
    print("\n✅ 没有发现重复数据，数据库状态良好！")
    db.close()
    sys.exit(0)

print(f"\n⚠️  发现 {len(duplicates)} 个班级在多个年份有数据（可能重复）:\n")
print(f"{'校区':<15} {'班级':<10} {'年份数':<8} {'涉及年份':<30} {'总记录数'}")
print("-" * 80)

total_to_delete = 0
details = []

for campus, clazz, year_count, years, total_records in duplicates:
    print(f"{campus:<15} {clazz:<10} {year_count:<8} {years:<30} {total_records}")
    
    # 获取该班级的详细年份和记录数
    detail_query = text("""
        SELECT 年份, COUNT(*) as count
        FROM teaching_quality."QT班就业信息表"
        WHERE 校区名称 = :campus AND 班级名称 = :clazz
        GROUP BY 年份
        ORDER BY 年份 DESC
    """)
    year_details = db.execute(detail_query, {"campus": campus, "clazz": clazz}).fetchall()
    
    # 保留最新年份，标记其他年份为待删除
    keep_year = year_details[0][0]
    keep_count = year_details[0][1]
    delete_years_info = [(y, c) for y, c in year_details[1:]]
    
    delete_count = sum(c for _, c in delete_years_info)
    total_to_delete += delete_count
    
    details.append({
        "campus": campus,
        "clazz": clazz,
        "keep_year": keep_year,
        "keep_count": keep_count,
        "delete_years": delete_years_info,
        "delete_count": delete_count
    })

print("\n" + "=" * 80)
print("清理方案预览:")
print("=" * 80)

for d in details:
    print(f"\n📋 {d['campus']} - {d['clazz']}:")
    print(f"   ✅ 保留: {d['keep_year']}年 ({d['keep_count']} 条记录)")
    for year, count in d['delete_years']:
        print(f"   ❌ 删除: {year}年 ({count} 条记录)")

print("\n" + "=" * 80)
print(f"汇总统计:")
print(f"  - 重复班级数: {len(duplicates)}")
print(f"  - 将删除记录数: {total_to_delete}")
print("=" * 80)

# 询问是否执行清理
confirm = input("\n⚠️  是否执行清理？(输入 YES 确认): ")

if confirm != "YES":
    print("\n❌ 已取消清理操作")
    db.close()
    sys.exit(0)

# 执行清理
print("\n开始清理...")

for d in details:
    campus = d['campus']
    clazz = d['clazz']
    keep_year = d['keep_year']
    
    for year, count in d['delete_years']:
        delete_query = text("""
            DELETE FROM teaching_quality."QT班就业信息表"
            WHERE 校区名称 = :campus AND 班级名称 = :clazz AND 年份 = :year
        """)
        result = db.execute(delete_query, {"campus": campus, "clazz": clazz, "year": year})
        print(f"  ✅ 已删除 {campus} - {clazz} - {year}年 ({count} 条记录)")

# 提交更改
db.commit()
print("\n" + "=" * 80)
print(f"✅ 清理完成！共删除 {total_to_delete} 条重复记录")
print("=" * 80)

# 验证清理结果
verify_query = text("""
    SELECT COUNT(*) 
    FROM (
        SELECT 校区名称, 班级名称
        FROM teaching_quality."QT班就业信息表"
        GROUP BY 校区名称, 班级名称
        HAVING COUNT(DISTINCT 年份) > 1
    ) as still_duplicates
""")
still_duplicate_count = db.execute(verify_query).scalar()

if still_duplicate_count == 0:
    print("\n✅ 验证通过：所有重复数据已清理完毕")
else:
    print(f"\n⚠️  警告：仍有 {still_duplicate_count} 个班级存在重复，请检查")

db.close()
