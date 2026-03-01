"""
Excel 深度解析工具
==================
提取 Excel 文件中的所有信息：
- 数值和公式
- 单元格格式（颜色、边框、字体）
- 合并单元格
- 数据验证规则
- 条件格式
- 命名区域

用于：
1. 快速理解复杂报表结构
2. AI 分析 Excel 业务逻辑
3. 报表系统自动化开发

作者: QM-System Team
日期: 2026-02-04
"""

import json
import re
from pathlib import Path
from typing import Any, Optional
from dataclasses import dataclass, field, asdict
from collections import defaultdict

try:
    from openpyxl import load_workbook
    from openpyxl.utils import get_column_letter, column_index_from_string
    from openpyxl.styles import PatternFill, Border, Font, Alignment
    from openpyxl.worksheet.datavalidation import DataValidation
    from openpyxl.formatting.rule import Rule
except ImportError:
    print("请先安装 openpyxl: pip install openpyxl")
    exit(1)


@dataclass
class CellInfo:
    """单元格完整信息"""
    address: str  # 如 "A1"
    row: int
    col: int
    value: Any = None  # 计算后的值
    formula: Optional[str] = None  # 公式文本
    data_type: str = "empty"  # n=数字, s=字符串, f=公式, b=布尔, e=错误, empty
    
    # 格式信息
    font: dict = field(default_factory=dict)
    fill: dict = field(default_factory=dict)
    border: dict = field(default_factory=dict)
    alignment: dict = field(default_factory=dict)
    number_format: str = "General"
    
    # 合并单元格
    is_merged: bool = False
    merge_range: Optional[str] = None  # 如 "A1:C3"
    is_merge_origin: bool = False  # 是否是合并区域的起始单元格


@dataclass
class FormulaInfo:
    """公式详细信息"""
    address: str
    formula: str
    result: Any
    references: list = field(default_factory=list)  # 引用的单元格
    functions: list = field(default_factory=list)  # 使用的函数
    formula_type: str = "unknown"  # sum, vlookup, if, arithmetic 等


@dataclass
class SheetAnalysis:
    """工作表分析结果"""
    name: str
    dimensions: str  # 如 "A1:Z100"
    row_count: int
    col_count: int
    
    # 数据区域
    cells: list = field(default_factory=list)
    
    # 公式分析
    formulas: list = field(default_factory=list)
    formula_patterns: dict = field(default_factory=dict)  # 公式模式统计
    
    # 格式信息
    merged_cells: list = field(default_factory=list)
    conditional_formats: list = field(default_factory=list)
    data_validations: list = field(default_factory=list)
    
    # 结构分析
    header_rows: list = field(default_factory=list)  # 识别的表头行
    data_regions: list = field(default_factory=list)  # 数据区域
    summary_rows: list = field(default_factory=list)  # 汇总行（含SUM等）


