"""添加 unsubmitted_count 字段到 class_assignment_grades 表"""
import sys
sys.path.insert(0, '.')

from sqlalchemy import create_engine, text
from app.core.config import settings

engine = create_engine(settings.DATABASE_URL)

with engine.connect() as conn:
    # 添加字段（如果不存在）
    conn.execute(text("""
        ALTER TABLE academic.class_assignment_grades 
        ADD COLUMN IF NOT EXISTS unsubmitted_count INTEGER NOT NULL DEFAULT 0
    """))
    
    # 更新现有记录
    conn.execute(text("""
        UPDATE academic.class_assignment_grades 
        SET unsubmitted_count = expected_submit - actual_submit 
        WHERE unsubmitted_count = 0
    """))
    
    conn.commit()
    print("✓ 字段 unsubmitted_count 添加成功并更新现有数据")
