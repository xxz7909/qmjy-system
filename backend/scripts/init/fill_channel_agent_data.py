"""
为河北盛邦校区的渠道数据填充渠道代理名称
"""
import sys
import os

# 添加backend目录到路径
backend_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, backend_dir)

from sqlalchemy import text, create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import random

# 加载环境变量
load_dotenv(os.path.join(backend_dir, ".env.development"))

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 渠道代理名单
CHANNEL_AGENTS = [
    "张经理", "李代理", "王总监", "刘经理", "陈代理",
    "赵总监", "孙经理", "周代理", "吴总监", "郑经理",
    "冯代理", "褚总监", "卫经理", "蒋代理", "沈总监"
]

def fill_channel_agent():
    db = SessionLocal()
    try:
        # 先查询表的主键列名
        col_query = text("""
            SELECT column_name FROM information_schema.columns 
            WHERE table_schema = 'consult' AND table_name = '咨询量明细表_v2'
            ORDER BY ordinal_position LIMIT 5
        """)
        cols = db.execute(col_query).fetchall()
        print("前5列:", [c[0] for c in cols])
        
        # 使用ctid作为唯一标识
        query = text("""
            SELECT ctid FROM consult."咨询量明细表_v2"
            WHERE 校区 = '河北盛邦校区' 
            AND 量来源 = '渠道'
            AND (渠道代理 IS NULL OR 渠道代理 = '')
        """)
        result = db.execute(query)
        rows = result.fetchall()
        
        print(f"找到 {len(rows)} 条需要填充渠道代理的记录")
        
        if len(rows) == 0:
            print("没有需要更新的记录")
            return
        
        # 批量更新
        updated = 0
        for row in rows:
            ctid = row[0]
            agent = random.choice(CHANNEL_AGENTS)
            
            update_query = text("""
                UPDATE consult."咨询量明细表_v2"
                SET 渠道代理 = :agent
                WHERE ctid = :ctid
            """)
            db.execute(update_query, {"agent": agent, "ctid": ctid})
            updated += 1
        
        db.commit()
        print(f"成功更新 {updated} 条记录")
        
        # 验证结果
        verify_query = text("""
            SELECT 渠道代理, COUNT(*) as cnt
            FROM consult."咨询量明细表_v2"
            WHERE 校区 = '河北盛邦校区' 
            AND 量来源 = '渠道'
            AND 渠道代理 IS NOT NULL
            GROUP BY 渠道代理
            ORDER BY cnt DESC
        """)
        result = db.execute(verify_query)
        print("\n渠道代理分布:")
        for row in result:
            print(f"  {row[0]}: {row[1]}条")
            
    except Exception as e:
        print(f"错误: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    fill_channel_agent()
