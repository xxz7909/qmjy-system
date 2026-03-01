"""
更新 市场部网络合作伙伴月度计划表，添加 partner 字段
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy import create_engine, text
from app.core.config import settings

def update_table():
    """添加 partner 列到表中"""
    engine = create_engine(settings.DATABASE_URL)
    
    with engine.connect() as conn:
        # 检查列是否存在
        check_sql = text("""
            SELECT column_name 
            FROM information_schema.columns 
            WHERE table_schema = 'market' 
            AND table_name = '市场部网络合作伙伴月度计划表' 
            AND column_name = 'partner'
        """)
        result = conn.execute(check_sql)
        if result.fetchone():
            print("partner 列已存在，跳过")
            return
        
        # 添加列
        add_column_sql = text("""
            ALTER TABLE market."市场部网络合作伙伴月度计划表" 
            ADD COLUMN partner VARCHAR(50) DEFAULT '' NOT NULL
        """)
        conn.execute(add_column_sql)
        
        # 删除旧的唯一约束（如果存在）
        try:
            drop_constraint_sql = text("""
                ALTER TABLE market."市场部网络合作伙伴月度计划表" 
                DROP CONSTRAINT IF EXISTS uq_network_partner_plan_year_month_campus
            """)
            conn.execute(drop_constraint_sql)
        except Exception as e:
            print(f"删除旧约束时出错（可能不存在）: {e}")
        
        # 添加新的唯一约束（包含 partner）
        try:
            add_constraint_sql = text("""
                ALTER TABLE market."市场部网络合作伙伴月度计划表" 
                ADD CONSTRAINT uq_network_partner_plan_year_month_campus_partner 
                UNIQUE (year, month, campus, partner)
            """)
            conn.execute(add_constraint_sql)
        except Exception as e:
            print(f"添加新约束时出错（可能已存在）: {e}")
        
        # 添加索引
        try:
            add_index_sql = text("""
                CREATE INDEX IF NOT EXISTS idx_network_partner_plan_partner 
                ON market."市场部网络合作伙伴月度计划表" (partner)
            """)
            conn.execute(add_index_sql)
        except Exception as e:
            print(f"添加索引时出错: {e}")
        
        conn.commit()
        print("成功添加 partner 列和相关约束/索引")

if __name__ == "__main__":
    update_table()
