"""调试活动组织次数计算"""
import os
os.environ.setdefault('DATABASE_URL', 'postgresql://postgres:postgres@localhost:5432/qm_system')
import importlib.util
from pathlib import Path

# 动态加载 API 模块
_tq_dir = Path("app/teaching-quality")
_api_file = _tq_dir / "TQemployee_function_analysis_api.py"
_spec = importlib.util.spec_from_file_location(
    "api_debug", str(_api_file)
)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)

_compute_activity_metrics = _module._compute_activity_metrics

from app.core.database import get_teaching_quality_db

db = next(get_teaching_quality_db())
try:
    campus = "测试"
    year = 2025
    employee_names = ['测试班主任', '班主任2']
    
    print(f"调用 _compute_activity_metrics(campus='{campus}', year={year}, employee_names={employee_names})")
    result = _compute_activity_metrics(db, campus, year, employee_names)
    
    print(f"\n返回值类型: {type(result)}")
    print(f"返回值: {result}")
    
    if result is None:
        print("\n⚠️ 函数返回了 None，可能是因为发生了异常！")
    elif result:
        print(f"\n✓ 成功获取到 {len(result)} 条活动组织数据")
        for key, count in result.items():
            print(f"  {key}: {count}")
    else:
        print("\n⚠️ 返回了空字典")
        
finally:
    db.close()
