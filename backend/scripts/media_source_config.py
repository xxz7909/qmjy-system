"""
媒体来源配置 导入/导出脚本
用于初始化或迁移媒体来源配置数据

使用方法：
    # 导出当前配置到JSON文件（默认 media_source_config.json）
    python scripts/media_source_config.py export
    python scripts/media_source_config.py export custom_config.json
    
    # 从JSON文件导入配置（会清空现有数据）
    python scripts/media_source_config.py import
    python scripts/media_source_config.py import custom_config.json
    
    # 初始化默认配置（会清空现有数据）
    python scripts/media_source_config.py init
    
    # 查看当前配置
    python scripts/media_source_config.py show
    
    # 查看JSON文件内容
    python scripts/media_source_config.py preview custom_config.json
"""

import sys
import os
import json
from pathlib import Path
from typing import Optional, List

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from datetime import datetime
from sqlalchemy import text
from app.core.database import SessionLocal, engine, ensure_required_schemas
from app.models.media_source_config import MediaCategory, MediaSource, MediaDetail



# 配置文件路径
CONFIG_FILE = Path(__file__).parent / "media_source_config.json"


def ensure_media_source_tables() -> None:
    """Ensure config schema and media source tables exist."""
    ensure_required_schemas()
    MediaCategory.metadata.create_all(
        bind=engine,
        tables=[MediaCategory.__table__, MediaSource.__table__, MediaDetail.__table__],
        checkfirst=True,
    )


def get_config_file_path(filename: Optional[str] = None) -> Path:
    """获取配置文件路径"""
    if filename:
        # 如果提供了文件名，检查是否是绝对路径
        path = Path(filename)
        if path.is_absolute():
            return path
        # 否则相对于脚本目录
        return Path(__file__).parent / filename
    return CONFIG_FILE


