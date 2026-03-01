"""
Excel 表格结构智能分析器
=======================
自动识别 Excel 表格的业务结构：
- 表头区域（单行/多行表头）
- 数据区域
- 汇总行
- 分组层级
- 数据类型

用于快速理解复杂报表的结构布局
"""

import re
from typing import List, Dict, Tuple, Optional, Any
from dataclasses import dataclass, field
from collections import defaultdict
from enum import Enum

try:
    from openpyxl import load_workbook
    from openpyxl.utils import get_column_letter
except ImportError:
    print("请先安装 openpyxl: pip install openpyxl")
    exit(1)


class RegionType(Enum):
    """区域类型"""
    HEADER = "header"           # 表头
    DATA = "data"               # 数据区
    SUMMARY = "summary"         # 汇总行
    TITLE = "title"             # 标题
    BLANK = "blank"             # 空白区
    GROUP_HEADER = "group_header"  # 分组标题


@dataclass
class TableRegion:
    """表格区域"""
    type: RegionType
    start_row: int
    end_row: int
    start_col: int
    end_col: int
    confidence: float = 0.0  # 识别置信度
    metadata: dict = field(default_factory=dict)
    
    @property
    def range_str(self) -> str:
        return f"{get_column_letter(self.start_col)}{self.start_row}:{get_column_letter(self.end_col)}{self.end_row}"


@dataclass 
class ColumnInfo:
    """列信息"""
    col_index: int
    header: str
    data_type: str  # number, text, date, formula, mixed
    sample_values: List[Any]
    has_formula: bool
    formula_pattern: Optional[str] = None
    null_ratio: float = 0.0


@dataclass
class TableStructure:
    """表格结构分析结果"""
    # 基本信息
    total_rows: int
    total_cols: int
    
    # 区域识别
    regions: List[TableRegion] = field(default_factory=list)
    
    # 列分析
    columns: List[ColumnInfo] = field(default_factory=list)
    
    # 层级结构
    hierarchy_levels: int = 0
    hierarchy_columns: List[int] = field(default_factory=list)
    
    # 特殊行
    title_rows: List[int] = field(default_factory=list)
    header_rows: List[int] = field(default_factory=list)
    summary_rows: List[int] = field(default_factory=list)
    group_rows: List[int] = field(default_factory=list)


