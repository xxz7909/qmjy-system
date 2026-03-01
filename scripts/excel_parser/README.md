# Excel 解析工具包

高性能 Excel 深度解析工具，用于提取公式、格式和业务结构信息。

## 安装依赖

```bash
pip install openpyxl
```

## 功能模块

### 1. ExcelAnalyzer - 深度解析器

提取 Excel 的所有信息：数值、公式、格式、合并单元格、数据验证等。

```python
from scripts.excel_parser import ExcelAnalyzer

# 分析文件
analyzer = ExcelAnalyzer("报表.xlsx")

# 导出 JSON（包含所有信息）
analyzer.export_json("报表.analysis.json")

# 导出 Markdown 报告
analyzer.export_markdown("报表.analysis.md")

# 获取公式依赖图
graph = analyzer.get_formula_dependency_graph()
```

**命令行使用：**

```bash
python -m scripts.excel_parser.excel_analyzer 报表.xlsx
python -m scripts.excel_parser.excel_analyzer 报表.xlsx -f json
python -m scripts.excel_parser.excel_analyzer 报表.xlsx -g  # 生成依赖图
```

**输出示例（JSON）：**

```json
{
  "file_name": "报表.xlsx",
  "sheets": {
    "Sheet1": {
      "formulas": [
        {
          "address": "C10",
          "formula": "=SUM(C2:C9)",
          "result": 1500,
          "references": ["C2:C9"],
          "functions": ["SUM"],
          "formula_type": "aggregation"
        }
      ],
      "cells": [
        {
          "address": "A1",
          "value": "姓名",
          "font": {"bold": true},
          "fill": {"fg_color": "#FFFF00"}
        }
      ]
    }
  }
}
```

---

### 2. FormulaExecutor - 公式执行器

解析 Excel 公式为 AST，并可在 Python 中执行。

```python
from scripts.excel_parser import FormulaExecutor, parse_formula, formula_to_python

# 准备单元格数据
cell_data = {
    "A1": 100, "A2": 200, "A3": 300,
    "B1": 10, "B2": 20, "B3": 30
}

executor = FormulaExecutor(cell_data)

# 执行公式
result = executor.execute_formula("=SUM(A1:A3)")
print(result)  # 600

result = executor.execute_formula("=IF(A1>50, A1*2, 0)")
print(result)  # 200

# 解析为 AST
ast = parse_formula("=SUM(A1:A3)*B1")
print(ast.to_dict())
# {
#   "type": "binary_op",
#   "value": "*",
#   "children": [
#     {"type": "function", "value": "SUM", "children": [{"type": "range", "value": "A1:A3"}]},
#     {"type": "cell_ref", "value": "B1"}
#   ]
# }

# 转换为 Python 代码
python_code = formula_to_python("=SUM(A1:A3)*B1")
print(python_code)  # (sum(get_range("A1:A3")) * cells["B1"])
```

**支持的函数：**

| 类别 | 函数 |
|------|------|
| 聚合 | SUM, AVERAGE, COUNT, COUNTA, MAX, MIN |
| 条件 | IF, AND, OR, NOT, IFERROR |
| 数学 | ABS, INT, ROUND, ROUNDUP, ROUNDDOWN, MOD, POWER |
| 文本 | CONCATENATE, LEFT, RIGHT, MID, LEN, TRIM, UPPER, LOWER |
| 日期 | TODAY, NOW, YEAR, MONTH, DAY |

---

### 3. TableStructureAnalyzer - 表格结构分析

智能识别表格的业务结构：表头、数据区、汇总行等。

```python
from scripts.excel_parser import TableStructureAnalyzer

analyzer = TableStructureAnalyzer("复杂报表.xlsx")
structure = analyzer.analyze_sheet()

# 识别的区域
for region in structure.regions:
    print(f"{region.type.value}: {region.range_str}")
# header: A1:Z3
# data: A4:Z50
# summary: A51:Z51

# 列信息
for col in structure.columns:
    print(f"{col.header}: {col.data_type}")
# 姓名: text
# 工资: number
# 合计: formula

# 生成 Markdown 报告
report = analyzer.to_markdown(structure)
```

