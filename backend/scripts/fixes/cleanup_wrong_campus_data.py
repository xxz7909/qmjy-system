"""清理班级就业总结表中错误的校区数据"""

# 设置 UTF-8 输出
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from app.core.database import SessionLocal
from sqlalchemy import text

db = SessionLocal()
try:
    print('开始清理错误的校区数据...\n')
    
    # 1. 查询错误的数据
    print('='*80)
    print('1. 查询错误的校区数据（不在config.classes中的校区）')
    print('='*80)
    
    wrong_campus_query = text("""
        SELECT "总结ID", "校区", "班级名称", "年份", "月份"
        FROM academic."班级就业总结表"
        WHERE "校区" NOT IN (
            SELECT DISTINCT campus_name FROM config.classes
        )
        ORDER BY "更新时间" DESC
    """)
    
    wrong_records = db.execute(wrong_campus_query).fetchall()
    
    if not wrong_records:
        print('✅ 没有发现错误的校区数据')
    else:
        print(f'❌ 发现 {len(wrong_records)} 条错误记录:')
        print(f"{'ID':<8} {'校区':<20} {'班级名称':<20} {'年份':<8} {'月份':<8}")
        print('-'*80)
        for row in wrong_records:
            print(f"{row[0]:<8} {row[1]:<20} {row[2]:<20} {row[3]:<8} {row[4]:<8}")
        
        # 2. 删除错误的数据
        print('\n' + '='*80)
        print('2. 删除错误的校区数据')
        print('='*80)
        
        delete_query = text("""
            DELETE FROM academic."班级就业总结表"
            WHERE "校区" NOT IN (
                SELECT DISTINCT campus_name FROM config.classes
            )
        """)
        
        result = db.execute(delete_query)
        db.commit()
        
        print(f'✅ 已删除 {result.rowcount} 条错误记录')
    
    # 3. 查询校区名称不一致的数据（例如"测试"应该是"测试校区"）
    print('\n' + '='*80)
    print('3. 查询校区名称不完整的数据')
    print('='*80)
    
    incomplete_campus_query = text("""
        WITH config_campuses AS (
            SELECT DISTINCT 
                campus_name,
                REGEXP_REPLACE(campus_name, '校区$', '') as campus_base
            FROM config.classes
        )
        SELECT DISTINCT 
            s."校区",
            c.campus_name as "正确校区名称"
        FROM academic."班级就业总结表" s
        LEFT JOIN config_campuses c ON 
            s."校区" = c.campus_base OR 
            s."校区" = c.campus_name
        WHERE s."校区" != c.campus_name
        AND c.campus_name IS NOT NULL
    """)
    
    incomplete_records = db.execute(incomplete_campus_query).fetchall()
    
    if not incomplete_records:
        print('✅ 没有发现校区名称不完整的数据')
    else:
        print(f'❌ 发现 {len(incomplete_records)} 种不完整的校区名称:')
        print(f"{'错误校区名称':<20} {'正确校区名称':<20}")
        print('-'*50)
        for row in incomplete_records:
            print(f"{row[0]:<20} {row[1]:<20}")
        
        # 4. 修复校区名称
        print('\n' + '='*80)
        print('4. 修复校区名称')
        print('='*80)
        
        for row in incomplete_records:
            wrong_name = row[0]
            correct_name = row[1]
            
            update_query = text("""
                UPDATE academic."班级就业总结表"
                SET "校区" = :correct_name
                WHERE "校区" = :wrong_name
            """)
            
            result = db.execute(update_query, {
                'correct_name': correct_name,
                'wrong_name': wrong_name
            })
            
            print(f'✅ 已修复 "{wrong_name}" → "{correct_name}": {result.rowcount} 条记录')
        
        db.commit()
    
    # 5. 验证清理结果
    print('\n' + '='*80)
    print('5. 验证清理结果 - 当前所有校区名称')
    print('='*80)
    
    final_check_query = text("""
        SELECT DISTINCT "校区" 
        FROM academic."班级就业总结表"
        ORDER BY "校区"
    """)
    
    final_campuses = db.execute(final_check_query).fetchall()
    
    print('academic.班级就业总结表 中的校区名称:')
    for row in final_campuses:
        print(f'  - {row[0]}')
    
    print('\nconfig.classes 中的校区名称:')
    config_campuses_query = text("""
        SELECT DISTINCT campus_name 
        FROM config.classes
        ORDER BY campus_name
    """)
    config_campuses = db.execute(config_campuses_query).fetchall()
    for row in config_campuses:
        print(f'  - {row[0]}')
    
    print('\n✅ 清理完成！')
    
finally:
    db.close()
