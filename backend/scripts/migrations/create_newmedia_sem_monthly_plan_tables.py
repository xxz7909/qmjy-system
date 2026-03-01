"""
创建新媒体和SEM月度计划数据表
"""
import sys
sys.path.insert(0, '.')

from app.core.database import engine
from app.models.market.monthly_plan_data import (
    市场部新媒体月度计划表,
    市场部SEM月度计划表,
)


def create_tables():
    """创建新表"""
    try:
        # 创建表
        市场部新媒体月度计划表.__table__.create(engine, checkfirst=True)
        市场部SEM月度计划表.__table__.create(engine, checkfirst=True)
        
        print("成功创建以下表：")
        print("  - 市场部新媒体月度计划表")
        print("  - 市场部SEM月度计划表")
        
    except Exception as e:
        print(f"创建表失败：{e}")
        raise


if __name__ == '__main__':
    create_tables()
