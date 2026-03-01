"""
网络咨询师报表数据库初始化脚本

用于测试和初始化网络咨询师A组和B组聊出率表
"""

import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(project_root))

from sqlalchemy import create_engine, text
from app.core.config import settings
from app.models.market.base import MarketBase
from app.models.market.network_consultant_chat_rate import (
    网络咨询师A组聊出率表,
    网络咨询师B组聊出率表,
)


def init_network_consultant_tables():
    """初始化网络咨询师报表相关表"""
    print("=" * 60)
    print("开始初始化网络咨询师报表数据库表...")
    print("=" * 60)
    
    try:
        # 创建数据库引擎
        engine = create_engine(
            settings.DATABASE_URL,
            pool_pre_ping=True,
            echo=True,  # 打印SQL语句
        )
        
        # 确保 market schema 存在
        print("\n[步骤1] 确保 market schema 存在...")
        with engine.begin() as conn:
            conn.execute(text('CREATE SCHEMA IF NOT EXISTS market'))
        print("[成功] market schema 已就绪")
        
        # 创建表
        print("\n[步骤2] 创建网络咨询师报表相关表...")
        MarketBase.metadata.create_all(
            bind=engine,
            tables=[
                网络咨询师A组聊出率表.__table__,
                网络咨询师B组聊出率表.__table__,
            ]
        )
        print("[成功] 表创建完成")
        
        # 验证表是否创建成功
        print("\n[步骤3] 验证表是否创建成功...")
        with engine.begin() as conn:
            # 检查A组表
            result_a = conn.execute(text("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'market' 
                AND table_name = '网络咨询师A组聊出率表'
            """))
            if result_a.fetchone():
                print("[成功] 网络咨询师A组聊出率表 创建成功")
            else:
                print("[失败] 网络咨询师A组聊出率表 未找到")
            
            # 检查B组表
            result_b = conn.execute(text("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'market' 
                AND table_name = '网络咨询师B组聊出率表'
            """))
            if result_b.fetchone():
                print("[成功] 网络咨询师B组聊出率表 创建成功")
            else:
                print("[失败] 网络咨询师B组聊出率表 未找到")
            
            # 显示表结构
            print("\n[步骤4] 显示表结构...")
            print("\n--- 网络咨询师A组聊出率表 结构 ---")
            columns_a = conn.execute(text("""
                SELECT column_name, data_type, is_nullable, column_default
                FROM information_schema.columns
                WHERE table_schema = 'market' 
                AND table_name = '网络咨询师A组聊出率表'
                ORDER BY ordinal_position
            """))
            for col in columns_a:
                print(f"  {col[0]}: {col[1]} (nullable: {col[2]})")
            
            print("\n--- 网络咨询师B组聊出率表 结构 ---")
            columns_b = conn.execute(text("""
                SELECT column_name, data_type, is_nullable, column_default
                FROM information_schema.columns
                WHERE table_schema = 'market' 
                AND table_name = '网络咨询师B组聊出率表'
                ORDER BY ordinal_position
            """))
            for col in columns_b:
                print(f"  {col[0]}: {col[1]} (nullable: {col[2]})")
        
        print("\n" + "=" * 60)
        print("[完成] 网络咨询师报表数据库表初始化完成！")
        print("=" * 60)
        return True
        
    except Exception as e:
        print(f"\n[错误] 初始化失败: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = init_network_consultant_tables()
    sys.exit(0 if success else 1)

