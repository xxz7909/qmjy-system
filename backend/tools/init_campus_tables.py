#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
初始化所有功能模块的校区表
为每个数据库的每个校区创建对应的表
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))

from app.core.campus_manager import campus_manager, SUPPORTED_CAMPUSES
from app.models.employment_campus import CAMPUS_MODELS
from sqlalchemy import create_engine, text
from app.core.config import settings
import logging

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def init_employment_campus_tables():
    """初始化就业模块的校区表"""
    print("=" * 60)
    print("开始初始化就业模块校区表...")
    print("=" * 60)
    
    try:
        # 就业数据库表定义
        employment_table_definition = {
            'base_name': '就业明细表',
            'comment': '班级就业明细表 - 按校区分表',
            'columns': '''
                明细ID INT AUTO_INCREMENT PRIMARY KEY COMMENT '明细ID',
                序号 INT NOT NULL COMMENT '序号',
                姓名 VARCHAR(50) NOT NULL COMMENT '姓名',
                性别 VARCHAR(10) NOT NULL COMMENT '性别',
                年龄 INT NOT NULL COMMENT '年龄',
                所报专业 VARCHAR(50) NOT NULL COMMENT '所报专业',
                学历 VARCHAR(20) NOT NULL COMMENT '学历',
                联系电话 VARCHAR(20) NOT NULL COMMENT '联系电话',
                入职时间 DATE NOT NULL COMMENT '入职时间',
                校区 VARCHAR(50) NOT NULL DEFAULT '盛邦校区' COMMENT '所属校区',
                就业地区 VARCHAR(50) NOT NULL COMMENT '就业地区',
                就业单位 VARCHAR(200) NOT NULL COMMENT '就业单位',
                就业岗位 VARCHAR(100) NOT NULL COMMENT '就业岗位',
                转正薪资 TEXT COMMENT '转正薪资详情',
                转正金额 DECIMAL(10,2) COMMENT '转正金额',
                回访情况 TEXT COMMENT '回访情况',
                回访入职公司 VARCHAR(200) COMMENT '回访入职公司',
                回访转正金额 DECIMAL(10,2) COMMENT '回访转正金额',
                创建时间 DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
                更新时间 DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
            ''',
            'indexes': [
                {'name': 'idx_姓名', 'columns': '姓名'},
                {'name': 'idx_入职时间', 'columns': '入职时间'},
                {'name': 'idx_就业地区', 'columns': '就业地区'},
                {'name': 'idx_就业单位', 'columns': '就业单位'},
                {'name': 'idx_校区', 'columns': '校区'}
            ]
        }
        
        # 为就业数据库创建校区表
        success = campus_manager.create_campus_tables_for_database('就业', employment_table_definition)
        
        if success:
            print("就业模块校区表初始化成功")
            
            # 显示创建的表
            tables = campus_manager.list_campus_tables('就业', '就业明细表')
            print(f"创建的就业校区表: {len(tables)} 个")
            for table in tables:
                campus = campus_manager.get_campus_from_table_name(table, '就业明细表')
                print(f"   - {table} ({campus})")
        else:
            print("就业模块校区表初始化失败")
            return False
            
    except Exception as e:
        print(f"就业模块校区表初始化出错: {e}")
        return False
    
    return True

def init_market_campus_tables():
    """初始化市场模块的校区表"""
    print("\n" + "=" * 60)
    print("开始初始化市场模块校区表...")
    print("=" * 60)
    
    try:
        # 市场数据库表定义
        market_table_definition = {
            'base_name': '投放明细表',
            'comment': '市场投放明细表 - 按校区分表',
            'columns': '''
                投放ID INT AUTO_INCREMENT PRIMARY KEY COMMENT '投放ID',
                日期 DATE NOT NULL COMMENT '投放日期',
                校区 VARCHAR(50) NOT NULL COMMENT '所属校区',
                媒体来源 VARCHAR(50) NOT NULL COMMENT '媒体来源',
                关键词 VARCHAR(200) COMMENT '关键词',
                展现次数 INT DEFAULT 0 COMMENT '展现次数',
                点击次数 INT DEFAULT 0 COMMENT '点击次数',
                消费金额 DECIMAL(10,2) DEFAULT 0.00 COMMENT '消费金额',
                咨询次数 INT DEFAULT 0 COMMENT '咨询次数',
                转化次数 INT DEFAULT 0 COMMENT '转化次数',
                备注 TEXT COMMENT '备注',
                创建时间 DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
                更新时间 DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
            ''',
            'indexes': [
                {'name': 'idx_日期', 'columns': '日期'},
                {'name': 'idx_校区', 'columns': '校区'},
                {'name': 'idx_媒体来源', 'columns': '媒体来源'},
                {'name': 'idx_日期_校区', 'columns': '日期, 校区'}
            ]
        }
        
        # 为市场数据库创建校区表
        success = campus_manager.create_campus_tables_for_database('市场', market_table_definition)
        
        if success:
            print("✅ 市场模块校区表初始化成功")
            
            # 显示创建的表
            tables = campus_manager.list_campus_tables('市场', '投放明细表')
            print(f"📋 创建的市场校区表: {len(tables)} 个")
            for table in tables:
                campus = campus_manager.get_campus_from_table_name(table, '投放明细表')
                print(f"   - {table} ({campus})")
        else:
            print("❌ 市场模块校区表初始化失败")
            return False
            
    except Exception as e:
        print(f"❌ 市场模块校区表初始化出错: {e}")
        return False
    
    return True

