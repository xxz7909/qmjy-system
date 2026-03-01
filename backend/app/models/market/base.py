from sqlalchemy import MetaData
from sqlalchemy.ext.declarative import declarative_base

# 设置 market schema 的 metadata
market_metadata = MetaData(schema='market')
MarketBase = declarative_base(metadata=market_metadata)










































