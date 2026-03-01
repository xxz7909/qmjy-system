"""
媒体来源配置 导入/导出脚本
用于初始化或迁移媒体来源配置数据

使用方法：
    # 导出当前配置到JSON文件
    python scripts/media_source_config.py export
    
    # 从JSON文件导入配置（会清空现有数据）
    python scripts/media_source_config.py import
    
    # 初始化默认配置（会清空现有数据）
    python scripts/media_source_config.py init
    
    # 查看当前配置
    python scripts/media_source_config.py show
"""

import sys
import os
import json
from pathlib import Path

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from datetime import datetime
from sqlalchemy import text
from app.core.database import SessionLocal
from app.models.media_source_config import MediaCategory, MediaSource, MediaDetail


# ==================== 默认配置数据 ====================
DEFAULT_CONFIG = [
    {
        "name": "网络",
        "description": "网络推广来源",
        "sort_order": 1,
        "is_active": True,
        "media_sources": [
            {
                "name": "新媒体平台",
                "description": "短视频和社交媒体平台",
                "sort_order": 1,
                "is_active": True,
                "media_details": [
                    {"name": "抖音", "sort_order": 1, "is_active": True},
                    {"name": "快手", "sort_order": 2, "is_active": True},
                    {"name": "微信视频号", "sort_order": 3, "is_active": True},
                    {"name": "小红书", "sort_order": 4, "is_active": True},
                    {"name": "B站", "sort_order": 5, "is_active": True},
                ]
            },
            {
                "name": "常规SEM平台",
                "description": "搜索引擎付费推广",
                "sort_order": 2,
                "is_active": True,
                "media_details": [
                    {"name": "百度推广", "sort_order": 1, "is_active": True},
                    {"name": "中心来电", "sort_order": 2, "is_active": True},
                    {"name": "在线报名/网站留言", "sort_order": 3, "is_active": True},
                    {"name": "百度表单", "sort_order": 4, "is_active": True},
                ]
            },
            {
                "name": "网络合作伙伴",
                "description": "第三方招生平台",
                "sort_order": 3,
                "is_active": True,
                "media_details": [
                    {"name": "百教网", "sort_order": 1, "is_active": True},
                    {"name": "91搜客", "sort_order": 2, "is_active": True},
                    {"name": "知了好学", "sort_order": 3, "is_active": True},
                    {"name": "坦途网", "sort_order": 4, "is_active": True},
                    {"name": "厚学网", "sort_order": 5, "is_active": True},
                ]
            },
            {
                "name": "免费推广",
                "description": "免费渠道推广",
                "sort_order": 4,
                "is_active": True,
                "media_details": [
                    {"name": "社交化媒体", "sort_order": 1, "is_active": True},
                    {"name": "问答", "sort_order": 2, "is_active": True},
                    {"name": "分类信息", "sort_order": 3, "is_active": True},
                    {"name": "地图", "sort_order": 4, "is_active": True},
                    {"name": "视频", "sort_order": 5, "is_active": True},
                ]
            },
        ]
    },
    {
        "name": "渠道",
        "description": "线下渠道合作",
        "sort_order": 2,
        "is_active": True,
        "media_sources": [
            {
                "name": "学校合作",
                "description": "与学校的合作招生",
                "sort_order": 1,
                "is_active": True,
                "media_details": [
                    {"name": "高中合作", "sort_order": 1, "is_active": True},
                    {"name": "中专合作", "sort_order": 2, "is_active": True},
                    {"name": "大专合作", "sort_order": 3, "is_active": True},
                ]
            },
            {
                "name": "企业合作",
                "description": "与企业的合作",
                "sort_order": 2,
                "is_active": True,
                "media_details": [
                    {"name": "企业推荐", "sort_order": 1, "is_active": True},
                    {"name": "人才市场", "sort_order": 2, "is_active": True},
                ]
            },
            {
                "name": "招聘会",
                "description": "各类招聘会",
                "sort_order": 3,
                "is_active": True,
                "media_details": [
                    {"name": "校园招聘会", "sort_order": 1, "is_active": True},
                    {"name": "社会招聘会", "sort_order": 2, "is_active": True},
                ]
            },
        ]
    },
    {
        "name": "口碑",
        "description": "口碑转介绍",
        "sort_order": 3,
        "is_active": True,
        "media_sources": [
            {
                "name": "市场口碑",
                "description": "市场部门口碑",
                "sort_order": 1,
                "is_active": True,
                "media_details": []
            },
            {
                "name": "咨询口碑",
                "description": "咨询部门口碑",
                "sort_order": 2,
                "is_active": True,
                "media_details": []
            },
            {
                "name": "教质口碑",
                "description": "教质部门口碑",
                "sort_order": 3,
                "is_active": True,
                "media_details": []
            },
            {
                "name": "教学口碑",
                "description": "教学部门口碑",
                "sort_order": 4,
                "is_active": True,
                "media_details": []
            },
            {
                "name": "校园口碑",
                "description": "校园口碑",
                "sort_order": 5,
                "is_active": True,
                "media_details": []
            },
            {
                "name": "总部口碑",
                "description": "总部口碑",
                "sort_order": 6,
                "is_active": True,
                "media_details": []
            },
            {
                "name": "其他口碑",
                "description": "其他口碑来源",
                "sort_order": 7,
                "is_active": True,
                "media_details": []
            },
        ]
    },
    {
        "name": "校区新媒体",
        "description": "校区自有新媒体账号",
        "sort_order": 4,
        "is_active": True,
        "media_sources": [
            {
                "name": "校区抖音",
                "description": "校区抖音账号",
                "sort_order": 1,
                "is_active": True,
                "media_details": []
            },
            {
                "name": "校区快手",
                "description": "校区快手账号",
                "sort_order": 2,
                "is_active": True,
                "media_details": []
            },
            {
                "name": "校区微信",
                "description": "校区微信公众号/视频号",
                "sort_order": 3,
                "is_active": True,
                "media_details": []
            },
        ]
    },
    {
        "name": "合作伙伴",
        "description": "合作伙伴转介绍",
        "sort_order": 5,
        "is_active": True,
        "media_sources": [
            {
                "name": "培训机构",
                "description": "其他培训机构转介绍",
                "sort_order": 1,
                "is_active": True,
                "media_details": []
            },
            {
                "name": "中介",
                "description": "招生中介",
                "sort_order": 2,
                "is_active": True,
                "media_details": []
            },
        ]
    },
    {
        "name": "其他",
        "description": "其他来源",
        "sort_order": 6,
        "is_active": True,
        "media_sources": []
    },
]

# 配置文件路径
CONFIG_FILE = Path(__file__).parent / "media_source_config.json"


def export_config():
    """导出当前配置到JSON文件"""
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
        
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 配置已导出到: {CONFIG_FILE}")
        print(f"   共 {len(result)} 个量来源")
        
    finally:
        db.close()


def import_config(config_data: list = None, clear_existing: bool = True):
    """从配置导入数据"""
    if config_data is None:
        if not CONFIG_FILE.exists():
            print(f"❌ 配置文件不存在: {CONFIG_FILE}")
            return False
        
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            config_data = json.load(f)
    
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


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    
    command = sys.argv[1].lower()
    
    if command == "export":
        export_config()
    elif command == "import":
        import_config()
    elif command == "init":
        confirm = input("⚠️  这将清空现有配置并导入默认数据，确认继续？(y/n): ")
        if confirm.lower() == "y":
            init_default()
        else:
            print("已取消")
    elif command == "show":
        show_config()
    else:
        print(f"未知命令: {command}")
        print(__doc__)


if __name__ == "__main__":
    main()