def init_partner_campus_tables():
    """初始化合作方模块的校区表"""
    print("\n" + "=" * 60)
    print("开始初始化合作方模块校区表...")
    print("=" * 60)
    
    try:
        # 合作方数据库表定义
        partner_table_definition = {
            'base_name': '合作方联系方式表',
            'comment': '合作方联系方式表 - 按校区分表',
            'columns': '''
                合作方ID INT AUTO_INCREMENT PRIMARY KEY COMMENT '合作方ID',
                校区 VARCHAR(50) NOT NULL COMMENT '所属校区',
                合作方名称 VARCHAR(100) NOT NULL COMMENT '合作方名称',
                联系人 VARCHAR(50) COMMENT '联系人',
                联系电话 VARCHAR(20) COMMENT '联系电话',
                联系邮箱 VARCHAR(100) COMMENT '联系邮箱',
                合作类型 VARCHAR(50) COMMENT '合作类型',
                合作状态 VARCHAR(20) DEFAULT '正常' COMMENT '合作状态',
                备注 TEXT COMMENT '备注',
                创建时间 DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
                更新时间 DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
            ''',
            'indexes': [
                {'name': 'idx_校区', 'columns': '校区'},
                {'name': 'idx_合作方名称', 'columns': '合作方名称'},
                {'name': 'idx_合作类型', 'columns': '合作类型'},
                {'name': 'idx_合作状态', 'columns': '合作状态'}
            ]
        }
        
        # 为合作方数据库创建校区表
        success = campus_manager.create_campus_tables_for_database('合作方', partner_table_definition)
        
        if success:
            print("✅ 合作方模块校区表初始化成功")
            
            # 显示创建的表
            tables = campus_manager.list_campus_tables('合作方', '合作方联系方式表')
            print(f"📋 创建的合作方校区表: {len(tables)} 个")
            for table in tables:
                campus = campus_manager.get_campus_from_table_name(table, '合作方联系方式表')
                print(f"   - {table} ({campus})")
        else:
            print("❌ 合作方模块校区表初始化失败")
            return False
            
    except Exception as e:
        print(f"❌ 合作方模块校区表初始化出错: {e}")
        return False
    
    return True

def main():
    """主函数"""
    print("开始初始化所有功能模块的校区表...")
    print(f"支持的校区: {', '.join(SUPPORTED_CAMPUSES)}")
    
    success_count = 0
    total_modules = 3
    
    # 初始化各个模块
    if init_employment_campus_tables():
        success_count += 1
    
    if init_market_campus_tables():
        success_count += 1
        
    if init_partner_campus_tables():
        success_count += 1
    
    print("\n" + "=" * 60)
    print("🎉 校区表初始化完成！")
    print("=" * 60)
    print(f"✅ 成功初始化: {success_count}/{total_modules} 个模块")
    
    if success_count == total_modules:
        print("🎊 所有模块的校区表都已成功创建！")
        print("\n📊 每个校区现在都有独立的表:")
        for campus in SUPPORTED_CAMPUSES:
            print(f"   - 就业模块: 就业明细表_{campus.replace('校区', '')}")
            print(f"   - 市场模块: 投放明细表_{campus.replace('校区', '')}")
            print(f"   - 合作方模块: 合作方联系方式表_{campus.replace('校区', '')}")
    else:
        print("⚠️  部分模块初始化失败，请检查日志")

if __name__ == "__main__":
    main()
