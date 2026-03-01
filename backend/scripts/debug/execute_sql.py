import psycopg

# 读取SQL文件
with open('d:\\Workspace\\qm-system\\backend\\sql\\recreate_media_source_config.sql', 'r', encoding='utf-8') as f:
    sql = f.read()

# 连接数据库
conn = psycopg.connect(
    host='localhost',
    port=5432,
    dbname='qm_system',
    user='postgres',
    password='postgres'
)

try:
    # 执行SQL
    cur = conn.cursor()
    cur.execute(sql)
    conn.commit()
    print("✓ 数据库表创建成功")
    print("✓ 默认数据初始化完成")
except Exception as e:
    conn.rollback()
    print(f"✗ 错误: {e}")
finally:
    conn.close()
