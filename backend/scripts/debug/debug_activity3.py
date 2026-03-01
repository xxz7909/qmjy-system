# 检查班主任业务功能分析表中的校区名称
import os
os.environ.setdefault('DATABASE_URL', 'postgresql://postgres:postgres@localhost:5432/qm_system')
import importlib.util
from pathlib import Path

from app.core.database import get_teaching_quality_db
from sqlalchemy import text

db = next(get_teaching_quality_db())

# 检查班主任业务功能分析表中存的校区名称
print("=== 班主任业务功能分析表中的校区名称 ===")
r = db.execute(text('SELECT DISTINCT "校区名称", COUNT(*) FROM teaching_quality."班主任业务功能分析" GROUP BY "校区名称"'))
for row in r:
    print(f"  校区: {row[0]!r}, 记录数: {row[1]}")

# 检查有哪些员工
print("\n=== 班主任业务功能分析表中的员工 ===")
r = db.execute(text('SELECT DISTINCT "员工姓名" FROM teaching_quality."班主任业务功能分析"'))
for row in r:
    print(f"  员工: {row[0]!r}")

db.close()
