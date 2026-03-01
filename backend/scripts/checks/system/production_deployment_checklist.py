# 用途: 生产部署检查清单。
"""
生产环境部署检查清单 - 确保06XX页面数据问题永久解决
"""
from sqlalchemy import text
from app.core.database import engine

print("=" * 80)
print("生产环境部署检查")
print("=" * 80)

print("\n【问题根源分析】")
print("06XX页面无法获取数据的原因：")
print("1. 视图v_campus_promotion_plan_summary从'校区升学计划汇总表'读取")
print("2. 历史数据的'校区名称'字段为NULL")
print("3. 视图按'校区名称'分组，NULL值导致数据丢失或显示异常")

print("\n【已实施的修复】")
print("✅ 1. 修改API保存逻辑 - 自动从JSONB数据提取校区名称")
print("✅ 2. 修复开发环境历史数据 - 使用fix_null_campus.py")
print("✅ 3. 修改视图定义 - 确保从正确的表读取数据")

print("\n【生产环境需要做的事】")
print("=" * 80)

print("\n步骤1: 检查生产数据库中有多少历史数据校区名称为NULL")
with engine.connect() as conn:
    result = conn.execute(text("""
        SELECT 
            COUNT(*) as total_records,
            COUNT("校区名称") as with_campus,
            COUNT(*) - COUNT("校区名称") as null_campus
        FROM teaching_quality."校区升学计划汇总表"
    """))
    row = result.fetchone()
    print(f"   总记录数: {row[0]}")
    print(f"   有校区名称: {row[1]}")
    print(f"   校区名称为NULL: {row[2]}")
    
    null_count = row[2]

print("\n步骤2: 部署新代码到生产环境")
print("   2.1 确认以下文件已更新:")
print("       - TQcampus_monthly_class_promotion_goals_results_api.py")
print("       - TQcampus_monthly_class_promotion_goals_results_db.py")
print("       - TQcampus_promotion_plan_summary_db.py")
print("   2.2 重启后端服务")

print("\n步骤3: 运行数据修复脚本（如果有历史NULL数据）")
if null_count > 0:
    print(f"   ⚠️ 发现 {null_count} 条历史数据需要修复")
    print("   执行命令: python fix_null_campus.py")
else:
    print("   ✅ 没有需要修复的历史数据")

print("\n步骤4: 添加数据库约束（可选，防止未来再出现NULL）")
print("   考虑将'校区名称'改为NOT NULL:")
print("   ALTER TABLE teaching_quality.\"校区升学计划汇总表\"")
print("   ALTER COLUMN \"校区名称\" SET NOT NULL;")
print("   ⚠️ 注意：执行前必须确保所有历史数据已修复")

print("\n步骤5: 验证视图数据")
with engine.connect() as conn:
    result = conn.execute(text("""
        SELECT "校区名称", "年份", COUNT(*) as month_count
        FROM teaching_quality."v_campus_promotion_plan_summary"
        GROUP BY "校区名称", "年份"
        ORDER BY "年份" DESC, "校区名称"
        LIMIT 5
    """))
    rows = result.fetchall()
    if rows:
        print("   当前视图数据样本:")
        for row in rows:
            campus = row[0] or "(NULL)"
            print(f"   - {campus} | {row[1]}年 | {row[2]}个月")
    else:
        print("   ⚠️ 视图中没有数据")

print("\n【长期保障机制】")
print("=" * 80)
print("1. ✅ 代码层面：API自动提取校区名称（已完成）")
print("2. 🔄 数据库层面：考虑添加NOT NULL约束（推荐）")
print("3. 📊 监控层面：定期检查是否有新的NULL数据")
print("4. 📝 文档层面：记录此问题和解决方案")

print("\n【生产部署命令清单】")
print("=" * 80)
print("# 1. 备份生产数据库")
print("pg_dump -h <host> -U <user> -d <database> -n teaching_quality > backup.sql")
print("")
print("# 2. 检查历史数据")
print("python -c \"from sqlalchemy import *; ...")
print("  或直接运行: python fix_null_campus.py --check-only")
print("")
print("# 3. 修复历史数据")
print("python fix_null_campus.py")
print("")
print("# 4. 添加约束（可选）")
print("psql -h <host> -U <user> -d <database> -c \"")
print("  ALTER TABLE teaching_quality.\\\"校区升学计划汇总表\\\"")
print("  ALTER COLUMN \\\"校区名称\\\" SET NOT NULL;\"")
print("")
print("# 5. 重启后端服务")
print("systemctl restart qm-backend  # 或相应的服务管理命令")

print("\n" + "=" * 80)
print("总结")
print("=" * 80)
print("✅ 开发环境：问题已解决")
print("📋 生产环境：需要执行上述步骤1-5")
print("🛡️ 长期保障：代码已修复，建议添加NOT NULL约束")
print("⏱️ 预计时间：5-10分钟（取决于数据量）")
