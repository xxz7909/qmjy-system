from app.core.database import SessionLocal
from sqlalchemy import text

session = SessionLocal()
result = session.execute(text("SELECT tablename FROM pg_tables WHERE schemaname = 'market' AND tablename = '市场部视频制作明细表'")).fetchone()
print('✓ Table exists!' if result else '✗ NOT found')
session.close()
