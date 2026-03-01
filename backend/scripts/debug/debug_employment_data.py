"""
调试就业数据API返回空数组的问题
检查数据库中的实际数据
"""
import sys
from pathlib import Path

# 添加项目路径
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

from app.core.database import get_teaching_quality_db
from sqlalchemy import text, inspect

def check_employment_stars_data():
    """检查 QT班就业信息表 中的数据"""
    print("\n" + "="*80)
    print("检查 QT班就业信息表 (就业明星数据源)")
    print("="*80)
    
    db = next(get_teaching_quality_db())
    try:
        # 检查表是否存在
        inspector = inspect(db.bind)
        tables = inspector.get_table_names(schema='teaching_quality')
        print(f"\nteaching_quality schema中的表: {tables}")
        
        if 'QT班就业信息表' in tables:
            # 检查总记录数
            result = db.execute(text('SELECT COUNT(*) FROM teaching_quality."QT班就业信息表"')).scalar()
            print(f"\n总记录数: {result}")
            
            # 检查校区分布
            result = db.execute(text('''
                SELECT "校区名称", COUNT(*) as count 
                FROM teaching_quality."QT班就业信息表" 
                GROUP BY "校区名称"
            ''')).fetchall()
            print(f"\n按校区分布:")
            for row in result:
                print(f"  {row[0]}: {row[1]} 条")
            
            # 检查测试校区的数据
            result = db.execute(text('''
                SELECT "校区名称", "年份", "班级名称", "姓名", "回访考核薪资"
                FROM teaching_quality."QT班就业信息表"
                WHERE "校区名称" LIKE '%测试%' OR "校区名称" = '测试'
                LIMIT 10
            ''')).fetchall()
            print(f"\n测试校区的数据样例:")
            for row in result:
                print(f"  校区: {row[0]}, 年份: {row[1]}, 班级: {row[2]}, 姓名: {row[3]}, 薪资: {row[4]}")
            
            # 检查有薪资数据的记录
            result = db.execute(text('''
                SELECT COUNT(*) 
                FROM teaching_quality."QT班就业信息表"
                WHERE "回访考核薪资" IS NOT NULL AND "回访考核薪资" >= 10000
            ''')).scalar()
            print(f"\n薪资>=10000的记录数: {result}")
            
        else:
            print("  ❌ 表不存在!")
            
    finally:
        db.close()


def check_class_employment_summary_data():
    """检查 QT班级就业信息汇总表 中的数据"""
    print("\n" + "="*80)
    print("检查 QT班级就业信息汇总表 (班级就业汇总数据源)")
    print("="*80)
    
    db = next(get_teaching_quality_db())
    try:
        # 检查表是否存在
        inspector = inspect(db.bind)
        tables = inspector.get_table_names(schema='teaching_quality')
        
        if 'QT班级就业信息汇总表' in tables:
            # 检查总记录数
            result = db.execute(text('SELECT COUNT(*) FROM teaching_quality."QT班级就业信息汇总表"')).scalar()
            print(f"\n总记录数: {result}")
            
            # 检查校区分布
            result = db.execute(text('''
                SELECT "校区名称", COUNT(*) as count 
                FROM teaching_quality."QT班级就业信息汇总表" 
                GROUP BY "校区名称"
            ''')).fetchall()
            print(f"\n按校区分布:")
            for row in result:
                print(f"  {row[0]}: {row[1]} 条")
            
            # 检查测试校区的数据
            result = db.execute(text('''
                SELECT "校区名称", "年份", "班级名称", "班主任", "实际就业人数", "实际平均薪资"
                FROM teaching_quality."QT班级就业信息汇总表"
                WHERE "校区名称" LIKE '%测试%' OR "校区名称" = '测试'
                LIMIT 10
            ''')).fetchall()
            print(f"\n测试校区的数据样例:")
            for row in result:
                print(f"  校区: {row[0]}, 年份: {row[1]}, 班级: {row[2]}, 班主任: {row[3]}, 就业人数: {row[4]}, 平均薪资: {row[5]}")
            
            # 检查2025年的数据
            result = db.execute(text('''
                SELECT "校区名称", "年份", COUNT(*) as count
                FROM teaching_quality."QT班级就业信息汇总表"
                WHERE "年份" = 2025
                GROUP BY "校区名称", "年份"
            ''')).fetchall()
            print(f"\n2025年的数据分布:")
            for row in result:
                print(f"  {row[0]} ({row[1]}年): {row[2]} 条")
                
        else:
            print("  ❌ 表不存在!")
            
    finally:
        db.close()


def check_teacher_employment_summary():
    """检查班主任就业汇总能否获取数据"""
    print("\n" + "="*80)
    print("检查班主任就业汇总API的数据源")
    print("="*80)
    
    db = next(get_teaching_quality_db())
    try:
        # 检查班级列表
        result = db.execute(text('''
            SELECT "校区", "班级名称", "班主任", "专业", "学制"
            FROM teaching_quality."班级列表"
            WHERE "校区" LIKE '%测试%' OR "校区" = '测试'
            LIMIT 10
        ''')).fetchall()
        print(f"\n班级列表中测试校区的数据:")
        for row in result:
            print(f"  校区: {row[0]}, 班级: {row[1]}, 班主任: {row[2]}, 专业: {row[3]}, 学制: {row[4]}")
            
    finally:
        db.close()


if __name__ == "__main__":
    print("开始检查就业数据...")
    check_employment_stars_data()
    check_class_employment_summary_data()
    check_teacher_employment_summary()
    print("\n" + "="*80)
    print("检查完成")
    print("="*80)
