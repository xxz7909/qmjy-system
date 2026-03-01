"""
创建月度计划数据表
"""
import sys
sys.path.insert(0, '.')

from app.core.database import engine
from app.models.market.monthly_plan_data import (
    市场部网络合作伙伴月度计划表,
    市场部口碑月度计划表,
    市场部免费推广月度计划表,
)
from app.models.market.base import MarketBase

print("开始创建表...")
try:
    MarketBase.metadata.create_all(
        bind=engine, 
        tables=[
            市场部网络合作伙伴月度计划表.__table__,
            市场部口碑月度计划表.__table__,
            市场部免费推广月度计划表.__table__,
        ]
    )
    print("✓ 表创建成功!")
except Exception as e:
    print(f"✗ 创建失败: {e}")
