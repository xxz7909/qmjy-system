import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy import create_engine, text
from app.core.config import settings

def main():
    engine = create_engine(settings.DATABASE_URL)
    
    fields_to_check = ['县办', '乡办', '信息员']
    
    with engine.connect() as conn:
        # 检查字段是否存在
        for field in fields_to_check:
            result = conn.execute(text("""
                SELECT column_name 
                FROM information_schema.columns 
                WHERE table_schema = 'consult' 
                  AND table_name = '咨询量明细表_v2' 
                  AND column_name = :field_name
            """), {'field_name': field})
            
            exists = result.fetchone()
            
            if exists:
                print(f"字段 '{field}' 已存在")
            else:
                print(f"字段 '{field}' 不存在，正在添加...")
                try:
                    # 添加字段
                    conn.execute(text(f'ALTER TABLE consult."咨询量明细表_v2" ADD COLUMN "{field}" VARCHAR(50)'))
                    conn.execute(text(f"COMMENT ON COLUMN consult.\"咨询量明细表_v2\".\"{field}\" IS '{field}'"))
                    conn.commit()
                    print(f"✓ 成功添加字段: {field}")
                except Exception as e:
                    print(f"✗ 添加字段 '{field}' 失败: {e}")
                    conn.rollback()
    
    print("\n迁移完成！")

if __name__ == "__main__":
    main()

