"""
初始化咨询次数字段
根据对象ID和登记日期，自动计算每条记录的咨询次数
"""
import sys
sys.path.insert(0, '.')

from sqlalchemy import text
from app.core.database import engine

def init_consultation_count():
    """初始化咨询次数"""
    with engine.connect() as conn:
        # 1. 查看当前数据状态
        result = conn.execute(text('''
            SELECT 
                COUNT(*) as total,
                SUM(CASE WHEN "咨询次数" IS NULL THEN 1 ELSE 0 END) as null_count,
                SUM(CASE WHEN "咨询次数" = 1 THEN 1 ELSE 0 END) as count_1
            FROM consult."咨询量明细表_v2"
        '''))
        row = result.fetchone()
        print(f'总记录数: {row[0]}, 咨询次数为空: {row[1]}, 咨询次数=1: {row[2]}')
        
        # 2. 查看有多少记录有对象ID
        result = conn.execute(text('''
            SELECT 
                COUNT(*) as total,
                SUM(CASE WHEN "对象ID" IS NOT NULL THEN 1 ELSE 0 END) as has_object_id
            FROM consult."咨询量明细表_v2"
        '''))
        row = result.fetchone()
        print(f'有对象ID的记录: {row[1]} / {row[0]}')
        
        # 3. 使用窗口函数计算咨询次数
        # 按对象ID分组，按登记日期和记录ID排序，计算行号作为咨询次数
        result = conn.execute(text('''
            UPDATE consult."咨询量明细表_v2" AS t
            SET "咨询次数" = subq.row_num
            FROM (
                SELECT 
                    "记录ID",
                    ROW_NUMBER() OVER (
                        PARTITION BY "对象ID" 
                        ORDER BY "登记日期" ASC, "记录ID" ASC
                    ) as row_num
                FROM consult."咨询量明细表_v2"
                WHERE "对象ID" IS NOT NULL
            ) AS subq
            WHERE t."记录ID" = subq."记录ID"
        '''))
        conn.commit()
        updated_count = result.rowcount
        print(f'更新了 {updated_count} 条记录的咨询次数')
        
        # 4. 对于没有对象ID的记录，咨询次数设为1
        result = conn.execute(text('''
            UPDATE consult."咨询量明细表_v2"
            SET "咨询次数" = 1
            WHERE "对象ID" IS NULL AND ("咨询次数" IS NULL OR "咨询次数" != 1)
        '''))
        conn.commit()
        print(f'设置了 {result.rowcount} 条无对象ID记录的咨询次数为1')
        
        # 5. 验证结果
        result = conn.execute(text('''
            SELECT 
                "咨询次数",
                COUNT(*) as cnt
            FROM consult."咨询量明细表_v2"
            GROUP BY "咨询次数"
            ORDER BY "咨询次数"
        '''))
        print('\n咨询次数分布:')
        for row in result:
            print(f'  咨询次数={row[0]}: {row[1]}条')

if __name__ == '__main__':
    init_consultation_count()
    print('\n咨询次数初始化完成!')
