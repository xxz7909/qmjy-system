"""
校区名称标准化脚本
批量更新 public.users 表中的 campus 字段，统一校区命名
"""

import os
import sys

# 添加项目根目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# 校区名称映射关系（旧名称 -> 新名称）
CAMPUS_MAPPING = {
    # 原美系列
    "原美校区": "山西原美校区",
    "原美": "山西原美校区",
    
    # 桂美系列
    "桂美校区": "广西桂美校区",
    "桂美": "广西桂美校区",
    
    # 邕美系列
    "广西邕美校区": "邕美校区",
    "广西邕美": "邕美校区",
    
    # 黔美系列
    "黔美校区": "贵州黔美校区",
    "黔美": "贵州黔美校区",
    
    # 冀美系列
    "冀美校区": "河北冀美校区",
    "冀美": "河北冀美校区",
    
    # 盛邦系列
    "盛邦校区": "河北盛邦校区",
    "盛邦": "河北盛邦校区",
    
    # 石美系列
    "石美校区": "河北石美校区",
    "石美": "河北石美校区",
    
    # 晋美系列
    "山西晋美": "山西晋美校区",
    "晋美校区": "山西晋美校区",
    "晋美": "山西晋美校区",
    
    # 太美系列
    "太美校区": "山西太美校区",
    "太美": "山西太美校区",
}


def get_database_url():
    """获取数据库连接URL"""
    return settings.DATABASE_URL


def preview_changes(session):
    """预览将要进行的更改"""
    print("\n" + "=" * 60)
    print("📋 预览校区名称更改")
    print("=" * 60)
    
    total_affected = 0
    
    for old_name, new_name in CAMPUS_MAPPING.items():
        result = session.execute(
            text("SELECT COUNT(*) FROM users WHERE campus = :old_name"),
            {"old_name": old_name}
        )
        count = result.scalar()
        
        if count > 0:
            print(f"  '{old_name}' → '{new_name}': {count} 条记录")
            total_affected += count
    
    print("-" * 60)
    print(f"📊 总计将影响 {total_affected} 条记录")
    print("=" * 60)
    
    return total_affected


def show_current_campus_distribution(session):
    """显示当前校区分布"""
    print("\n" + "=" * 60)
    print("📊 当前校区分布情况")
    print("=" * 60)
    
    result = session.execute(
        text("""
            SELECT campus, COUNT(*) as count 
            FROM users 
            WHERE campus IS NOT NULL AND campus != ''
            GROUP BY campus 
            ORDER BY count DESC
        """)
    )
    
    for row in result:
        campus_name = row[0] or "(空)"
        count = row[1]
        print(f"  {campus_name}: {count} 人")
    
    print("=" * 60)


def update_campus_names(session, dry_run=True):
    """更新校区名称"""
    if dry_run:
        print("\n🔍 [DRY RUN] 模拟执行，不会实际修改数据")
    else:
        print("\n🚀 正在执行校区名称更新...")
    
    total_updated = 0
    
    for old_name, new_name in CAMPUS_MAPPING.items():
        if dry_run:
            # 预览模式：只查询
            result = session.execute(
                text("SELECT COUNT(*) FROM users WHERE campus = :old_name"),
                {"old_name": old_name}
            )
            count = result.scalar()
        else:
            # 实际执行更新
            result = session.execute(
                text("UPDATE users SET campus = :new_name WHERE campus = :old_name"),
                {"old_name": old_name, "new_name": new_name}
            )
            count = result.rowcount
            
        if count > 0:
            print(f"  ✅ '{old_name}' → '{new_name}': {count} 条记录")
            total_updated += count
    
    if not dry_run:
        session.commit()
        print(f"\n✅ 更新完成，共修改 {total_updated} 条记录")
    else:
        print(f"\n📋 预览完成，将会修改 {total_updated} 条记录")
    
    return total_updated


def main():
    """主函数"""
    print("=" * 60)
    print("🏫 校区名称标准化工具")
    print("=" * 60)
    
    # 创建数据库连接
    database_url = get_database_url()
    print(f"\n📡 连接数据库...")
    
    engine = create_engine(database_url)
    Session = sessionmaker(bind=engine)
    session = Session()
    
    try:
        # 显示当前分布
        show_current_campus_distribution(session)
        
        # 预览更改
        affected = preview_changes(session)
        
        if affected == 0:
            print("\n✅ 没有需要更新的记录，所有校区名称已经是标准格式")
            return
        
        # 询问用户是否执行
        print("\n" + "-" * 60)
        response = input("是否执行更新? (yes/no): ").strip().lower()
        
        if response in ['yes', 'y', '是']:
            update_campus_names(session, dry_run=False)
            
            # 显示更新后的分布
            print("\n📊 更新后的校区分布:")
            show_current_campus_distribution(session)
        else:
            print("\n❌ 操作已取消")
    
    except Exception as e:
        print(f"\n❌ 发生错误: {e}")
        session.rollback()
        raise
    finally:
        session.close()


if __name__ == "__main__":
    main()
