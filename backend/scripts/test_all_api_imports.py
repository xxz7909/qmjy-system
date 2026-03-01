#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""测试所有 teaching_quality API 文件的导入"""

import sys
from pathlib import Path

# 确保项目根目录在 sys.path 中
sys.path.insert(0, str(Path(__file__).parent.parent))

errors = []
files = list(Path('app/teaching_quality').glob('*_api.py'))
print(f"Testing {len(files)} API files...")

for f in files:
    name = f.stem
    try:
        __import__(f"app.teaching_quality.{name}")
    except Exception as e:
        errors.append((name, str(e)))

for name, err in errors:
    print(f"FAILED: {name}")
    print(f"  Error: {err}")
    print()

print(f"Done. {len(errors)} errors found out of {len(files)} files.")
