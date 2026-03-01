"""
生产环境数据修复脚本 - 修复校区名称为NULL的问题
支持检查模式和修复模式
使用方法:
  python fix_null_campus_production.py --check   # 仅检查，不修改
  python fix_null_campus_production.py --fix     # 执行修复
  python fix_null_campus_production.py --verify  # 验证修复结果
"""
import sys
import argparse
from sqlalchemy import text
from app.core.database import engine
from datetime import datetime

def check_null_campus():
    """检查有多少条记录校区名称为NULL"""
    print("\n" + "=" * 80)
    print("步骤1: 检查校区名称为NULL的记录")
    print("=" * 80)
    
    with engine.connect() as conn:
        # 统计信息
        result = conn.execute(text("""
            SELECT 
                COUNT(*) as total,
                COUNT("校区名称") as has_campus,
                COUNT(*) - COUNT("校区名称") as null_campus
            FROM teaching_quality."校区升学计划汇总表"
        """))
        stats = result.fetchone()
        
        print(f"\n总记录数: {stats[0]}")
        print(f"有校区名称: {stats[1]}")
        print(f"校区名称为NULL: {stats[2]}")
        
        if stats[2] == 0:
            print("\n✅ 所有记录都有校区名称，无需修复")
            return 0
        
        # 显示NULL记录详情
        print(f"\n发现 {stats[2]} 条记录需要修复:")
        result = conn.execute(text("""
            SELECT "记录ID", "班级ID", "升学月份", 
                   "在档人数_校区数据", "应收_校区数据"
            FROM teaching_quality."校区升学计划汇总表"
            WHERE "校区名称" IS NULL
            ORDER BY "记录ID"
            LIMIT 20
        """))
        
        print("\n{:<8} {:<15} {:<15} {:<30}".format("记录ID", "班级ID", "升学月份", "JSONB校区数据"))
        print("-" * 80)
        
        for row in result:
            jsonb_data = row[3] or row[4] or {}
            campus_keys = [k for k in (jsonb_data.keys() if hasattr(jsonb_data, 'keys') else []) if k != 'total']
            campus_str = ', '.join(campus_keys[:3]) if campus_keys else "(无)"
            print(f"{row[0]:<8} {row[1]:<15} {row[2]:<15} {campus_str:<30}")
        
        if stats[2] > 20:
            print(f"... 还有 {stats[2] - 20} 条记录未显示")
        
        return stats[2]

