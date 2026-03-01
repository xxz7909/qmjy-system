"""
修复咨询量明细表中的错误枚举值:
1. 目前状态: 在家待业→待业, 打工中→在职, 在校学习→在读, 实习中→在职, 创业中→在职
2. 学历: 中专→三校生, 中专应届→三校生, 中专在读→三校生
"""
import psycopg

import os
DB_URL = os.getenv("DATABASE_URL", "postgresql://postgres:change-me@127.0.0.1:5432/qmjy")
conn = psycopg.connect(DB_URL)
cur = conn.cursor()

print("=== 修复前 - 目前状态分布 ===")
cur.execute('SELECT "目前状态", COUNT(*) FROM consult."咨询量明细表_v2" GROUP BY "目前状态" ORDER BY COUNT(*) DESC')
for row in cur.fetchall():
    print(f"  [{row[0]!r}]: {row[1]}条")

# 1. 修复目前状态
status_mapping = {
    '在家待业': '待业',
    '打工中': '在职',
    '在校学习': '在读',
    '实习中': '在职',
    '创业中': '在职',
}

for old_val, new_val in status_mapping.items():
    cur.execute(
        'UPDATE consult."咨询量明细表_v2" SET "目前状态" = %s WHERE "目前状态" = %s',
        (new_val, old_val)
    )
    print(f"  目前状态: {old_val} → {new_val}: {cur.rowcount}行")

# 2. 修复学历
edu_mapping = {
    '中专': '三校生',
    '中专应届': '三校生',
    '中专在读': '三校生',
}

for old_val, new_val in edu_mapping.items():
    cur.execute(
        'UPDATE consult."咨询量明细表_v2" SET "学历" = %s WHERE "学历" = %s',
        (new_val, old_val)
    )
    print(f"  学历: {old_val} → {new_val}: {cur.rowcount}行")

conn.commit()

print("\n=== 修复后 - 目前状态分布 ===")
cur.execute('SELECT "目前状态", COUNT(*) FROM consult."咨询量明细表_v2" GROUP BY "目前状态" ORDER BY COUNT(*) DESC')
for row in cur.fetchall():
    print(f"  [{row[0]!r}]: {row[1]}条")

print("\n=== 修复后 - 学历分布 ===")
cur.execute('SELECT "学历", COUNT(*) FROM consult."咨询量明细表_v2" GROUP BY "学历" ORDER BY COUNT(*) DESC')
for row in cur.fetchall():
    print(f"  [{row[0]!r}]: {row[1]}条")

conn.close()
print("\n✅ 修复完成!")
