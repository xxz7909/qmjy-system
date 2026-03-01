import sys
sys.path.insert(0, 'backend')
from sqlalchemy import create_engine, text

engine = create_engine('postgresql+psycopg://postgres:change-me@localhost:5432/qmjy')

sql = """
CREATE TABLE IF NOT EXISTS consult.渠道代理数据 (
    id BIGSERIAL PRIMARY KEY,
    年度 INTEGER NOT NULL,
    校区 VARCHAR(50) NOT NULL,
    月份 INTEGER NOT NULL,
    渠道代理 VARCHAR(50) NOT NULL,
    区域数 VARCHAR(50),
    咨询量 INTEGER,
    上门量 INTEGER,
    订座 INTEGER,
    实际招生 INTEGER,
    退费人数 INTEGER,
    渠道总职数 INTEGER,
    县办 INTEGER,
    乡办 INTEGER,
    信息员 INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uk_channel_agent_data UNIQUE (年度, 校区, 月份, 渠道代理)
);

CREATE INDEX IF NOT EXISTS idx_channel_agent_year_campus 
ON consult.渠道代理数据(年度, 校区);
"""

with engine.begin() as conn:
    conn.execute(text(sql))
    print('✅ 表 consult.渠道代理数据 创建成功')
