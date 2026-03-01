#!/usr/bin/env python
# 用途: 检查并添加渠道代理相关字段。
# -*- coding: utf-8 -*-
"""检查并添加渠道代理列到咨询量明细表_v2"""

import psycopg
from dotenv import load_dotenv
import os

# 加载环境变量
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env.development'))

def check_and_add_column():
    """检查并添加渠道代理列"""
    conn_str = os.getenv('DATABASE_URL', '').replace('postgresql+psycopg://', 'postgresql://')
    
    if not conn_str:
        # 使用默认值
        conn_str = 'postgresql://postgres:abc123@localhost:5432/qm_education'
    
    print(f"连接数据库...")
    
    with psycopg.connect(conn_str) as conn:
        with conn.cursor() as cur:
            # 检查列是否存在
            cur.execute("""
                SELECT column_name 
                FROM information_schema.columns 
                WHERE table_schema = 'consult' 
                AND table_name = '咨询量明细表_v2' 
                AND column_name = '渠道代理'
            """)
            exists = cur.fetchone()
            
            if exists:
                print("✓ 渠道代理 列已存在")
            else:
                print("渠道代理 列不存在，正在添加...")
                cur.execute("""
                    ALTER TABLE consult."咨询量明细表_v2" 
                    ADD COLUMN "渠道代理" VARCHAR(50)
                """)
                conn.commit()
                print("✓ 渠道代理 列添加成功")

if __name__ == "__main__":
    check_and_add_column()
