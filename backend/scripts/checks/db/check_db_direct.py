# 用途: 直接查询市场部相关表数据。
import psycopg

import os
DB_URL = os.getenv("DATABASE_URL", "postgresql://postgres:change-me@localhost:5432/qmjy")
conn = psycopg.connect(DB_URL)
cur = conn.cursor()

# 查询拍摄明细表
cur.execute('SELECT COUNT(*) FROM market."市场部月拍摄明细表"')
print('市场部月拍摄明细表 Count:', cur.fetchone()[0])

# 查询具体数据
cur.execute('SELECT id, year, month, shooting_campus, appearing_teacher FROM market."市场部月拍摄明细表" ORDER BY id')
rows = cur.fetchall()
print('Records:')
for row in rows:
    print(f'  id={row[0]}, year={row[1]}, month={row[2]}, campus={row[3]}, teacher={row[4]}')

# 查询周度表
cur.execute('SELECT COUNT(*) FROM market."市场部剪辑周度汇报表"')
print('市场部剪辑周度汇报表 Count:', cur.fetchone()[0])

# 查询月度表
cur.execute('SELECT COUNT(*) FROM market."市场部剪辑月度汇报表"')
print('市场部剪辑月度汇报表 Count:', cur.fetchone()[0])

# 查询视频制作明细表
cur.execute('SELECT COUNT(*) FROM market."市场部视频制作明细表"')
print('市场部视频制作明细表 Count:', cur.fetchone()[0])

conn.close()