class ExcelAnalyzer:
    """Excel 深度分析器"""
    
    # 常见Excel函数正则
    FUNCTION_PATTERN = re.compile(r'([A-Z]+)\s*\(', re.IGNORECASE)
    CELL_REF_PATTERN = re.compile(r'\$?([A-Z]+)\$?(\d+)', re.IGNORECASE)
    RANGE_REF_PATTERN = re.compile(r'\$?([A-Z]+)\$?(\d+):\$?([A-Z]+)\$?(\d+)', re.IGNORECASE)
    
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        if not self.file_path.exists():
            raise FileNotFoundError(f"文件不存在: {file_path}")
        
        # 双模式加载：公式 + 值
        self.wb_formula = load_workbook(file_path, data_only=False)
        self.wb_value = load_workbook(file_path, data_only=True)
        
        self.analysis_results = {}
    
    def analyze_all(self) -> dict:
        """分析所有工作表"""
        results = {
            "file_name": self.file_path.name,
            "file_path": str(self.file_path.absolute()),
            "sheet_count": len(self.wb_formula.sheetnames),
            "sheet_names": self.wb_formula.sheetnames,
            "named_ranges": self._get_named_ranges(),
            "sheets": {}
        }
        
        for sheet_name in self.wb_formula.sheetnames:
            results["sheets"][sheet_name] = self.analyze_sheet(sheet_name)
        
        return results
    
    def analyze_sheet(self, sheet_name: str) -> dict:
        """分析单个工作表"""
        ws_formula = self.wb_formula[sheet_name]
        ws_value = self.wb_value[sheet_name]
        
        analysis = SheetAnalysis(
            name=sheet_name,
            dimensions=ws_formula.dimensions or "A1",
            row_count=ws_formula.max_row or 0,
            col_count=ws_formula.max_column or 0
        )
        
        # 获取合并单元格信息
        merged_ranges = {}
        for merge_range in ws_formula.merged_cells.ranges:
            range_str = str(merge_range)
            for cell in merge_range.cells:
                row, col = cell
                addr = f"{get_column_letter(col)}{row}"
                merged_ranges[addr] = {
                    "range": range_str,
                    "is_origin": (row == merge_range.min_row and col == merge_range.min_col)
                }
            analysis.merged_cells.append(range_str)
        
        # 遍历所有单元格
        formula_list = []
        formula_patterns = defaultdict(int)
        
        for row_idx in range(1, (ws_formula.max_row or 0) + 1):
            for col_idx in range(1, (ws_formula.max_column or 0) + 1):
                cell_formula = ws_formula.cell(row=row_idx, column=col_idx)
                cell_value = ws_value.cell(row=row_idx, column=col_idx)
                
                cell_info = self._analyze_cell(
                    cell_formula, cell_value, merged_ranges
                )
                
                if cell_info.value is not None or cell_info.formula:
                    analysis.cells.append(asdict(cell_info))
                
                # 公式分析
                if cell_info.formula:
                    formula_info = self._analyze_formula(
                        cell_info.address, 
                        cell_info.formula, 
                        cell_info.value
                    )
                    formula_list.append(asdict(formula_info))
                    
                    # 统计公式模式
                    for func in formula_info.functions:
                        formula_patterns[func] += 1
        
        analysis.formulas = formula_list
        analysis.formula_patterns = dict(formula_patterns)
        
        # 数据验证
        for dv in ws_formula.data_validations.dataValidation:
            analysis.data_validations.append({
                "ranges": str(dv.sqref),
                "type": dv.type,
                "formula1": dv.formula1,
                "formula2": dv.formula2,
                "allow_blank": dv.allow_blank,
                "prompt_title": dv.promptTitle,
                "prompt_message": dv.prompt,
                "error_title": dv.errorTitle,
                "error_message": dv.error
            })
        
        # 条件格式
        for cf_range, rules in ws_formula.conditional_formatting._cf_rules.items():
            for rule in rules:
                analysis.conditional_formats.append({
                    "range": str(cf_range),
                    "type": rule.type if hasattr(rule, 'type') else 'unknown',
                    "formula": rule.formula if hasattr(rule, 'formula') else None,
                    "priority": rule.priority if hasattr(rule, 'priority') else None
                })
        
        # 结构分析
        self._analyze_structure(analysis, ws_formula, ws_value)
        
        return asdict(analysis)
    
    def _analyze_cell(self, cell_formula, cell_value, merged_ranges: dict) -> CellInfo:
        """分析单个单元格"""
        addr = cell_formula.coordinate
        
        info = CellInfo(
            address=addr,
            row=cell_formula.row,
            col=cell_formula.column
        )
        
        # 值和公式
        if cell_formula.data_type == 'f' or (
            isinstance(cell_formula.value, str) and 
            cell_formula.value and 
            cell_formula.value.startswith('=')
        ):
            info.formula = cell_formula.value
            info.value = cell_value.value
            info.data_type = "formula"
        else:
            info.value = cell_formula.value
            if info.value is None:
                info.data_type = "empty"
            elif isinstance(info.value, bool):
                info.data_type = "boolean"
            elif isinstance(info.value, (int, float)):
                info.data_type = "number"
            else:
                info.data_type = "string"
        
        # 格式信息
        info.font = self._extract_font(cell_formula.font)
        info.fill = self._extract_fill(cell_formula.fill)
        info.border = self._extract_border(cell_formula.border)
        info.alignment = self._extract_alignment(cell_formula.alignment)
        info.number_format = cell_formula.number_format
        
        # 合并单元格
        if addr in merged_ranges:
            info.is_merged = True
            info.merge_range = merged_ranges[addr]["range"]
            info.is_merge_origin = merged_ranges[addr]["is_origin"]
        
        return info
    
    def _analyze_formula(self, address: str, formula: Any, result: Any) -> FormulaInfo:
        """分析公式"""
        # 处理 ArrayFormula 或其他非字符串类型
        formula_str = str(formula) if formula else ""
        
        info = FormulaInfo(
            address=address,
            formula=formula_str,
            result=result
        )
        
        # 提取引用的单元格
        refs = set()
        
        # 范围引用 (A1:B10)
        for match in self.RANGE_REF_PATTERN.finditer(formula_str):
            refs.add(f"{match.group(1)}{match.group(2)}:{match.group(3)}{match.group(4)}")
        
        # 单元格引用 (A1)
        formula_no_ranges = self.RANGE_REF_PATTERN.sub('', formula_str)
        for match in self.CELL_REF_PATTERN.finditer(formula_no_ranges):
            refs.add(f"{match.group(1)}{match.group(2)}")
        
        info.references = list(refs)
        
        # 提取使用的函数
        functions = []
        for match in self.FUNCTION_PATTERN.finditer(formula_str):
            func_name = match.group(1).upper()
            if func_name not in functions:
                functions.append(func_name)
        
        info.functions = functions
        
        # 判断公式类型
        if functions:
            primary_func = functions[0]
            if primary_func in ['SUM', 'SUMIF', 'SUMIFS', 'SUMPRODUCT']:
                info.formula_type = "aggregation"
            elif primary_func in ['VLOOKUP', 'HLOOKUP', 'INDEX', 'MATCH', 'XLOOKUP']:
                info.formula_type = "lookup"
            elif primary_func in ['IF', 'IFS', 'SWITCH', 'CHOOSE']:
                info.formula_type = "conditional"
            elif primary_func in ['COUNT', 'COUNTA', 'COUNTIF', 'COUNTIFS']:
                info.formula_type = "counting"
            elif primary_func in ['AVERAGE', 'AVERAGEIF', 'AVERAGEIFS']:
                info.formula_type = "statistical"
            elif primary_func in ['DATE', 'YEAR', 'MONTH', 'DAY', 'TODAY', 'NOW']:
                info.formula_type = "date"
            elif primary_func in ['CONCATENATE', 'CONCAT', 'LEFT', 'RIGHT', 'MID', 'TEXT']:
                info.formula_type = "text"
            else:
                info.formula_type = "other"
        else:
            # 简单算术公式
            if re.search(r'[+\-*/]', formula_str):
                info.formula_type = "arithmetic"
        
        return info
    
    def _extract_font(self, font: Font) -> dict:
        """提取字体信息"""
        return {
            "name": font.name,
            "size": font.size,
            "bold": font.bold,
            "italic": font.italic,
            "underline": font.underline,
            "color": self._color_to_hex(font.color) if font.color else None
        }
    
    def _extract_fill(self, fill: PatternFill) -> dict:
        """提取填充信息"""
        return {
            "type": fill.fill_type,
            "fg_color": self._color_to_hex(fill.fgColor) if fill.fgColor else None,
            "bg_color": self._color_to_hex(fill.bgColor) if fill.bgColor else None
        }
    
    def _extract_border(self, border: Border) -> dict:
        """提取边框信息"""
        def border_side(side):
            if side and side.style:
                return {
                    "style": side.style,
                    "color": self._color_to_hex(side.color) if side.color else None
                }
            return None
        
        return {
            "left": border_side(border.left),
            "right": border_side(border.right),
            "top": border_side(border.top),
            "bottom": border_side(border.bottom)
        }
    
    def _extract_alignment(self, alignment: Alignment) -> dict:
        """提取对齐信息"""
        return {
            "horizontal": alignment.horizontal,
            "vertical": alignment.vertical,
            "wrap_text": alignment.wrap_text,
            "text_rotation": alignment.text_rotation
        }
    
    def _color_to_hex(self, color) -> Optional[str]:
        """颜色转十六进制"""
        if color is None:
            return None
        if hasattr(color, 'rgb') and color.rgb:
            rgb = color.rgb
            if isinstance(rgb, str):
                # 可能是 ARGB 格式
                if len(rgb) == 8:
                    return f"#{rgb[2:]}"  # 去掉 Alpha
                return f"#{rgb}"
        if hasattr(color, 'theme'):
            return f"theme:{color.theme}"
        if hasattr(color, 'indexed'):
            return f"indexed:{color.indexed}"
        return None
    
    def _get_named_ranges(self) -> list:
        """获取命名区域"""
        named_ranges = []
        try:
            # openpyxl 3.x 使用迭代方式
            for name in self.wb_formula.defined_names:
                defn = self.wb_formula.defined_names[name]
                named_ranges.append({
                    "name": name,
                    "value": str(defn.value) if hasattr(defn, 'value') else str(defn),
                    "scope": getattr(defn, 'localSheetId', None)
                })
        except Exception as e:
            # 如果获取失败，返回空列表
            pass
        return named_ranges
    
    def _analyze_structure(self, analysis: SheetAnalysis, ws_formula, ws_value):
        """分析表格结构（表头、数据区、汇总行）"""
        # 识别表头行（通常是第一行有内容且格式特殊的行）
        header_candidates = []
        
        for row_idx in range(1, min(10, (ws_formula.max_row or 0) + 1)):
            row_cells = []
            has_bold = False
            has_fill = False
            cell_count = 0
            
            for col_idx in range(1, (ws_formula.max_column or 0) + 1):
                cell = ws_formula.cell(row=row_idx, column=col_idx)
                if cell.value:
                    cell_count += 1
                    if cell.font.bold:
                        has_bold = True
                    if cell.fill.fill_type and cell.fill.fill_type != 'none':
                        has_fill = True
                    row_cells.append(str(cell.value))
            
            if cell_count > 0 and (has_bold or has_fill):
                header_candidates.append({
                    "row": row_idx,
                    "cells": row_cells,
                    "has_bold": has_bold,
                    "has_fill": has_fill
                })
        
        analysis.header_rows = header_candidates
        
        # 识别汇总行（包含 SUM、合计 等）
        for formula_info in analysis.formulas:
            if isinstance(formula_info, dict):
                if formula_info.get('formula_type') == 'aggregation':
                    row = int(re.search(r'\d+', formula_info['address']).group())
                    if row not in [r.get('row') for r in analysis.summary_rows]:
                        analysis.summary_rows.append({
                            "row": row,
                            "formulas": [formula_info['formula']]
                        })
    
    def export_json(self, output_path: str = None) -> str:
        """导出为 JSON 文件"""
        results = self.analyze_all()
        
        if output_path is None:
            output_path = self.file_path.with_suffix('.analysis.json')
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2, default=str)
        
        return str(output_path)
    
    def export_markdown(self, output_path: str = None) -> str:
        """导出为 Markdown 报告"""
        results = self.analyze_all()
        
        if output_path is None:
            output_path = self.file_path.with_suffix('.analysis.md')
        
        lines = [
            f"# Excel 分析报告: {results['file_name']}",
            "",
            f"**文件路径**: `{results['file_path']}`",
            f"**工作表数量**: {results['sheet_count']}",
            f"**工作表列表**: {', '.join(results['sheet_names'])}",
            ""
        ]
        
        # 命名区域
        if results['named_ranges']:
            lines.extend([
                "## 📌 命名区域",
                "",
                "| 名称 | 引用 |",
                "|------|------|"
            ])
            for nr in results['named_ranges']:
                lines.append(f"| {nr['name']} | `{nr['value']}` |")
            lines.append("")
        
        # 每个工作表
        for sheet_name, sheet_data in results['sheets'].items():
            lines.extend([
                f"## 📊 工作表: {sheet_name}",
                "",
                f"**范围**: {sheet_data['dimensions']}",
                f"**行数**: {sheet_data['row_count']} | **列数**: {sheet_data['col_count']}",
                ""
            ])
            
            # 合并单元格
            if sheet_data['merged_cells']:
                lines.extend([
                    "### 🔗 合并单元格",
                    "",
                    "```",
                    ", ".join(sheet_data['merged_cells'][:20]),
                    "```" if len(sheet_data['merged_cells']) <= 20 else f"... 共 {len(sheet_data['merged_cells'])} 个",
                    ""
                ])
            
            # 公式统计
            if sheet_data['formula_patterns']:
                lines.extend([
                    "### 📐 公式函数统计",
                    "",
                    "| 函数 | 使用次数 |",
                    "|------|----------|"
                ])
                for func, count in sorted(sheet_data['formula_patterns'].items(), key=lambda x: -x[1]):
                    lines.append(f"| {func} | {count} |")
                lines.append("")
            
            # 公式列表
            if sheet_data['formulas']:
                lines.extend([
                    "### 📝 公式明细（前20个）",
                    "",
                    "| 单元格 | 公式 | 结果 | 类型 |",
                    "|--------|------|------|------|"
                ])
                for f in sheet_data['formulas'][:20]:
                    formula_escaped = f['formula'].replace('|', '\\|')
                    lines.append(f"| {f['address']} | `{formula_escaped}` | {f['result']} | {f['formula_type']} |")
                if len(sheet_data['formulas']) > 20:
                    lines.append(f"| ... | 共 {len(sheet_data['formulas'])} 个公式 | | |")
                lines.append("")
            
            # 表头识别
            if sheet_data['header_rows']:
                lines.extend([
                    "### 🏷️ 识别的表头行",
                    ""
                ])
                for h in sheet_data['header_rows'][:5]:
                    lines.append(f"- **第 {h['row']} 行**: {', '.join(h['cells'][:10])}")
                lines.append("")
            
            # 数据验证
            if sheet_data['data_validations']:
                lines.extend([
                    "### ✅ 数据验证规则",
                    "",
                    "| 范围 | 类型 | 条件 |",
                    "|------|------|------|"
                ])
                for dv in sheet_data['data_validations'][:10]:
                    lines.append(f"| {dv['ranges']} | {dv['type']} | {dv['formula1'] or '-'} |")
                lines.append("")
        
        lines.append("---")
        lines.append("*由 ExcelAnalyzer 自动生成*")
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines))
        
        return str(output_path)
    
    def get_formula_dependency_graph(self) -> dict:
        """生成公式依赖关系图（用于理解计算逻辑）"""
        results = self.analyze_all()
        graph = {
            "nodes": [],
            "edges": []
        }
        
        node_set = set()
        
        for sheet_name, sheet_data in results['sheets'].items():
            for formula in sheet_data['formulas']:
                # 添加公式单元格节点
                node_id = f"{sheet_name}!{formula['address']}"
                if node_id not in node_set:
                    graph["nodes"].append({
                        "id": node_id,
                        "type": "formula",
                        "formula": formula['formula'],
                        "result": formula['result']
                    })
                    node_set.add(node_id)
                
                # 添加依赖边
                for ref in formula['references']:
                    ref_id = f"{sheet_name}!{ref}"
                    if ref_id not in node_set:
                        graph["nodes"].append({
                            "id": ref_id,
                            "type": "reference"
                        })
                        node_set.add(ref_id)
                    
                    graph["edges"].append({
                        "from": ref_id,
                        "to": node_id
                    })
        
        return graph


