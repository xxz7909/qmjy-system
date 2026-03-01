"""
数据库迁移脚本：添加咨询师转量相关字段
独立脚本，不依赖项目模块
"""
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# 加载根目录的环境变量
root_dir = os.path.dirname(os.path.dirname(__file__))
load_dotenv(os.path.join(root_dir, '.env.development'))

# 构建数据库连接
DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "qmjy")

DATABASE_URL = f"postgresql+psycopg://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

def migrate():
    """添加咨询师转量相关字段到 咨询量明细表_v2"""
    
    engine = create_engine(DATABASE_URL)
    
    alter_statements = [
        'ALTER TABLE consult."咨询量明细表_v2" ADD COLUMN IF NOT EXISTS "原咨询师" VARCHAR(100)',
        'ALTER TABLE consult."咨询量明细表_v2" ADD COLUMN IF NOT EXISTS "转自咨询师" VARCHAR(100)',
        'ALTER TABLE consult."咨询量明细表_v2" ADD COLUMN IF NOT EXISTS "咨询师转量次数" INTEGER DEFAULT 0',
        'ALTER TABLE consult."咨询量明细表_v2" ADD COLUMN IF NOT EXISTS "转量审批状态" VARCHAR(50)',
        'ALTER TABLE consult."咨询量明细表_v2" ADD COLUMN IF NOT EXISTS "转量审批人" VARCHAR(100)',
        'ALTER TABLE consult."咨询量明细表_v2" ADD COLUMN IF NOT EXISTS "转量审批时间" TIMESTAMP',
        'ALTER TABLE consult."咨询量明细表_v2" ADD COLUMN IF NOT EXISTS "转量审批意见" VARCHAR(500)',
    ]
    
    with engine.connect() as conn:
        for stmt in alter_statements:
            try:
                conn.execute(text(stmt))
                print(f'OK: {stmt}')
            except Exception as e:
                print(f'ERROR: {stmt}')
                print(f'  {e}')
        conn.commit()
        print('\n数据库迁移完成!')

if __name__ == "__main__":
    migrate()