**命令行使用：**

```bash
python -m scripts.excel_parser.table_structure_analyzer 报表.xlsx
python -m scripts.excel_parser.table_structure_analyzer 报表.xlsx -f json
```

---

## 典型使用场景

### 场景1：快速理解复杂报表

```python
from scripts.excel_parser import ExcelAnalyzer

analyzer = ExcelAnalyzer("财务报表.xlsx")
results = analyzer.analyze_all()

# 查看所有公式
for sheet_name, sheet_data in results['sheets'].items():
    print(f"\n=== {sheet_name} ===")
    for f in sheet_data['formulas']:
        print(f"  {f['address']}: {f['formula']} = {f['result']}")
```

### 场景2：迁移 Excel 业务逻辑到系统

```python
from scripts.excel_parser import FormulaExecutor

# 从 Excel 提取的公式规则
formulas = {
    "应发工资": "=SUM(基本工资, 绩效, 补贴)",
    "个税": "=IF(应发工资>5000, (应发工资-5000)*0.03, 0)",
    "实发工资": "=应发工资-个税-社保"
}

# 在 Python 中实现
def calculate_salary(基本工资, 绩效, 补贴, 社保):
    应发工资 = 基本工资 + 绩效 + 补贴
    个税 = (应发工资 - 5000) * 0.03 if 应发工资 > 5000 else 0
    实发工资 = 应发工资 - 个税 - 社保
    return 实发工资
```

### 场景3：AI 分析 Excel 结构

```python
from scripts.excel_parser import ExcelAnalyzer, TableStructureAnalyzer
import json

def analyze_for_ai(file_path: str) -> str:
    """生成 AI 可理解的 Excel 描述"""
    
    # 深度分析
    analyzer = ExcelAnalyzer(file_path)
    results = analyzer.analyze_all()
    
    # 结构分析
    struct_analyzer = TableStructureAnalyzer(file_path)
    structure = struct_analyzer.analyze_sheet()
    
    # 生成描述
    description = f"""
    这是一个包含 {results['sheet_count']} 个工作表的 Excel 文件。
    
    主要结构：
    - 表头行: {structure.header_rows}
    - 数据行: {len([r for r in structure.regions if r.type.value == 'data'])} 个区域
    - 汇总行: {structure.summary_rows}
    
    列信息:
    """
    
    for col in structure.columns:
        description += f"\n    - {col.header}: {col.data_type}"
        if col.has_formula:
            description += f" (公式: {col.formula_pattern})"
    
    description += f"\n\n    共 {sum(len(s['formulas']) for s in results['sheets'].values())} 个公式"
    
    return description

# 使用
desc = analyze_for_ai("销售报表.xlsx")
print(desc)
```

---

## 输出文件说明

| 文件 | 说明 |
|------|------|
| `*.analysis.json` | 完整的 Excel 分析数据（JSON 格式） |
| `*.analysis.md` | 可读的 Markdown 分析报告 |
| `*.graph.json` | 公式依赖关系图（节点+边） |
| `*.structure.json` | 表格结构分析（JSON 格式） |
| `*.structure.md` | 表格结构分析报告 |

---

## 性能说明

- 支持 `.xlsx` 格式（不支持 `.xls`）
- 大文件（>10MB）建议分工作表处理
- 公式执行器不依赖 Excel，纯 Python 实现

---

## 扩展

需要支持更多 Excel 函数？在 `formula_executor.py` 的 `FUNCTIONS` 字典中添加：

```python
FUNCTIONS = {
    # ... 已有函数
    'MYFUNCTION': lambda x, y: x + y,  # 自定义函数
}
```