def export_config(output_file: Optional[str] = None):
    """导出当前配置到JSON文件"""
    ensure_media_source_tables()
    config_path = get_config_file_path(output_file)
    db = SessionLocal()
    try:
        categories = db.query(MediaCategory).order_by(
            MediaCategory.sort_order, MediaCategory.id
        ).all()
        
        result = []
        for cat in categories:
            cat_data = {
                "name": cat.name,
                "description": cat.description,
                "sort_order": cat.sort_order,
                "is_active": cat.is_active,
                "media_sources": []
            }
            
            for src in sorted(cat.media_sources, key=lambda x: (x.sort_order, x.id)):
                src_data = {
                    "name": src.name,
                    "description": src.description,
                    "sort_order": src.sort_order,
                    "is_active": src.is_active,
                    "media_details": []
                }
                
                for detail in sorted(src.media_details, key=lambda x: (x.sort_order, x.id)):
                    src_data["media_details"].append({
                        "name": detail.name,
                        "description": detail.description,
                        "sort_order": detail.sort_order,
                        "is_active": detail.is_active
                    })
                    
                cat_data["media_sources"].append(src_data)
            result.append(cat_data)
        
        with open(config_path, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 配置已导出到: {config_path}")
        print(f"   共 {len(result)} 个量来源")
        
    finally:
        db.close()


def import_config(config_data: Optional[List] = None, clear_existing: bool = True, input_file: Optional[str] = None):
    """从配置导入数据
    
    Args:
        config_data: 配置数据列表，如果为None则从文件读取
        clear_existing: 是否清空现有数据
        input_file: JSON配置文件路径，如果config_data为None则从此文件读取
    """
    if config_data is None:
        config_path = get_config_file_path(input_file)
        if not config_path.exists():
            print(f"❌ 配置文件不存在: {config_path}")
            return False
        
        print(f"📂 从文件读取配置: {config_path}")
        with open(config_path, "r", encoding="utf-8") as f:
            config_data = json.load(f)
    
    ensure_media_source_tables()
    db = SessionLocal()
    try:
        if clear_existing:
            # 清空现有数据（级联删除）
            db.execute(text("DELETE FROM config.media_details"))
            db.execute(text("DELETE FROM config.media_sources"))
            db.execute(text("DELETE FROM config.media_categories"))
            db.commit()
            print("🗑️  已清空现有配置")
        
        # 导入数据
        total_categories = 0
        total_sources = 0
        total_details = 0
        
        for cat_data in config_data:
            category = MediaCategory(
                name=cat_data["name"],
                description=cat_data.get("description"),
                sort_order=cat_data.get("sort_order", 0),
                is_active=cat_data.get("is_active", True),
            )
            db.add(category)
            db.flush()
            total_categories += 1
            
            for src_data in cat_data.get("media_sources", []):
                source = MediaSource(
                    media_category_id=category.id,
                    name=src_data["name"],
                    description=src_data.get("description"),
                    sort_order=src_data.get("sort_order", 0),
                    is_active=src_data.get("is_active", True),
                )
                db.add(source)
                db.flush()
                total_sources += 1
                
                for detail_data in src_data.get("media_details", []):
                    detail = MediaDetail(
                        media_source_id=source.id,
                        name=detail_data["name"],
                        description=detail_data.get("description"),
                        sort_order=detail_data.get("sort_order", 0),
                        is_active=detail_data.get("is_active", True),
                    )
                    db.add(detail)
                    total_details += 1
        
        db.commit()
        
        print(f"✅ 配置导入成功!")
        print(f"   量来源(一级): {total_categories}")
        print(f"   媒体来源(二级): {total_sources}")
        print(f"   细分媒体(三级): {total_details}")
        
        return True
        
    except Exception as e:
        db.rollback()
        print(f"❌ 导入失败: {e}")
        return False
    finally:
        db.close()


def init_default():
    """初始化默认配置"""
    print("📝 初始化默认媒体来源配置...")
    return import_config(DEFAULT_CONFIG, clear_existing=True)


def show_config():
    """显示当前配置（树形结构）"""
    db = SessionLocal()
    try:
        categories = db.query(MediaCategory).order_by(
            MediaCategory.sort_order, MediaCategory.id
        ).all()
        
        if not categories:
            print("⚠️  当前没有配置数据")
            return
        
        print("\n📊 当前媒体来源配置：")
        print("=" * 50)
        
        for cat in categories:
            status = "✓" if cat.is_active else "✗"
            print(f"\n[{status}] {cat.name}")
            
            for src in sorted(cat.media_sources, key=lambda x: (x.sort_order, x.id)):
                status = "✓" if src.is_active else "✗"
                print(f"    [{status}] {src.name}")
                
                for detail in sorted(src.media_details, key=lambda x: (x.sort_order, x.id)):
                    status = "✓" if detail.is_active else "✗"
                    print(f"        [{status}] {detail.name}")
        
        print("\n" + "=" * 50)
        
    finally:
        db.close()


def preview_json_file(input_file: Optional[str] = None):
    """预览JSON配置文件内容（树形结构）"""
    config_path = get_config_file_path(input_file)
    
    if not config_path.exists():
        print(f"❌ 配置文件不存在: {config_path}")
        return
    
    with open(config_path, "r", encoding="utf-8") as f:
        config_data = json.load(f)
    
    if not config_data:
        print("⚠️  配置文件为空")
        return
    
    print(f"\n📂 配置文件: {config_path}")
    print("=" * 50)
    
    total_categories = 0
    total_sources = 0
    total_details = 0
    
    for cat in config_data:
        status = "✓" if cat.get("is_active", True) else "✗"
        print(f"\n[{status}] {cat['name']}")
        total_categories += 1
        
        for src in cat.get("media_sources", []):
            status = "✓" if src.get("is_active", True) else "✗"
            print(f"    [{status}] {src['name']}")
            total_sources += 1
            
            for detail in src.get("media_details", []):
                status = "✓" if detail.get("is_active", True) else "✗"
                print(f"        [{status}] {detail['name']}")
                total_details += 1
    
    print("\n" + "=" * 50)
    print(f"📊 统计: 量来源(一级): {total_categories}, 媒体来源(二级): {total_sources}, 细分媒体(三级): {total_details}")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    
    command = sys.argv[1].lower()
    # 获取可选的文件参数
    file_arg = sys.argv[2] if len(sys.argv) > 2 else None
    
    if command == "export":
        export_config(file_arg)
    elif command == "import":
        if file_arg:
            config_path = get_config_file_path(file_arg)
            if not config_path.exists():
                print(f"❌ 配置文件不存在: {config_path}")
                return
            # 先预览
            preview_json_file(file_arg)
            confirm = input(f"\n⚠️  确认从 {config_path} 导入配置？这将清空现有数据 (y/n): ")
            if confirm.lower() == "y":
                import_config(input_file=file_arg)
            else:
                print("已取消")
        else:
            import_config()
    elif command == "init":
        confirm = input("⚠️  这将清空现有配置并导入默认数据，确认继续？(y/n): ")
        if confirm.lower() == "y":
            init_default()
        else:
            print("已取消")
    elif command == "show":
        show_config()
    elif command == "preview":
        preview_json_file(file_arg)
    else:
        print(f"未知命令: {command}")
        print(__doc__)


if __name__ == "__main__":
    main()
