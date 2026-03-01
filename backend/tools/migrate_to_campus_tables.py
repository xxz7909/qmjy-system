#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
将现有数据迁移到校区表中
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))

from app.core.campus_manager import campus_manager, SUPPORTED_CAMPUSES
from sqlalchemy import create_engine, text
from app.core.config import settings
import logging

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def migrate_employment_data():
    """迁移就业数据到校区表"""
    print("=" * 60)
    print("开始迁移就业数据到校区表...")
    print("=" * 60)
    
    try:
        # 连接就业数据库
        employment_engine = create_engine(
            f"mysql+pymysql://{settings.DB_USER}:{settings.DB_PASSWORD}"
            f"@{settings.DB_HOST}:{settings.DB_PORT}/就业",
            pool_size=settings.DB_POOL_SIZE,
            max_overflow=settings.DB_MAX_OVERFLOW,
            pool_recycle=settings.DB_POOL_RECYCLE,
            echo=settings.DEBUG,
            pool_pre_ping=True
        )
        
        with employment_engine.connect() as conn:
            # 获取原表中的数据
            result = conn.execute(text("SELECT * FROM 班级就业明细表"))
            original_data = result.fetchall()
            
            if not original_data:
                print("📋 原表中没有数据需要迁移")
                return True
            
            print(f"📋 找到 {len(original_data)} 条原始数据")
            
            # 按校区分组数据
            campus_data = {}
            for row in original_data:
                campus = row.校区 if hasattr(row, '校区') and row.校区 else '盛邦校区'
                if campus not in campus_data:
                    campus_data[campus] = []
                campus_data[campus].append(row)
            
            # 迁移到对应的校区表
            migrated_count = 0
            for campus, data_list in campus_data.items():
                table_name = campus_manager.get_campus_table_name('就业明细表', campus)
                
                print(f"📤 迁移 {len(data_list)} 条数据到 {table_name}")
                
                for row in data_list:
                    # 构建插入语句
                    insert_sql = f"""
                    INSERT INTO `{table_name}` (
                        序号, 姓名, 性别, 年龄, 所报专业, 学历, 联系电话, 入职时间, 校区,
                        就业地区, 就业单位, 就业岗位, 转正薪资, 转正金额, 回访情况, 
                        回访入职公司, 回访转正金额, 创建时间, 更新时间
                    ) VALUES (
                        :序号, :姓名, :性别, :年龄, :所报专业, :学历, :联系电话, :入职时间, :校区,
                        :就业地区, :就业单位, :就业岗位, :转正薪资, :转正金额, :回访情况,
                        :回访入职公司, :回访转正金额, :创建时间, :更新时间
                    )
                    """
                    
                    conn.execute(text(insert_sql), {
                        '序号': row.序号,
                        '姓名': row.姓名,
                        '性别': row.性别,
                        '年龄': row.年龄,
                        '所报专业': row.所报专业,
                        '学历': row.学历,
                        '联系电话': row.联系电话,
                        '入职时间': row.入职时间,
                        '校区': campus,
                        '就业地区': row.就业地区,
                        '就业单位': row.就业单位,
                        '就业岗位': row.就业岗位,
                        '转正薪资': row.转正薪资,
                        '转正金额': row.转正金额,
                        '回访情况': row.回访情况,
                        '回访入职公司': row.回访入职公司,
                        '回访转正金额': row.回访转正金额,
                        '创建时间': row.创建时间,
                        '更新时间': row.更新时间
                    })
                    migrated_count += 1
                
                conn.commit()
                print(f"✅ {campus} 数据迁移完成")
            
            print(f"🎉 就业数据迁移完成，共迁移 {migrated_count} 条记录")
            return True
            
    except Exception as e:
        print(f"❌ 就业数据迁移失败: {e}")
        return False

