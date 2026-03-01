"""
为 media_sources 和 media_details 表添加 is_important 字段

使用方法：
    python scripts/add_is_important_field.py
"""

import sys
from pathlib import Path

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from sqlalchemy import text
from app.core.database import SessionLocal


def add_is_important_fields():
    """添加 is_important 字段到 media_sources 和 media_details 表"""
    db = SessionLocal()
    
    try:
        print("🔍 检查字段是否已存在...")
        
        # 检查 media_sources 表
        result = db.execute(text("""
            SELECT column_name 
            FROM information_schema.columns 
            WHERE table_schema = 'config' 
            AND table_name = 'media_sources' 
            AND column_name = 'is_important'
        """))
        media_sources_has_field = result.fetchone() is not None
        
        # 检查 media_details 表
        result = db.execute(text("""
            SELECT column_name 
            FROM information_schema.columns 
            WHERE table_schema = 'config' 
            AND table_name = 'media_details' 
            AND column_name = 'is_important'
        """))
        media_details_has_field = result.fetchone() is not None
        
        # 添加 media_sources.is_important 字段
        if not media_sources_has_field:
            print("📝 为 config.media_sources 表添加 is_important 字段...")
            db.execute(text("""
                ALTER TABLE config.media_sources 
                ADD COLUMN is_important BOOLEAN NOT NULL DEFAULT FALSE
            """))
            db.execute(text("""
                COMMENT ON COLUMN config.media_sources.is_important 
                IS '是否重要来源（在统计表中单独显示列）'
            """))
            print("✅ config.media_sources.is_important 字段添加成功")
        else:
            print("ℹ️  config.media_sources.is_important 字段已存在，跳过")
        
        # 添加 media_details.is_important 字段
        if not media_details_has_field:
            print("📝 为 config.media_details 表添加 is_important 字段...")
            db.execute(text("""
                ALTER TABLE config.media_details 
                ADD COLUMN is_important BOOLEAN NOT NULL DEFAULT FALSE
            """))
            db.execute(text("""
                COMMENT ON COLUMN config.media_details.is_important 
                IS '是否重要来源（在统计表中单独显示列）'
            """))
            print("✅ config.media_details.is_important 字段添加成功")
        else:
            print("ℹ️  config.media_details.is_important 字段已存在，跳过")
        
        db.commit()
        
        if not media_sources_has_field or not media_details_has_field:
            print("\n✅ 字段添加完成！现在可以运行导入配置命令了：")
            print("   python scripts/media_source_config.py import")
        else:
            print("\n✅ 所有字段都已存在，无需修改")
            
    except Exception as e:
        db.rollback()
        print(f"\n❌ 操作失败: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    print("=" * 60)
    print("添加 is_important 字段到媒体来源配置表")
    print("=" * 60)
    add_is_important_fields()

