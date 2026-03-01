"""
清理教质经理/副经理功能分析表中的混乱数据
"""
import sys
sys.path.insert(0, '.')

from app.core.database import engine
from sqlalchemy import text

def clean_manager_tables():
    """清理混乱的数据"""
    with engine.begin() as conn:
        print("开始清理数据...")

        # 1. 删除经理表中姓名为"副经理"的记录（这些应该在副经理表中）
        result = conn.execute(text('''
            DELETE FROM teaching_quality."教质经理功能分析月表"
            WHERE "姓名" = '副经理'
        '''))
        print(f"删除经理表中的'副经理'占位符记录: {result.rowcount} 条")

        # 2. 删除经理表中姓名为"经理"的占位符记录
        result = conn.execute(text('''
            DELETE FROM teaching_quality."教质经理功能分析月表"
            WHERE "姓名" = '经理'
        '''))
        print(f"删除经理表中的'经理'占位符记录: {result.rowcount} 条")

        # 3. 查询用户表，获取所有教质副经理的姓名
        result = conn.execute(text('''
            SELECT DISTINCT "real_name"
            FROM public.users
            WHERE "position" = '教质副经理' AND "real_name" IS NOT NULL
        '''))
        deputy_names = [row[0] for row in result.fetchall()]
        print(f"找到 {len(deputy_names)} 个教质副经理: {deputy_names}")

        # 4. 将经理表中属于副经理的数据移动到副经理表
        for name in deputy_names:
            # 检查经理表中是否有该副经理的数据
            result = conn.execute(text('''
                SELECT COUNT(*) FROM teaching_quality."教质经理功能分析月表"
                WHERE "姓名" = :name
            '''), {"name": name})
            count = result.scalar()

            if count > 0:
                print(f"发现副经理 {name} 的数据在经理表中，共 {count} 条，准备移动...")

                # 将数据从经理表复制到副经理表
                conn.execute(text('''
                    INSERT INTO teaching_quality."教质副经理功能分析月表"
                    ("校区名称", "年份", "月份", "姓名", "价值观", "责任感", "执行力",
                     "计划", "组织", "领导", "控制", "学员就业", "口碑招生", "学员流失",
                     "升学", "教务管理能力", "宿舍管理能力", "合计分数", "备注")
                    SELECT "校区名称", "年份", "月份", "姓名", "价值观", "责任感", "执行力",
                           "计划", "组织", "领导", "控制", "学员就业", "口碑招生", "学员流失",
                           "升学", "教务管理能力", "宿舍管理能力", "合计分数", "备注"
                    FROM teaching_quality."教质经理功能分析月表"
                    WHERE "姓名" = :name
                    ON CONFLICT ("校区名称", "年份", "月份", "姓名") DO UPDATE SET
                        "价值观" = EXCLUDED."价值观",
                        "责任感" = EXCLUDED."责任感",
                        "执行力" = EXCLUDED."执行力",
                        "计划" = EXCLUDED."计划",
                        "组织" = EXCLUDED."组织",
                        "领导" = EXCLUDED."领导",
                        "控制" = EXCLUDED."控制",
                        "学员就业" = EXCLUDED."学员就业",
                        "口碑招生" = EXCLUDED."口碑招生",
                        "学员流失" = EXCLUDED."学员流失",
                        "升学" = EXCLUDED."升学",
                        "教务管理能力" = EXCLUDED."教务管理能力",
                        "宿舍管理能力" = EXCLUDED."宿舍管理能力",
                        "合计分数" = EXCLUDED."合计分数",
                        "备注" = EXCLUDED."备注",
                        "更新时间" = CURRENT_TIMESTAMP
                '''), {"name": name})

                # 从经理表中删除该副经理的数据
                conn.execute(text('''
                    DELETE FROM teaching_quality."教质经理功能分析月表"
                    WHERE "姓名" = :name
                '''), {"name": name})

                print(f"已将副经理 {name} 的数据移动到副经理表")

        # 5. 统计清理后的数据
        result = conn.execute(text('''
            SELECT COUNT(*) FROM teaching_quality."教质经理功能分析月表"
        '''))
        manager_count = result.scalar()

        result = conn.execute(text('''
            SELECT COUNT(*) FROM teaching_quality."教质副经理功能分析月表"
        '''))
        deputy_count = result.scalar()

        print(f"\n清理完成！")
        print(f"经理表剩余记录数: {manager_count}")
        print(f"副经理表记录数: {deputy_count}")

if __name__ == "__main__":
    clean_manager_tables()
