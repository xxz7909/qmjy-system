# 用途: 检查数据库连接、锁与阻塞。
"""检查数据库锁和活跃连接"""
from sqlalchemy import text, create_engine
from app.core.config import settings

engine = create_engine(settings.DATABASE_URL)

print("=== 检查活跃连接 ===")
with engine.connect() as conn:
    result = conn.execute(text("""
        SELECT pid, state, query, query_start, state_change
        FROM pg_stat_activity 
        WHERE datname = current_database() 
        AND state != 'idle'
        AND query NOT LIKE '%pg_stat_activity%'
        ORDER BY query_start
    """))
    
    rows = result.fetchall()
    if not rows:
        print("没有活跃的连接")
    else:
        for row in rows:
            print(f"PID: {row[0]}")
            print(f"  State: {row[1]}")
            print(f"  Query Start: {row[3]}")
            print(f"  State Change: {row[4]}")
            print(f"  Query: {row[2][:200] if row[2] else 'N/A'}")
            print()

print("\n=== 检查表锁 ===")
with engine.connect() as conn:
    result = conn.execute(text("""
        SELECT 
            pg_class.relname AS table_name,
            pg_locks.locktype,
            pg_locks.mode,
            pg_locks.granted,
            pg_stat_activity.pid,
            pg_stat_activity.query
        FROM pg_locks
        JOIN pg_class ON pg_locks.relation = pg_class.oid
        JOIN pg_stat_activity ON pg_locks.pid = pg_stat_activity.pid
        WHERE pg_class.relnamespace = (SELECT oid FROM pg_namespace WHERE nspname = 'teaching_quality')
        AND pg_locks.granted = false
    """))
    
    rows = result.fetchall()
    if not rows:
        print("没有未授予的表锁")
    else:
        for row in rows:
            print(f"Table: {row[0]}")
            print(f"  Lock Type: {row[1]}, Mode: {row[2]}, Granted: {row[3]}")
            print(f"  PID: {row[4]}")
            print(f"  Query: {row[5][:100] if row[5] else 'N/A'}")
            print()
            
print("\n=== 查找阻塞的进程 ===")
with engine.connect() as conn:
    result = conn.execute(text("""
        SELECT 
            blocked_locks.pid AS blocked_pid,
            blocked_activity.query AS blocked_query,
            blocking_locks.pid AS blocking_pid,
            blocking_activity.query AS blocking_query
        FROM pg_catalog.pg_locks blocked_locks
        JOIN pg_catalog.pg_stat_activity blocked_activity ON blocked_activity.pid = blocked_locks.pid
        JOIN pg_catalog.pg_locks blocking_locks 
            ON blocking_locks.locktype = blocked_locks.locktype
            AND blocking_locks.database IS NOT DISTINCT FROM blocked_locks.database
            AND blocking_locks.relation IS NOT DISTINCT FROM blocked_locks.relation
            AND blocking_locks.page IS NOT DISTINCT FROM blocked_locks.page
            AND blocking_locks.tuple IS NOT DISTINCT FROM blocked_locks.tuple
            AND blocking_locks.virtualxid IS NOT DISTINCT FROM blocked_locks.virtualxid
            AND blocking_locks.transactionid IS NOT DISTINCT FROM blocked_locks.transactionid
            AND blocking_locks.classid IS NOT DISTINCT FROM blocked_locks.classid
            AND blocking_locks.objid IS NOT DISTINCT FROM blocked_locks.objid
            AND blocking_locks.objsubid IS NOT DISTINCT FROM blocked_locks.objsubid
            AND blocking_locks.pid != blocked_locks.pid
        JOIN pg_catalog.pg_stat_activity blocking_activity ON blocking_activity.pid = blocking_locks.pid
        WHERE NOT blocked_locks.granted
    """))
    
    rows = result.fetchall()
    if not rows:
        print("没有阻塞的进程")
    else:
        for row in rows:
            print(f"被阻塞的 PID: {row[0]}")
            print(f"  Query: {row[1][:100] if row[1] else 'N/A'}")
            print(f"阻塞者 PID: {row[2]}")
            print(f"  Query: {row[3][:100] if row[3] else 'N/A'}")
            print()

