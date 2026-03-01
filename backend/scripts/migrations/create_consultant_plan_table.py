"""
直接使用psycopg2创建咨询师月度计划数据表
"""
import os
import sys
from dotenv import load_dotenv

# 加载环境变量 - 先尝试根目录
root_env = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '.env.development')
if os.path.exists(root_env):
    load_dotenv(root_env)
else:
    load_dotenv('.env.production')

import psycopg2

# 构建数据库连接
db_host = os.getenv('DB_HOST', 'localhost')
db_port = os.getenv('DB_PORT', '5432')
db_user = os.getenv('DB_USER', 'postgres')
db_password = os.getenv('DB_PASSWORD', '')
db_name = os.getenv('DB_NAME', 'qmjy')

print(f"连接数据库: {db_host}:{db_port}/{db_name}")

conn = psycopg2.connect(
    host=db_host,
    port=db_port,
    user=db_user,
    password=db_password,
    database=db_name
)
cur = conn.cursor()

# 创建表
sql = """
CREATE TABLE IF NOT EXISTS consult."咨询师月度计划数据" (
    "记录ID" SERIAL PRIMARY KEY,
    "年份" INTEGER NOT NULL,
    "月份" INTEGER NOT NULL CHECK ("月份" >= 1 AND "月份" <= 12),
    "校区" VARCHAR(50) NOT NULL,
    "咨询师" VARCHAR(50) NOT NULL,
    "计划收入" NUMERIC(15, 2) DEFAULT 0,
    "计划招生" INTEGER DEFAULT 0,
    "创建人ID" INTEGER,
    "创建人姓名" VARCHAR(50),
    "创建时间" TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    "更新时间" TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_consultant_plan UNIQUE ("年份", "月份", "校区", "咨询师")
);

CREATE INDEX IF NOT EXISTS idx_consultant_plan_year_campus_month 
ON consult."咨询师月度计划数据" ("年份", "校区", "月份");

CREATE INDEX IF NOT EXISTS idx_consultant_plan_year_campus_consultant 
ON consult."咨询师月度计划数据" ("年份", "校区", "咨询师");
"""

try:
    cur.execute(sql)
    conn.commit()
    print('表创建成功!')
    
    # 验证
    cur.execute("""
        SELECT table_name FROM information_schema.tables 
        WHERE table_schema = 'consult' AND table_name = '咨询师月度计划数据'
    """)
    if cur.fetchone():
        print('表验证成功!')
except Exception as e:
    print(f'错误: {e}')
finally:
    cur.close()
    conn.close()