def main():
    """命令行入口"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Excel 深度解析工具 - 提取公式、格式、结构信息'
    )
    parser.add_argument('file', help='Excel 文件路径')
    parser.add_argument('-o', '--output', help='输出文件路径')
    parser.add_argument('-f', '--format', choices=['json', 'md', 'both'], 
                        default='both', help='输出格式 (默认: both)')
    parser.add_argument('-g', '--graph', action='store_true',
                        help='生成公式依赖图')
    
    args = parser.parse_args()
    
    print(f"📂 正在分析: {args.file}")
    
    analyzer = ExcelAnalyzer(args.file)
    
    if args.format in ['json', 'both']:
        json_path = analyzer.export_json(
            args.output + '.json' if args.output else None
        )
        print(f"✅ JSON 输出: {json_path}")
    
    if args.format in ['md', 'both']:
        md_path = analyzer.export_markdown(
            args.output + '.md' if args.output else None
        )
        print(f"✅ Markdown 输出: {md_path}")
    
    if args.graph:
        graph = analyzer.get_formula_dependency_graph()
        graph_path = Path(args.file).with_suffix('.graph.json')
        with open(graph_path, 'w', encoding='utf-8') as f:
            json.dump(graph, f, ensure_ascii=False, indent=2, default=str)
        print(f"✅ 依赖图输出: {graph_path}")
    
    print("🎉 分析完成！")


if __name__ == '__main__':
    main()
