"""
Excel 解析工具包
================

快速从 Excel 中提取：
- 数值和公式
- 表格格式
- 业务结构

模块：
- excel_analyzer: 深度解析所有信息
- formula_executor: 公式解析和执行
- table_structure_analyzer: 表格结构智能分析
"""

from .excel_analyzer import ExcelAnalyzer
from .formula_executor import (
    FormulaLexer,
    FormulaParser, 
    FormulaExecutor,
    parse_formula,
    formula_to_python
)
from .table_structure_analyzer import TableStructureAnalyzer

__all__ = [
    'ExcelAnalyzer',
    'FormulaLexer',
    'FormulaParser',
    'FormulaExecutor',
    'parse_formula',
    'formula_to_python',
    'TableStructureAnalyzer',
]

__version__ = '1.0.0'