def migrate_market_data():
    """迁移市场数据到校区表"""
    print("\n" + "=" * 60)
    print("开始迁移市场数据到校区表...")
    print("=" * 60)
    
    try:
        # 连接市场数据库
        market_engine = create_engine(
            f"mysql+pymysql://{settings.DB_USER}:{settings.DB_PASSWORD}"
            f"@{settings.DB_HOST}:{settings.DB_PORT}/市场",
            pool_size=settings.DB_POOL_SIZE,
            max_overflow=settings.DB_MAX_OVERFLOW,
            pool_recycle=settings.DB_POOL_RECYCLE,
            echo=settings.DEBUG,
            pool_pre_ping=True
        )
        
        with market_engine.connect() as conn:
            # 检查原表是否存在
            result = conn.execute(text("""
                SELECT COUNT(*) as count 
                FROM information_schema.TABLES 
                WHERE TABLE_SCHEMA = '市场' 
                AND TABLE_NAME = '投放明细表'
            """))
            
            if result.fetchone()[0] == 0:
                print("📋 市场原表不存在，跳过迁移")
                return True
            
            # 获取原表中的数据
            result = conn.execute(text("SELECT * FROM 投放明细表"))
            original_data = result.fetchall()
            
            if not original_data:
                print("📋 原表中没有数据需要迁移")
                return True
            
            print(f"📋 找到 {len(original_data)} 条原始数据")
            
            # 按校区分组数据
            campus_data = {}
            for row in original_data:
                campus = row.校区 if hasattr(row, '校区') and row.校区 else '盛邦校区'
                if campus not in campus_data:
                    campus_data[campus] = []
                campus_data[campus].append(row)
            
            # 迁移到对应的校区表
            migrated_count = 0
            for campus, data_list in campus_data.items():
                table_name = campus_manager.get_campus_table_name('投放明细表', campus)
                
                print(f"📤 迁移 {len(data_list)} 条数据到 {table_name}")
                
                for row in data_list:
                    # 构建插入语句
                    insert_sql = f"""
                    INSERT INTO `{table_name}` (
                        日期, 校区, 媒体来源, 关键词, 展现次数, 点击次数, 消费金额,
                        咨询次数, 转化次数, 备注, 创建时间, 更新时间
                    ) VALUES (
                        :日期, :校区, :媒体来源, :关键词, :展现次数, :点击次数, :消费金额,
                        :咨询次数, :转化次数, :备注, :创建时间, :更新时间
                    )
                    """
                    
                    conn.execute(text(insert_sql), {
                        '日期': row.日期,
                        '校区': campus,
                        '媒体来源': row.媒体来源,
                        '关键词': row.关键词,
                        '展现次数': row.展现次数,
                        '点击次数': row.点击次数,
                        '消费金额': row.消费金额,
                        '咨询次数': row.咨询次数,
                        '转化次数': row.转化次数,
                        '备注': row.备注,
                        '创建时间': row.创建时间,
                        '更新时间': row.更新时间
                    })
                    migrated_count += 1
                
                conn.commit()
                print(f"✅ {campus} 数据迁移完成")
            
            print(f"🎉 市场数据迁移完成，共迁移 {migrated_count} 条记录")
            return True
            
    except Exception as e:
        print(f"❌ 市场数据迁移失败: {e}")
        return False

def main():
    """主函数"""
    print("🚀 开始迁移数据到校区表...")
    
    success_count = 0
    total_modules = 2
    
    # 迁移各个模块的数据
    if migrate_employment_data():
        success_count += 1
    
    if migrate_market_data():
        success_count += 1
    
    print("\n" + "=" * 60)
    print("🎉 数据迁移完成！")
    print("=" * 60)
    print(f"✅ 成功迁移: {success_count}/{total_modules} 个模块")
    
    if success_count == total_modules:
        print("🎊 所有数据都已成功迁移到校区表！")
        print("\n📊 现在每个校区都有独立的数据表:")
        for campus in SUPPORTED_CAMPUSES:
            print(f"   - 就业模块: 就业明细表_{campus.replace('校区', '')}")
            print(f"   - 市场模块: 投放明细表_{campus.replace('校区', '')}")
    else:
        print("⚠️  部分模块数据迁移失败，请检查日志")

if __name__ == "__main__":
    main()
