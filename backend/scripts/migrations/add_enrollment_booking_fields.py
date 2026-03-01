"""
添加报名和订座相关字段到咨询量明细表

新增字段：
- 报名相关：长期短期、课程、全款、分期、注册、贷款、详细地址
- 订座相关：订座时间、订座金额
"""

import sys
sys.path.insert(0, '.')

from sqlalchemy import text
from app.core.database import SessionLocal

def add_fields():
    """添加报名和订座相关字段"""
    db = SessionLocal()
    
    # 需要添加的字段
    fields = [
        # 报名相关字段
        ("长期短期", "VARCHAR(20)", "长期/短期"),
        ("课程", "VARCHAR(100)", "课程"),
        ("全款", "INTEGER DEFAULT 0", "全款金额"),
        ("分期", "INTEGER DEFAULT 0", "分期金额"),
        ("注册", "INTEGER DEFAULT 0", "注册金额"),
        ("贷款", "INTEGER DEFAULT 0", "贷款金额"),
        ("详细地址", "VARCHAR(200)", "详细地址"),
        # 订座相关字段
        ("订座时间", "TIMESTAMP", "订座时间"),
        ("订座金额", "INTEGER DEFAULT 0", "订座金额"),
    ]
    
    try:
        for field_name, field_type, comment in fields:
            # 检查字段是否已存在
            check_sql = text("""
                SELECT column_name 
                FROM information_schema.columns 
                WHERE table_schema = 'consult' 
                AND table_name = '咨询量明细表_v2' 
                AND column_name = :field_name
            """)
            result = db.execute(check_sql, {"field_name": field_name}).fetchone()
            
            if result:
                print(f"字段 '{field_name}' 已存在，跳过")
                continue
            
            # 添加字段
            alter_sql = text(f"""
                ALTER TABLE consult."咨询量明细表_v2"
                ADD COLUMN IF NOT EXISTS "{field_name}" {field_type}
            """)
            db.execute(alter_sql)
            
            # 添加注释 - 使用字符串拼接而非参数
            comment_escaped = comment.replace("'", "''")
            comment_sql = text(f"""
                COMMENT ON COLUMN consult."咨询量明细表_v2"."{field_name}" IS '{comment_escaped}'
            """)
            db.execute(comment_sql)
            
            print(f"成功添加字段: {field_name}")
        
        db.commit()
        print("\n所有字段添加完成！")
        
    except Exception as e:
        db.rollback()
        print(f"错误: {e}")
        raise
    finally:
        db.close()

if __name__ == "__main__":
    print("开始添加报名和订座相关字段...")
    add_fields()
