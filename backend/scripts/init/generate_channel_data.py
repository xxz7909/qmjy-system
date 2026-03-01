#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成渠道测试数据"""

import psycopg
from dotenv import load_dotenv
import os
from datetime import datetime, timedelta
import random

# 加载环境变量
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env.development'))

def generate_channel_data():
    """生成渠道测试数据"""
    conn_str = os.getenv('DATABASE_URL', '').replace('postgresql+psycopg://', 'postgresql://')
    
    if not conn_str:
        conn_str = 'postgresql://postgres:abc123@localhost:5432/qm_education'
    
    print(f"连接数据库...")
    
    # 渠道代理名单
    agents = ['阿运波', '刘露露', '孟丽丽', '王速云', '王春攸', '马凤合', '崔美杰', '覃青', 
              '佟志义', '蒋静茹', '白话', '梁梅', '刘东洋', '李铁辉', '尹志新', '吴老师']
    
    # 咨询师名单
    consultants = ['均基', '刘次望', '方培', '斯琪', '郝绫充', '陈义均', '荷之翠', 
                   '蒲和音', '卢运璐', '科涵', '秋仪华']
    
    # 渠道专员名单
    channel_staff = ['张专员', '李专员', '王专员', '赵专员']
    
    # 校区
    campus = '河北冀美校区'
    
    # 生成当月日期范围
    today = datetime.now().date()
    month_start = today.replace(day=1)
    
    with psycopg.connect(conn_str) as conn:
        with conn.cursor() as cur:
            # 获取最大对象ID
            cur.execute('SELECT COALESCE(MAX("对象ID"), 0) FROM consult."咨询量明细表_v2"')
            max_object_id = cur.fetchone()[0]
            
            # 生成50条测试数据
            inserted = 0
            for i in range(50):
                max_object_id += 1
                
                # 随机选择日期（当月内）
                day_offset = random.randint(0, (today - month_start).days)
                record_date = month_start + timedelta(days=day_offset)
                
                # 随机数据
                agent = random.choice(agents)
                consultant = random.choice(consultants)
                staff = random.choice(channel_staff)
                
                # 状态（随机上门、报名）
                is_visit = 1 if random.random() < 0.4 else 0
                is_enrolled = 1 if is_visit and random.random() < 0.3 else 0
                is_booked = 1 if is_visit and random.random() < 0.2 else 0
                
                # 报名学制
                study_term = random.choice(['短期', '长期', None]) if is_enrolled else None
                course = random.choice(['学三', '学二', None]) if is_enrolled else None
                
                # 电话
                phone = f'138{random.randint(10000000, 99999999)}'
                
                cur.execute('''
                    INSERT INTO consult."咨询量明细表_v2" (
                        "对象ID", "登记日期", "校区", "量来源", "咨询师", "渠道代理", "渠道专员",
                        "电话", "咨询者姓名", "是否上门", "是否报名", "是否订座",
                        "长期短期", "课程", "是否无效量", "是否不算量"
                    ) VALUES (
                        %s, %s, %s, '渠道', %s, %s, %s,
                        %s, %s, %s, %s, %s,
                        %s, %s, 0, 0
                    )
                ''', (
                    max_object_id, record_date, campus, consultant, agent, staff,
                    phone, f'测试渠道{i+1}', is_visit, is_enrolled, is_booked,
                    study_term, course
                ))
                inserted += 1
            
            conn.commit()
            print(f"✓ 成功插入 {inserted} 条渠道测试数据")
            
            # 验证数据
            cur.execute('''
                SELECT "渠道代理", COUNT(*) as cnt 
                FROM consult."咨询量明细表_v2" 
                WHERE "校区" = %s AND "量来源" = '渠道'
                AND "渠道代理" IS NOT NULL
                GROUP BY "渠道代理"
                ORDER BY cnt DESC
                LIMIT 5
            ''', (campus,))
            
            print("\n渠道代理统计（前5）:")
            for row in cur.fetchall():
                print(f"  {row[0]}: {row[1]}条")

if __name__ == "__main__":
    generate_channel_data()
