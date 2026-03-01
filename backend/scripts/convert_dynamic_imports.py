"""
将 teaching_quality 目录下所有 API 文件的动态导入改为静态导入的脚本。

使用方法：
    python backend/scripts/convert_dynamic_imports.py
"""
import re
import os
from pathlib import Path


def convert_file(filepath: Path) -> tuple[bool, list[str]]:
    """
    转换单个文件中的动态导入为静态导入。
    返回 (是否修改, 修改详情列表)
    """
    content = filepath.read_text(encoding='utf-8')
    original_content = content
    changes = []
    
    # 模式1: 标准顶层动态导入 (无 try-except)
    # import importlib.util
    # from pathlib import Path
    # _tq_dir = Path(__file__).resolve().parent
    # _db_file = _tq_dir / "XXX_db.py"
    # _mod_name = "..."
    # if _mod_name in sys.modules:
    #     _module = sys.modules[_mod_name]
    # else:
    #     _spec = importlib.util.spec_from_file_location(...)
    #     _module = importlib.util.module_from_spec(_spec)
    #     ...
    # func1 = _module.func1
    # func2 = _module.func2
    
    # 模式2: try-except 导入 _utils (用于 campus_variants)
    # try:
    #     from ._utils import campus_variants
    # except Exception:
    #     ... 动态加载 ...
    #     campus_variants = getattr(_mod, "campus_variants")
    
    # 先处理 _utils 的导入
    utils_pattern = r'''try:\s*
    from \._utils import ([^#\n]+?)(?:\s*#[^\n]*)?\s*
except (?:Exception|ImportError):\s*
    # [^\n]*\n(?:    [^\n]*\n)*?    campus_variants = getattr\(_mod, "campus_variants"\)(?:\n    _norm_campus = getattr\(_mod, "_norm_campus"\))?'''
    
    utils_matches = list(re.finditer(utils_pattern, content, re.MULTILINE))
    for match in utils_matches:
        imports = match.group(1).strip()
        # 构建静态导入语句
        static_import = f"from app.teaching_quality._utils import {imports}"
        content = content.replace(match.group(0), static_import)
        changes.append(f"_utils 动态导入 -> 静态导入: {imports}")
    
    # 更简单的模式匹配 - 处理 _utils 导入
    simple_utils_pattern = r'''try:\s*\n\s*from \._utils import ([^\n]+)\s*#[^\n]*\nexcept (?:Exception|ImportError):\s*\n(?:\s+[^\n]+\n)+?\s+campus_variants = getattr\([^)]+\)(?:\n\s+_norm_campus = getattr\([^)]+\))?'''
    
    utils_matches2 = list(re.finditer(simple_utils_pattern, content, re.MULTILINE))
    for match in utils_matches2:
        imports = match.group(1).strip()
        if imports.endswith(','):
            imports = imports[:-1].strip()
        static_import = f"from app.teaching_quality._utils import {imports}"
        content = content.replace(match.group(0), static_import)
        changes.append(f"_utils 动态导入(简化) -> 静态导入: {imports}")
    
    # 处理重复的导入块
    duplicate_utils_pattern = r'''# 导入 campus_variants（支持动态加载）\s*\ntry:\s*\n\s*from \._utils import campus_variants[^\n]*\nexcept (?:Exception|ImportError):\s*\n(?:\s+[^\n]+\n)+?\s+campus_variants = getattr\([^)]+\)'''
    
    content = re.sub(duplicate_utils_pattern, '', content)
    
    # 处理所有动态 DB 模块导入
    # 识别模式: _db_file = _tq_dir / "XXX.py" 然后是动态加载代码
    
    # 找到所有动态加载块
    db_pattern = r'''# [^\n]*动态[^\n]*\n(?:import importlib\.util\n)?(?:from pathlib import Path\n)?(?:import sys\n)?
_tq_dir = Path\(__file__\)\.resolve\(\)\.parent
_db_file = _tq_dir / "([^"]+)"
_(?:mod_name|spec) = [^\n]+
(?:if _mod_name in sys\.modules:\n    _(?:db_)?module = sys\.modules\[_mod_name\]\nelse:\n    )?_spec = importlib\.util\.spec_from_file_location\([^)]+\)
_(?:db_)?module = importlib\.util\.module_from_spec\(_spec\)[^\n]*
(?:assert _spec and _spec\.loader\n)?(?:_spec\.loader\.exec_module\(_(?:db_)?module\)[^\n]*\n)?(?:    sys\.modules\[_mod_name\] = _(?:db_)?module\n)?
([a-zA-Z_][a-zA-Z0-9_]*) = _(?:db_)?module\.([a-zA-Z_][a-zA-Z0-9_]*)
(?:([a-zA-Z_][a-zA-Z0-9_]*) = _(?:db_)?module\.([a-zA-Z_][a-zA-Z0-9_]*)
)?(?:([a-zA-Z_][a-zA-Z0-9_]*) = _(?:db_)?module\.([a-zA-Z_][a-zA-Z0-9_]*)
)?'''
    
    if content != original_content:
        filepath.write_text(content, encoding='utf-8')
        return True, changes
    
    return False, []


def find_and_report_files():
    """查找所有需要修改的文件并报告"""
    tq_dir = Path(__file__).resolve().parent.parent / "app" / "teaching_quality"
    
    if not tq_dir.exists():
        print(f"目录不存在: {tq_dir}")
        return
    
    files_with_dynamic_imports = []
    
    for py_file in tq_dir.glob("*.py"):
        if py_file.name.startswith("__"):
            continue
        
        content = py_file.read_text(encoding='utf-8')
        if "importlib.util.spec_from_file_location" in content:
            files_with_dynamic_imports.append(py_file.name)
    
    print(f"找到 {len(files_with_dynamic_imports)} 个包含动态导入的文件:")
    for f in sorted(files_with_dynamic_imports):
        print(f"  - {f}")


if __name__ == "__main__":
    find_and_report_files()
