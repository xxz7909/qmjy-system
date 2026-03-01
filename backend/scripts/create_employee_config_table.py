"""
创建网络咨询师组别人员配置表
"""

import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from sqlalchemy import create_engine, text
from app.core.config import settings
from app.models.market.network_consultant_chat_rate import 网络咨询师组别人员配置表
from app.models.market.base import MarketBase


def create_employee_config_table():
    """创建网络咨询师组别人员配置表"""
    
    # 创建数据库引擎
    engine = create_engine(settings.SQLALCHEMY_DATABASE_URI)
    
    print("开始创建网络咨询师组别人员配置表...")
    
    try:
        # 创建表
        MarketBase.metadata.create_all(
            bind=engine,
            tables=[网络咨询师组别人员配置表.__table__],
            checkfirst=True
        )
        
        print("✓ 网络咨询师组别人员配置表创建成功")
        
        # 验证表是否创建成功
        with engine.connect() as conn:
            result = conn.execute(text("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'market' 
                AND table_name = '网络咨询师组别人员配置表'
            """))
            
            if result.fetchone():
                print("✓ 表验证成功")
            else:
                print("✗ 表验证失败")
                return False
        
        print("\n表结构创建完成！")
        print("\n说明：")
        print("- 该表用于存储每月A组和B组的网络客服人员配置")
        print("- 支持从员工管理中选择职位为'网络客服'或'客服主管'的人员")
        print("- 配置的人员将显示在对应月份的聊出率表格中")
        
        return True
        
    except Exception as e:
        print(f"✗ 创建表失败: {str(e)}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        engine.dispose()


if __name__ == "__main__":
    success = create_employee_config_table()
    sys.exit(0 if success else 1)

