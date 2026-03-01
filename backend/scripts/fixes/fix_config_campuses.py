"""
同步更新 config.campuses 表中的校区名称
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# 校区名称映射关系（旧名称 -> 新名称）
CAMPUS_MAPPING = {
    "原美校区": "山西原美校区",
    "桂美校区": "广西桂美校区",
    "广西邕美校区": "邕美校区",
    "黔美校区": "贵州黔美校区",
    "黔美": "贵州黔美校区",
    "冀美校区": "河北冀美校区",
    "盛邦校区": "河北盛邦校区",
    "石美校区": "河北石美校区",
    "晋美校区": "山西晋美校区",
    "太美校区": "山西太美校区",
}


def main():
    database_url = settings.DATABASE_URL
    engine = create_engine(database_url)
    Session = sessionmaker(bind=engine)
    session = Session()
    
    try:
        print("=" * 60)
        print("📊 当前 config.campuses 表中的校区:")
        print("=" * 60)
        
        result = session.execute(text("SELECT name, code, is_active FROM config.campuses ORDER BY name"))
        for row in result:
            print(f"  {row[0]} (code: {row[1]}, active: {row[2]})")
        
        print("\n" + "=" * 60)
        print("🔄 更新校区名称...")
        print("=" * 60)
        
        for old_name, new_name in CAMPUS_MAPPING.items():
            result = session.execute(
                text("UPDATE config.campuses SET name = :new_name WHERE name = :old_name"),
                {"old_name": old_name, "new_name": new_name}
            )
            if result.rowcount > 0:
                print(f"  ✅ '{old_name}' → '{new_name}'")
        
        session.commit()
        
        print("\n" + "=" * 60)
        print("📊 更新后的 config.campuses 表:")
        print("=" * 60)
        
        result = session.execute(text("SELECT name, code, is_active FROM config.campuses ORDER BY name"))
        for row in result:
            print(f"  {row[0]} (code: {row[1]}, active: {row[2]})")
        
        print("\n✅ 完成!")
        
    except Exception as e:
        print(f"❌ 错误: {e}")
        session.rollback()
    finally:
        session.close()


if __name__ == "__main__":
    main()