class TableStructureAnalyzer:
    """表格结构分析器"""
    
    # 汇总关键词
    SUMMARY_KEYWORDS = ['合计', '总计', '小计', '总和', 'total', 'sum', 'subtotal', '汇总']
    
    # 表头特征（样式）
    HEADER_STYLE_FEATURES = ['bold', 'fill', 'border', 'center']
    
    def __init__(self, file_path: str):
        self.wb = load_workbook(file_path, data_only=False)
        self.wb_values = load_workbook(file_path, data_only=True)
    
    def analyze_sheet(self, sheet_name: str = None) -> TableStructure:
        """分析工作表结构"""
        ws = self.wb.active if sheet_name is None else self.wb[sheet_name]
        ws_val = self.wb_values.active if sheet_name is None else self.wb_values[sheet_name]
        
        max_row = ws.max_row or 1
        max_col = ws.max_column or 1
        
        structure = TableStructure(
            total_rows=max_row,
            total_cols=max_col
        )
        
        # 1. 分析每行特征
        row_features = self._analyze_rows(ws, ws_val, max_row, max_col)
        
        # 2. 识别区域
        structure.regions = self._identify_regions(row_features, max_row, max_col)
        
        # 3. 分析列
        header_rows = [r.start_row for r in structure.regions if r.type == RegionType.HEADER]
        data_regions = [r for r in structure.regions if r.type == RegionType.DATA]
        if data_regions:
            structure.columns = self._analyze_columns(
                ws, ws_val, header_rows, data_regions[0], max_col
            )
        
        # 4. 检测层级结构
        structure.hierarchy_levels, structure.hierarchy_columns = self._detect_hierarchy(
            ws, ws_val, data_regions[0] if data_regions else None
        )
        
        # 5. 提取特殊行索引
        for region in structure.regions:
            if region.type == RegionType.TITLE:
                structure.title_rows.extend(range(region.start_row, region.end_row + 1))
            elif region.type == RegionType.HEADER:
                structure.header_rows.extend(range(region.start_row, region.end_row + 1))
            elif region.type == RegionType.SUMMARY:
                structure.summary_rows.extend(range(region.start_row, region.end_row + 1))
            elif region.type == RegionType.GROUP_HEADER:
                structure.group_rows.extend(range(region.start_row, region.end_row + 1))
        
        return structure
    
    def _analyze_rows(self, ws, ws_val, max_row: int, max_col: int) -> List[Dict]:
        """分析每行特征"""
        row_features = []
        
        for row_idx in range(1, max_row + 1):
            feature = {
                'row': row_idx,
                'cell_count': 0,
                'text_count': 0,
                'number_count': 0,
                'formula_count': 0,
                'merged_count': 0,
                'bold_count': 0,
                'fill_count': 0,
                'has_summary_keyword': False,
                'is_empty': True,
                'values': []
            }
            
            for col_idx in range(1, max_col + 1):
                cell = ws.cell(row=row_idx, column=col_idx)
                cell_val = ws_val.cell(row=row_idx, column=col_idx)
                value = cell_val.value
                
                if value is not None:
                    feature['is_empty'] = False
                    feature['cell_count'] += 1
                    feature['values'].append(str(value))
                    
                    # 数据类型
                    if isinstance(value, (int, float)):
                        feature['number_count'] += 1
                    else:
                        feature['text_count'] += 1
                        # 检查汇总关键词
                        if any(kw in str(value).lower() for kw in self.SUMMARY_KEYWORDS):
                            feature['has_summary_keyword'] = True
                
                # 公式
                if cell.value and isinstance(cell.value, str) and cell.value.startswith('='):
                    feature['formula_count'] += 1
                
                # 样式
                if cell.font and cell.font.bold:
                    feature['bold_count'] += 1
                if cell.fill and cell.fill.fill_type and cell.fill.fill_type != 'none':
                    feature['fill_count'] += 1
            
            # 检查合并单元格
            for merged_range in ws.merged_cells.ranges:
                if merged_range.min_row <= row_idx <= merged_range.max_row:
                    feature['merged_count'] += 1
            
            row_features.append(feature)
        
        return row_features
    
    def _identify_regions(self, row_features: List[Dict], max_row: int, max_col: int) -> List[TableRegion]:
        """识别表格区域"""
        regions = []
        
        # 分类每行
        row_types = []
        for feat in row_features:
            row_type = self._classify_row(feat)
            row_types.append(row_type)
        
        # 合并连续相同类型的行为区域
        if not row_types:
            return regions
        
        current_type = row_types[0]
        start_row = 1
        
        for i, (feat, rtype) in enumerate(zip(row_features, row_types), 1):
            if rtype != current_type:
                # 结束当前区域
                if current_type != RegionType.BLANK:
                    regions.append(TableRegion(
                        type=current_type,
                        start_row=start_row,
                        end_row=i - 1,
                        start_col=1,
                        end_col=max_col,
                        confidence=0.8
                    ))
                current_type = rtype
                start_row = i
        
        # 最后一个区域
        if current_type != RegionType.BLANK:
            regions.append(TableRegion(
                type=current_type,
                start_row=start_row,
                end_row=max_row,
                start_col=1,
                end_col=max_col,
                confidence=0.8
            ))
        
        return regions
    
    def _classify_row(self, feat: Dict) -> RegionType:
        """分类单行"""
        if feat['is_empty']:
            return RegionType.BLANK
        
        # 汇总行：有汇总关键词 或 有SUM公式
        if feat['has_summary_keyword']:
            return RegionType.SUMMARY
        
        # 标题行：跨多列合并 + 加粗 + 很少单元格
        if feat['merged_count'] > 0 and feat['cell_count'] <= 3 and feat['bold_count'] > 0:
            return RegionType.TITLE
        
        # 表头行：大部分是文本 + 有样式
        text_ratio = feat['text_count'] / max(feat['cell_count'], 1)
        style_ratio = (feat['bold_count'] + feat['fill_count']) / max(feat['cell_count'], 1) / 2
        
        if text_ratio > 0.7 and style_ratio > 0.3:
            return RegionType.HEADER
        
        # 分组标题：少量单元格 + 加粗
        if feat['cell_count'] <= 3 and feat['bold_count'] > 0:
            return RegionType.GROUP_HEADER
        
        # 默认：数据行
        return RegionType.DATA
    
    def _analyze_columns(self, ws, ws_val, header_rows: List[int], 
                         data_region: TableRegion, max_col: int) -> List[ColumnInfo]:
        """分析列信息"""
        columns = []
        
        for col_idx in range(1, max_col + 1):
            # 获取表头
            header_parts = []
            for hr in header_rows:
                cell = ws_val.cell(row=hr, column=col_idx)
                if cell.value:
                    header_parts.append(str(cell.value))
            header = ' > '.join(header_parts) if header_parts else f"列{col_idx}"
            
            # 收集数据样本和分析类型
            samples = []
            type_counts = defaultdict(int)
            formula_count = 0
            formula_sample = None
            null_count = 0
            
            for row_idx in range(data_region.start_row, data_region.end_row + 1):
                cell = ws.cell(row=row_idx, column=col_idx)
                cell_val = ws_val.cell(row=row_idx, column=col_idx)
                value = cell_val.value
                
                if value is None:
                    null_count += 1
                    continue
                
                samples.append(value)
                
                # 检测类型
                if isinstance(value, (int, float)):
                    type_counts['number'] += 1
                elif isinstance(value, str):
                    type_counts['text'] += 1
                else:
                    type_counts['other'] += 1
                
                # 检测公式
                if cell.value and isinstance(cell.value, str) and cell.value.startswith('='):
                    formula_count += 1
                    if formula_sample is None:
                        formula_sample = cell.value
            
            # 确定主要数据类型
            total = sum(type_counts.values())
            if total == 0:
                data_type = 'empty'
            elif max(type_counts.values()) / total > 0.8:
                data_type = max(type_counts, key=type_counts.get)
            else:
                data_type = 'mixed'
            
            if formula_count > 0:
                data_type = 'formula' if formula_count / max(total, 1) > 0.5 else f'{data_type}_with_formula'
            
            row_count = data_region.end_row - data_region.start_row + 1
            
            columns.append(ColumnInfo(
                col_index=col_idx,
                header=header,
                data_type=data_type,
                sample_values=samples[:5],
                has_formula=formula_count > 0,
                formula_pattern=formula_sample,
                null_ratio=null_count / max(row_count, 1)
            ))
        
        return columns
    
    def _detect_hierarchy(self, ws, ws_val, data_region: Optional[TableRegion]) -> Tuple[int, List[int]]:
        """检测层级结构（如分组行）"""
        if data_region is None:
            return 0, []
        
        # 检测缩进或合并模式
        hierarchy_cols = []
        
        for col_idx in range(1, min(5, ws.max_column or 1) + 1):
            indent_pattern = []
            
            for row_idx in range(data_region.start_row, data_region.end_row + 1):
                cell = ws.cell(row=row_idx, column=col_idx)
                value = ws_val.cell(row=row_idx, column=col_idx).value
                
                if value:
                    # 检测前导空格
                    if isinstance(value, str):
                        leading_spaces = len(value) - len(value.lstrip())
                        indent_pattern.append(leading_spaces)
                    else:
                        indent_pattern.append(0)
            
            # 如果缩进变化大，可能是层级列
            if indent_pattern:
                unique_indents = set(indent_pattern)
                if len(unique_indents) > 1:
                    hierarchy_cols.append(col_idx)
        
        levels = len(set(indent_pattern)) if indent_pattern else 0
        return levels, hierarchy_cols
    
    def to_markdown(self, structure: TableStructure) -> str:
        """生成 Markdown 报告"""
        lines = [
            "# 表格结构分析报告",
            "",
            f"**总行数**: {structure.total_rows}",
            f"**总列数**: {structure.total_cols}",
            ""
        ]
        
        # 区域
        lines.extend([
            "## 识别的区域",
            "",
            "| 类型 | 范围 | 置信度 |",
            "|------|------|--------|"
        ])
        for region in structure.regions:
            lines.append(f"| {region.type.value} | {region.range_str} | {region.confidence:.0%} |")
        lines.append("")
        
        # 列信息
        if structure.columns:
            lines.extend([
                "## 列分析",
                "",
                "| 列 | 表头 | 数据类型 | 公式 | 空值率 | 示例值 |",
                "|----|------|----------|------|--------|--------|"
            ])
            for col in structure.columns:
                samples = str(col.sample_values[:3])[:30]
                formula = "✓" if col.has_formula else "-"
                lines.append(
                    f"| {col.col_index} | {col.header[:20]} | {col.data_type} | {formula} | {col.null_ratio:.0%} | {samples} |"
                )
            lines.append("")
        
        # 特殊行
        if structure.header_rows:
            lines.append(f"**表头行**: {structure.header_rows}")
        if structure.summary_rows:
            lines.append(f"**汇总行**: {structure.summary_rows}")
        if structure.group_rows:
            lines.append(f"**分组行**: {structure.group_rows}")
        
        return '\n'.join(lines)


