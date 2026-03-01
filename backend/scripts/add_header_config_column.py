#!/usr/bin/env python
"""
为 academic.press_interview_scores 表添加 header_config 字段
如果字段已存在，则不会出错
"""

import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.database import engine
from sqlalchemy import text

def add_header_config_column():
    """为 academic.press_interview_scores 表添加 header_config 字段"""
    print("=" * 60)
    print("开始添加 header_config 字段到 academic.press_interview_scores 表...")
    print("=" * 60)
    
    try:
        with engine.begin() as conn:
            # 检查表是否存在
            table_exists = conn.execute(
                text("SELECT to_regclass('academic.press_interview_scores')")
            ).scalar()
            
            if not table_exists:
                print("[错误] 表 academic.press_interview_scores 不存在！")
                return False
            
            # 检查字段是否已存在
            column_exists = conn.execute(
                text("""
                    SELECT column_name 
                    FROM information_schema.columns 
                    WHERE table_schema = 'academic' 
                    AND table_name = 'press_interview_scores' 
                    AND column_name = 'header_config'
                """)
            ).fetchone()
            
            if column_exists:
                print("[信息] header_config 字段已存在，无需添加")
                return True
            
            # 添加字段
            print("[执行] 正在添加 header_config 字段...")
            conn.execute(
                text("""
                    ALTER TABLE academic.press_interview_scores 
                    ADD COLUMN header_config JSONB DEFAULT '{}'::jsonb
                """)
            )
            
            # 添加注释
            conn.execute(
                text("""
                    COMMENT ON COLUMN academic.press_interview_scores.header_config 
                    IS '表头配置JSON，格式：{project_number: {instructor1: "张建新评分", instructor2: "教员2评分", ...}}'
                """)
            )
            
            print("[成功] 已成功添加 header_config 字段到 academic.press_interview_scores 表")
            return True
            
    except Exception as e:
        print(f"[失败] 添加字段时出错: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = add_header_config_column()
    sys.exit(0 if success else 1)
