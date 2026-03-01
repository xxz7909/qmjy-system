"""
初始化媒体来源配置数据
将原有写死在代码中的数据迁移到数据库
"""

import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings
from app.models.media_source_config import MediaCategory, MediaSource, MediaDetail
from app.models.user import Base

def init_media_source_data():
    """初始化媒体来源配置数据"""
    
    # 创建数据库连接
    engine = create_engine(settings.SQLALCHEMY_DATABASE_URI)
    SessionLocal = sessionmaker(bind=engine)
    db = SessionLocal()
    
    try:
        # 检查是否已有数据
        existing = db.query(MediaCategory).first()
        if existing:
            print("⚠️  数据库中已存在媒体来源配置数据，跳过初始化")
            return
        
        print("开始初始化媒体来源配置数据...")
        
        # 默认数据：三级结构
        # 量来源(MediaCategory) -> 媒体来源(MediaSource) -> 细分媒体(MediaDetail)
        default_data = {
            "常规SEM平台": {
                "百度推广": ["百度信息流", "百度搜索", "百度网盟"],
                "中心来电": [],
                "在线报名/直接访问": [],
                "TQ": [],
                "表单": [],
                "市场口碑": []
            },
            "新媒体平台": {
                "抖音": ["抖音信息流", "抖音搜索"],
                "快手": ["快手信息流", "快手搜索"],
                "小红书": ["小红书信息流", "小红书搜索"],
                "B站": ["B站信息流", "B站搜索"],
                "腾讯视频号": []
            },
            "网络合作伙伴": {
                "百教网": [],
                "91搜客": [],
                "知了好学": [],
                "坦途网": []
            },
            "免费网络": {
                "其他": []
            }
        }
        
        category_order = 0
        for category_name, media_sources_data in default_data.items():
            print(f"创建量来源: {category_name}")
            # 创建量来源
            category = MediaCategory(
                name=category_name, 
                sort_order=category_order,
                is_active=True
            )
            db.add(category)
            db.flush()  # 获取ID
            
            # 创建媒体来源和细分媒体
            source_order = 0
            for source_name, details in media_sources_data.items():
                print(f"  创建媒体来源: {source_name}")
                # 创建媒体来源
                source = MediaSource(
                    media_category_id=category.id,
                    name=source_name,
                    sort_order=source_order,
                    is_active=True
                )
                db.add(source)
                db.flush()  # 获取ID
                
                # 创建细分媒体
                if details:
                    for detail_order, detail_name in enumerate(details):
                        print(f"    创建细分媒体: {detail_name}")
                        detail = MediaDetail(
                            media_source_id=source.id,
                            name=detail_name,
                            sort_order=detail_order,
                            is_active=True
                        )
                        db.add(detail)
                
                source_order += 1
            
            category_order += 1
        
        db.commit()
        print("✅ 媒体来源配置数据初始化成功！")
        
    except Exception as e:
        db.rollback()
        print(f"❌ 初始化失败: {e}")
        raise e
    finally:
        db.close()

if __name__ == "__main__":
    init_media_source_data()

