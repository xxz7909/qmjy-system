# 调试 _compose_business_rows 中的 name 和 name_key
import os
os.environ.setdefault('DATABASE_URL', 'postgresql://postgres:postgres@localhost:5432/qm_system')
import importlib.util
from pathlib import Path

# 动态加载模块
_tq_dir = Path("app/teaching-quality")
_api_file = _tq_dir / "TQemployee_function_analysis_api.py"
_db_file = _tq_dir / "TQemployee_function_analysis_db.py"

_spec = importlib.util.spec_from_file_location("api_debug", str(_api_file))
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)

_spec_db = importlib.util.spec_from_file_location("db_debug", str(_db_file))
_module_db = importlib.util.module_from_spec(_spec_db)
_spec_db.loader.exec_module(_module_db)

_compute_activity_metrics = _module._compute_activity_metrics
_compute_class_metrics = _module._compute_class_metrics
fetch_business_rows = _module_db.fetch_business_rows

from app.core.database import get_teaching_quality_db

db = next(get_teaching_quality_db())
try:
    campus = "测试"
    year = 2025
    
    print("=== 测试数据对齐 ===")
    
    # 获取业务行
    rows = fetch_business_rows(db, 校区名称=campus, 年份=year)
    print(f"\nfetch_business_rows 返回 {len(rows)} 条记录")
    
    # 获取员工列表
    employee_names = sorted({str(r.员工姓名).strip() for r in rows if getattr(r, "员工姓名", None)})
    print(f"员工列表: {employee_names}")
    
    # 构建 key_set
    from collections import defaultdict
    existing_map = {(r.月份, r.员工姓名): r for r in rows}
    print(f"\nexisting_map 的键 (前5个): {list(existing_map.keys())[:5]}")
    
    # 获取 class_metrics
    class_metrics = _compute_class_metrics(db, campus, year)
    print(f"\nclass_metrics 的键 (前5个): {list(class_metrics.keys())[:5] if class_metrics else 'None'}")
    
    # 获取 activity_metrics
    activity_metrics = _compute_activity_metrics(db, campus, year, employee_names)
    print(f"\nactivity_metrics: {dict(activity_metrics) if activity_metrics else 'None'}")
    
    # 检查 key 是否匹配
    if activity_metrics:
        print("\n=== 检查 activity_metrics 的键是否在 key_set 中 ===")
        key_set = set(existing_map.keys())
        if class_metrics:
            key_set.update(class_metrics.keys())
        if activity_metrics:
            key_set.update(activity_metrics.keys())
        
        for key in activity_metrics.keys():
            month, name = key
            name_key = str(name or "").strip()
            lookup_key = (month, name_key)
            in_set = key in key_set
            value = activity_metrics.get((month, name_key), 0)
            print(f"  key={key!r}, name_key={name_key!r}, 在key_set中={in_set}, activity_metrics.get({lookup_key!r})={value}")
        
finally:
    db.close()
