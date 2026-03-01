import sys
import os
import logging
from sqlalchemy import text, create_engine

# 添加 backend 目录到 sys.path，以便导入 app 模块
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.config import settings

# 配置日志
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

def clear_consult_data():
    """
    清空咨询量相关数据表
    """
    logger.info("开始清空咨询量数据表...")
    
    try:
        engine = create_engine(settings.DATABASE_URL)
        
        with engine.connect() as connection:
            with connection.begin():
                # 使用 TRUNCATE 清空表并重置序列，CASCADE 会级联删除依赖数据
                # 注意：表名包含中文，需要使用双引号
                logger.info("正在清空 consult.咨询量明细表_v2 ...")
                connection.execute(text('TRUNCATE TABLE consult."咨询量明细表_v2" RESTART IDENTITY CASCADE;'))
                
                logger.info("正在清空 consult.咨询量主表 ...")
                connection.execute(text('TRUNCATE TABLE consult."咨询量主表" RESTART IDENTITY CASCADE;'))
                
        logger.info("数据清空完成！")
        
    except Exception as e:
        logger.error(f"清空数据失败: {e}")
        sys.exit(1)

if __name__ == "__main__":
    confirm = input("警告：此操作将永久删除咨询量所有数据！确定要继续吗？(y/n): ")
    if confirm.lower() == 'y':
        clear_consult_data()
    else:
        print("操作已取消。")
