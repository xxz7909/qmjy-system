"""
修复PostgreSQL自增序列脚本

数据迁移后，序列值可能与实际数据不同步，导致插入新数据时出现主键冲突。
此脚本重置所有表的自增序列值为当前最大ID+1。

使用方法:
    python scripts/db/fix_sequences.py
"""

import sys
from pathlib import Path

# 添加backend目录到路径
backend_dir = Path(__file__).resolve().parents[2] / "backend"
sys.path.insert(0, str(backend_dir))

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from app.core.config import settings


def fix_all_sequences():
    """
    重置所有表的自增序列值为当前最大ID+1
    """
    print("=" * 60)
    print("修复PostgreSQL自增序列")
    print("=" * 60)
    print(f"数据库: {settings.DB_NAME}")
    print(f"主机: {settings.DB_HOST}:{settings.DB_PORT}")
    print("=" * 60)
    
    # 创建数据库引擎
    try:
        engine = create_engine(
            settings.DATABASE_URL,
            pool_pre_ping=True,
            echo=False
        )
    except Exception as e:
        print(f"❌ 连接数据库失败: {str(e)}")
        return False
    
    # 查询所有需要修复的序列
    query_sequences_sql = """
    SELECT 
        n.nspname AS schema_name,
        t.relname AS table_name,
        a.attname AS column_name,
        pg_get_serial_sequence(n.nspname || '."' || t.relname || '"', a.attname) AS sequence_name
    FROM pg_class t
    JOIN pg_namespace n ON n.oid = t.relnamespace
    JOIN pg_attribute a ON a.attrelid = t.oid
    WHERE t.relkind = 'r'
      AND a.attnum > 0
      AND NOT a.attisdropped
      AND pg_get_serial_sequence(n.nspname || '."' || t.relname || '"', a.attname) IS NOT NULL
      AND n.nspname NOT IN ('pg_catalog', 'information_schema')
    ORDER BY n.nspname, t.relname
    """
    
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()
    
    try:
        result = session.execute(text(query_sequences_sql))
        sequences = result.fetchall()
        
        print(f"\n发现 {len(sequences)} 个自增序列需要检查\n")
        
        fixed_count = 0
        for row in sequences:
            schema_name, table_name, column_name, sequence_name = row
            
            # 获取当前最大ID
            max_id_sql = f'SELECT COALESCE(MAX("{column_name}"), 0) FROM "{schema_name}"."{table_name}"'
            max_id = session.execute(text(max_id_sql)).scalar() or 0
            
            # 获取当前序列值
            current_val_sql = f"SELECT last_value FROM {sequence_name}"
            try:
                current_val = session.execute(text(current_val_sql)).scalar() or 0
            except:
                current_val = 0
            
            # 如果序列值小于等于最大ID，需要修复
            if current_val <= max_id:
                new_val = max_id + 1
                fix_sql = f"SELECT setval('{sequence_name}', {new_val}, false)"
                session.execute(text(fix_sql))
                print(f"  ✓ {schema_name}.{table_name}.{column_name}: {current_val} -> {new_val}")
                fixed_count += 1
            else:
                print(f"  - {schema_name}.{table_name}.{column_name}: OK (序列={current_val}, 最大ID={max_id})")
        
        session.commit()
        
        print("\n" + "=" * 60)
        print(f"修复完成: {fixed_count} 个序列已更新")
        print("=" * 60)
        
        return True
        
    except Exception as e:
        print(f"❌ 执行失败: {str(e)}")
        session.rollback()
        return False
    finally:
        session.close()


if __name__ == "__main__":
    success = fix_all_sequences()
    sys.exit(0 if success else 1)