def fix_null_campus():
    """修复校区名称为NULL的记录"""
    print("\n" + "=" * 80)
    print("步骤2: 修复校区名称为NULL的记录")
    print("=" * 80)
    
    print("\n策略: 从JSONB字段(在档人数_校区数据或应收_校区数据)中提取第一个校区名")
    print("执行时间:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    
    with engine.begin() as conn:
        # 尝试从多个JSONB字段提取校区名称
        result = conn.execute(text("""
            WITH campus_extracted AS (
                SELECT 
                    "记录ID",
                    "班级ID",
                    "升学月份",
                    COALESCE(
                        (SELECT key FROM jsonb_object_keys("在档人数_校区数据") AS key 
                         WHERE key != 'total' LIMIT 1),
                        (SELECT key FROM jsonb_object_keys("应收_校区数据") AS key 
                         WHERE key != 'total' LIMIT 1),
                        (SELECT key FROM jsonb_object_keys("目标人数_校区数据") AS key 
                         WHERE key != 'total' LIMIT 1)
                    ) as extracted_campus
                FROM teaching_quality."校区升学计划汇总表"
                WHERE "校区名称" IS NULL
            )
            UPDATE teaching_quality."校区升学计划汇总表" AS t
            SET "校区名称" = ce.extracted_campus
            FROM campus_extracted AS ce
            WHERE t."记录ID" = ce."记录ID"
            AND ce.extracted_campus IS NOT NULL
            RETURNING t."记录ID", t."校区名称", t."班级ID", t."升学月份"
        """))
        
        updated = result.fetchall()
        
        if updated:
            print(f"\n✅ 成功修复 {len(updated)} 条记录:")
            print("\n{:<8} {:<15} {:<15} {:<15}".format("记录ID", "校区名称", "班级ID", "升学月份"))
            print("-" * 80)
            for row in updated[:10]:
                print(f"{row[0]:<8} {row[1]:<15} {row[2]:<15} {row[3]:<15}")
            if len(updated) > 10:
                print(f"... 还有 {len(updated) - 10} 条记录已修复")
        else:
            print("\n⚠️ 没有记录被修复（可能JSONB数据为空）")
        
        return len(updated)

def verify_fix():
    """验证修复结果"""
    print("\n" + "=" * 80)
    print("步骤3: 验证修复结果")
    print("=" * 80)
    
    with engine.connect() as conn:
        # 检查是否还有NULL
        result = conn.execute(text("""
            SELECT COUNT(*) 
            FROM teaching_quality."校区升学计划汇总表"
            WHERE "校区名称" IS NULL
        """))
        remaining = result.fetchone()[0]
        
        if remaining == 0:
            print("\n✅ 所有记录已成功修复，没有NULL校区名称")
        else:
            print(f"\n⚠️ 仍有 {remaining} 条记录校区名称为NULL")
            print("这些记录可能JSONB数据为空，需要手动处理")
        
        # 检查视图数据
        result = conn.execute(text("""
            SELECT "校区名称", "年份", COUNT(*) as months
            FROM teaching_quality."v_campus_promotion_plan_summary"
            GROUP BY "校区名称", "年份"
            ORDER BY "年份" DESC, "校区名称"
        """))
        view_data = result.fetchall()
        
        print("\n视图数据统计:")
        if view_data:
            print("\n{:<20} {:<10} {:<10}".format("校区名称", "年份", "月数"))
            print("-" * 50)
            for row in view_data:
                campus = row[0] or "(NULL)"
                print(f"{campus:<20} {row[1]:<10} {row[2]:<10}")
        else:
            print("⚠️ 视图中没有数据")
        
        return remaining

def add_not_null_constraint():
    """添加NOT NULL约束"""
    print("\n" + "=" * 80)
    print("步骤4: 添加NOT NULL约束（可选）")
    print("=" * 80)
    
    print("\n⚠️ 此操作将禁止未来插入校区名称为NULL的记录")
    print("⚠️ 执行前必须确保所有历史数据已修复")
    
    response = input("\n是否添加NOT NULL约束? (yes/no): ").strip().lower()
    if response != 'yes':
        print("已取消")
        return
    
    try:
        with engine.begin() as conn:
            conn.execute(text("""
                ALTER TABLE teaching_quality."校区升学计划汇总表"
                ALTER COLUMN "校区名称" SET NOT NULL
            """))
        print("\n✅ 成功添加NOT NULL约束")
    except Exception as e:
        print(f"\n❌ 添加约束失败: {e}")
        print("可能原因: 仍有NULL数据未修复")

def main():
    parser = argparse.ArgumentParser(description='修复校区升学计划汇总表中校区名称为NULL的问题')
    parser.add_argument('--check', action='store_true', help='仅检查，不修改数据')
    parser.add_argument('--fix', action='store_true', help='执行修复')
    parser.add_argument('--verify', action='store_true', help='验证修复结果')
    parser.add_argument('--add-constraint', action='store_true', help='添加NOT NULL约束')
    parser.add_argument('--all', action='store_true', help='执行完整流程：检查→修复→验证')
    
    args = parser.parse_args()
    
    if not any([args.check, args.fix, args.verify, args.add_constraint, args.all]):
        parser.print_help()
        return
    
    print("=" * 80)
    print("校区升学计划汇总表 - 校区名称NULL修复工具")
    print("=" * 80)
    
    if args.all or args.check:
        null_count = check_null_campus()
        if null_count == 0 and not args.all:
            return
    
    if args.all or args.fix:
        if args.all and null_count == 0:
            print("\n跳过修复步骤（没有NULL数据）")
        else:
            fixed_count = fix_null_campus()
    
    if args.all or args.verify:
        verify_fix()
    
    if args.add_constraint:
        add_not_null_constraint()
    
    print("\n" + "=" * 80)
    print("操作完成")
    print("=" * 80)

if __name__ == "__main__":
    main()
