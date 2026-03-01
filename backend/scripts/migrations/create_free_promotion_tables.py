"""
创建市场部免费推广日度数据表
运行此脚本以创建所需的数据库表
"""
import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.core.database import engine
from app.models.market.free_promotion_daily import (
    市场部免费推广社交新媒体日度数据表,
    市场部免费推广问答日度数据表,
    市场部免费推广分类信息日度数据表,
    市场部免费推广地图日度数据表,
    市场部免费推广微信平台日度数据表,
    市场部免费推广视频日度数据表,
)


def create_tables():
    """创建所有免费推广日度数据表"""
    try:
        print("开始创建市场部免费推广日度数据表...")
        
        # 创建所有表
        tables = [
            市场部免费推广社交新媒体日度数据表,
            市场部免费推广问答日度数据表,
            市场部免费推广分类信息日度数据表,
            市场部免费推广地图日度数据表,
            市场部免费推广微信平台日度数据表,
            市场部免费推广视频日度数据表,
        ]
        
        for table in tables:
            table.__table__.create(engine, checkfirst=True)
            print(f"✓ 创建表: {table.__tablename__}")
        
        print("\n所有表创建成功！")
        
    except Exception as e:
        print(f"\n创建表时出错: {e}")
        raise


if __name__ == '__main__':
    create_tables()
