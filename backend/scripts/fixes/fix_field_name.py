"""修正字段名：注款 -> 注册"""
import sys
sys.path.insert(0, '.')

from sqlalchemy import text
from app.core.database import SessionLocal

def fix_field_name():
    db = SessionLocal()
    try:
        # 重命名字段
        db.execute(text('ALTER TABLE consult."咨询量明细表_v2" RENAME COLUMN "注款" TO "注册"'))
        # 更新注释
        db.execute(text("COMMENT ON COLUMN consult.\"咨询量明细表_v2\".\"注册\" IS '注册金额'"))
        db.commit()
        print("字段名已修正为：注册")
    except Exception as e:
        db.rollback()
        print(f"错误: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    fix_field_name()