def main():
    """命令行入口"""
    import argparse
    import json
    from dataclasses import asdict
    
    parser = argparse.ArgumentParser(description='Excel 表格结构智能分析')
    parser.add_argument('file', help='Excel 文件路径')
    parser.add_argument('-s', '--sheet', help='工作表名称')
    parser.add_argument('-o', '--output', help='输出文件路径')
    parser.add_argument('-f', '--format', choices=['json', 'md'], default='md')
    
    args = parser.parse_args()
    
    print(f"📊 分析表格结构: {args.file}")
    
    analyzer = TableStructureAnalyzer(args.file)
    structure = analyzer.analyze_sheet(args.sheet)
    
    if args.format == 'md':
        output = analyzer.to_markdown(structure)
        ext = '.structure.md'
    else:
        # 转换枚举为字符串
        def convert(obj):
            if isinstance(obj, RegionType):
                return obj.value
            raise TypeError(f"Object of type {type(obj)} is not JSON serializable")
        output = json.dumps(asdict(structure), ensure_ascii=False, indent=2, default=convert)
        ext = '.structure.json'
    
    output_path = args.output or (args.file.rsplit('.', 1)[0] + ext)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(output)
    
    print(f"✅ 输出: {output_path}")
    print(f"\n识别到 {len(structure.regions)} 个区域，{len(structure.columns)} 列")


if __name__ == '__main__':
    main()
