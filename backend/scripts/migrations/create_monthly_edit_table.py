"""
创建市场部剪辑月度汇报表
"""
import sys
sys.path.insert(0, 'C:/Users/xzw65/Pictures/qm-system/backend')

from app.core.database import engine
from app.models.market.monthly_edit_report import 市场部剪辑月度汇报表
from app.models.market.base import MarketBase

if __name__ == '__main__':
    # 创建表
    MarketBase.metadata.create_all(bind=engine, tables=[市场部剪辑月度汇报表.__table__])
    print("✅ 表创建成功: market.市场部剪辑月度汇报表")
