"""
初始化咨询师月度计划数据表
"""
import os
import sys

# 添加项目根目录到路径
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

from dotenv import load_dotenv

# 加载环境变量
env_file = os.path.join(current_dir, '.env.development')
if os.path.exists(env_file):
    load_dotenv(env_file)
else:
    load_dotenv(os.path.join(current_dir, '.env'))

from sqlalchemy import create_engine, text
from app.models.consult.consultant_monthly_plan import 咨询师月度计划数据

def init_consultant_plan_table():
    """初始化咨询师月度计划数据表"""
    database_url = os.getenv('DATABASE_URL')
    
    if not database_url:
        print("错误: DATABASE_URL 环境变量未设置")
        return False
    
    print(f"连接数据库...")
    
    engine = create_engine(database_url)
    
    try:
        # 检查 consult schema 是否存在
        with engine.connect() as conn:
            result = conn.execute(text("SELECT schema_name FROM information_schema.schemata WHERE schema_name = 'consult'"))
            if not result.fetchone():
                print("创建 consult schema...")
                conn.execute(text("CREATE SCHEMA IF NOT EXISTS consult"))
                conn.commit()
        
        # 创建表
        print("创建咨询师月度计划数据表...")
        咨询师月度计划数据.__table__.create(engine, checkfirst=True)
        
        print("✓ 表创建成功!")
        
        # 验证表是否存在
        with engine.connect() as conn:
            result = conn.execute(text("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'consult' 
                AND table_name = '咨询师月度计划数据'
            """))
            if result.fetchone():
                print("✓ 表验证成功!")
            else:
                print("✗ 表验证失败!")
                return False
        
        return True
        
    except Exception as e:
        print(f"错误: {e}")
        return False
    finally:
        engine.dispose()


if __name__ == "__main__":
    success = init_consultant_plan_table()
    sys.exit(0 if success else 1)
