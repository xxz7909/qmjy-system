"""
Excel 多Sheet关系分析工具
==========================
分析Excel文件中多个Sheet之间的数据关系：
- 跨Sheet公式引用
- Sheet之间的数据流向
- 依赖关系图
- 汇总表与明细表的关联

用于理解复杂多Sheet报表的整体架构

作者: QM-System Team
日期: 2026-02-04
"""

import re
import json
from pathlib import Path
from typing import Dict, List, Set, Tuple, Any, Optional
from dataclasses import dataclass, field, asdict
from collections import defaultdict

try:
    from openpyxl import load_workbook
    from openpyxl.utils import get_column_letter, column_index_from_string
except ImportError:
    print("请先安装 openpyxl: pip install openpyxl")
    exit(1)


@dataclass
class CrossSheetReference:
    """跨Sheet引用"""
    source_sheet: str       # 引用发起的Sheet
    source_cell: str        # 引用发起的单元格
    source_formula: str     # 完整公式
    target_sheet: str       # 被引用的Sheet
    target_range: str       # 被引用的范围
    ref_type: str           # 引用类型: cell, range, named


@dataclass
class SheetInfo:
    """Sheet信息"""
    name: str
    dimensions: str
    row_count: int
    col_count: int
    formula_count: int
    cross_ref_out: int      # 引用其他Sheet的数量
    cross_ref_in: int       # 被其他Sheet引用的数量
    is_summary: bool        # 是否是汇总表
    is_detail: bool         # 是否是明细表
    related_sheets: List[str] = field(default_factory=list)


@dataclass
class SheetRelationship:
    """Sheet之间的关系"""
    from_sheet: str
    to_sheet: str
    ref_count: int          # 引用次数
    ref_cells: List[str]    # 引用的单元格列表
    relationship_type: str  # summary->detail, detail->summary, peer


@dataclass
class MultiSheetAnalysis:
    """多Sheet分析结果"""
    file_name: str
    sheet_count: int
    sheet_names: List[str]
    
    # 各Sheet信息
    sheets: Dict[str, SheetInfo] = field(default_factory=dict)
    
    # 跨Sheet引用
    cross_references: List[CrossSheetReference] = field(default_factory=list)
    
    # Sheet关系
    relationships: List[SheetRelationship] = field(default_factory=list)
    
    # 数据流向图（邻接表）
    data_flow: Dict[str, List[str]] = field(default_factory=dict)
    
    # 汇总表列表
    summary_sheets: List[str] = field(default_factory=list)
    
    # 明细表列表
    detail_sheets: List[str] = field(default_factory=list)


class MultiSheetAnalyzer:
    """多Sheet关系分析器"""
    
    # 跨Sheet引用正则（匹配 'Sheet名'!A1 或 Sheet名!A1:B10）
    CROSS_SHEET_REF = re.compile(
        r"'?([^'!\[\]]+)'?!"  # Sheet名（可能有引号）
        r"(\$?[A-Z]+\$?\d+"   # 起始单元格
        r"(?::\$?[A-Z]+\$?\d+)?)",  # 可选的结束单元格（范围）
        re.IGNORECASE
    )
    
    # 汇总表关键词
    SUMMARY_KEYWORDS = ['总表', '汇总', 'summary', 'total', '合计', '看板', '概览', 'overview']
    
    # 明细表关键词
    DETAIL_KEYWORDS = ['明细', '详情', 'detail', '数据', '记录', '清单']
    
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        if not self.file_path.exists():
            raise FileNotFoundError(f"文件不存在: {file_path}")
        
        # 加载工作簿（公式模式）
        self.wb = load_workbook(file_path, data_only=False)
        self.wb_values = load_workbook(file_path, data_only=True)
        
        self.analysis = MultiSheetAnalysis(
            file_name=self.file_path.name,
            sheet_count=len(self.wb.sheetnames),
            sheet_names=self.wb.sheetnames
        )
    
    def analyze(self) -> MultiSheetAnalysis:
        """执行完整分析"""
        print(f"📊 分析文件: {self.file_path.name}")
        print(f"   共 {len(self.wb.sheetnames)} 个工作表")
        
        # 1. 分析各Sheet基本信息
        self._analyze_sheets()
        
        # 2. 提取跨Sheet引用
        self._extract_cross_references()
        
        # 3. 分析Sheet关系
        self._analyze_relationships()
        
        # 4. 识别汇总表和明细表
        self._identify_sheet_types()
        
        # 5. 构建数据流向图
        self._build_data_flow()
        
        return self.analysis
    
    def _analyze_sheets(self):
        """分析各Sheet基本信息"""
        for sheet_name in self.wb.sheetnames:
            ws = self.wb[sheet_name]
            
            # 统计公式数量
            formula_count = 0
            for row in ws.iter_rows():
                for cell in row:
                    if cell.value and isinstance(cell.value, str) and cell.value.startswith('='):
                        formula_count += 1
            
            self.analysis.sheets[sheet_name] = SheetInfo(
                name=sheet_name,
                dimensions=ws.dimensions or "A1",
                row_count=ws.max_row or 0,
                col_count=ws.max_column or 0,
                formula_count=formula_count,
                cross_ref_out=0,
                cross_ref_in=0,
                is_summary=False,
                is_detail=False
            )
    
    def _extract_cross_references(self):
        """提取所有跨Sheet引用"""
        for sheet_name in self.wb.sheetnames:
            ws = self.wb[sheet_name]
            
            for row in ws.iter_rows():
                for cell in row:
                    if cell.value and isinstance(cell.value, str) and cell.value.startswith('='):
                        formula = str(cell.value)
                        cell_addr = f"{get_column_letter(cell.column)}{cell.row}"
                        
                        # 查找跨Sheet引用
                        matches = self.CROSS_SHEET_REF.findall(formula)
                        for match in matches:
                            target_sheet = match[0]
                            target_range = match[1]
                            
                            # 排除自引用
                            if target_sheet != sheet_name:
                                ref = CrossSheetReference(
                                    source_sheet=sheet_name,
                                    source_cell=cell_addr,
                                    source_formula=formula,
                                    target_sheet=target_sheet,
                                    target_range=target_range,
                                    ref_type='range' if ':' in target_range else 'cell'
                                )
                                self.analysis.cross_references.append(ref)
                                
                                # 更新引用计数
                                self.analysis.sheets[sheet_name].cross_ref_out += 1
                                if target_sheet in self.analysis.sheets:
                                    self.analysis.sheets[target_sheet].cross_ref_in += 1
    
    def _analyze_relationships(self):
        """分析Sheet之间的关系"""
        # 按(from, to)分组统计引用
        ref_groups: Dict[Tuple[str, str], List[str]] = defaultdict(list)
        
        for ref in self.analysis.cross_references:
            key = (ref.source_sheet, ref.target_sheet)
            ref_groups[key].append(ref.source_cell)
        
        # 生成关系列表
        for (from_sheet, to_sheet), cells in ref_groups.items():
            # 判断关系类型
            from_info = self.analysis.sheets.get(from_sheet)
            to_info = self.analysis.sheets.get(to_sheet)
            
            rel_type = 'peer'
            if from_info and to_info:
                # 引用较多数据的通常是汇总表
                if len(cells) > 10:
                    rel_type = 'summary->detail'
                elif from_info.formula_count > to_info.formula_count * 2:
                    rel_type = 'summary->detail'
            
            relationship = SheetRelationship(
                from_sheet=from_sheet,
                to_sheet=to_sheet,
                ref_count=len(cells),
                ref_cells=cells[:20],  # 只保留前20个
                relationship_type=rel_type
            )
            self.analysis.relationships.append(relationship)
            
            # 更新关联Sheet列表
            if from_sheet in self.analysis.sheets:
                if to_sheet not in self.analysis.sheets[from_sheet].related_sheets:
                    self.analysis.sheets[from_sheet].related_sheets.append(to_sheet)
            if to_sheet in self.analysis.sheets:
                if from_sheet not in self.analysis.sheets[to_sheet].related_sheets:
                    self.analysis.sheets[to_sheet].related_sheets.append(from_sheet)
    
    def _identify_sheet_types(self):
        """识别汇总表和明细表"""
        for sheet_name, info in self.analysis.sheets.items():
            name_lower = sheet_name.lower()
            
            # 根据名称判断
            is_summary_by_name = any(kw in name_lower for kw in self.SUMMARY_KEYWORDS)
            is_detail_by_name = any(kw in name_lower for kw in self.DETAIL_KEYWORDS)
            
            # 根据引用关系判断
            # 汇总表通常引用其他表较多，被引用较少
            is_summary_by_ref = info.cross_ref_out > info.cross_ref_in * 2 and info.cross_ref_out > 5
            # 明细表通常被引用较多，引用其他表较少
            is_detail_by_ref = info.cross_ref_in > info.cross_ref_out * 2 and info.cross_ref_in > 5
            
            info.is_summary = is_summary_by_name or is_summary_by_ref
            info.is_detail = is_detail_by_name or is_detail_by_ref
            
            if info.is_summary:
                self.analysis.summary_sheets.append(sheet_name)
            if info.is_detail:
                self.analysis.detail_sheets.append(sheet_name)
    
    def _build_data_flow(self):
        """构建数据流向图"""
        for ref in self.analysis.cross_references:
            if ref.source_sheet not in self.analysis.data_flow:
                self.analysis.data_flow[ref.source_sheet] = []
            if ref.target_sheet not in self.analysis.data_flow[ref.source_sheet]:
                self.analysis.data_flow[ref.source_sheet].append(ref.target_sheet)
    
    def export_report(self, output_path: Optional[str] = None) -> str:
        """导出分析报告（Markdown格式）"""
        if output_path is None:
            output_path = self.file_path.with_suffix('.multi-sheet-analysis.md')
        else:
            output_path = Path(output_path)
        
        lines = []
        lines.append(f"# 多Sheet关系分析报告: {self.analysis.file_name}\n")
        
        # 概览
        lines.append("## 1. 文件概览\n")
        lines.append(f"- **工作表数量**: {self.analysis.sheet_count}")
        lines.append(f"- **工作表列表**: {', '.join(self.analysis.sheet_names)}")
        lines.append(f"- **跨Sheet引用总数**: {len(self.analysis.cross_references)}")
        lines.append(f"- **汇总表**: {', '.join(self.analysis.summary_sheets) or '无'}")
        lines.append(f"- **明细表**: {', '.join(self.analysis.detail_sheets) or '无'}")
        lines.append("")
        
        # 各Sheet信息
        lines.append("## 2. 各工作表信息\n")
        lines.append("| 工作表 | 范围 | 行数 | 列数 | 公式数 | 引出 | 引入 | 类型 |")
        lines.append("|--------|------|------|------|--------|------|------|------|")
        for name, info in self.analysis.sheets.items():
            sheet_type = []
            if info.is_summary:
                sheet_type.append("汇总")
            if info.is_detail:
                sheet_type.append("明细")
            type_str = '/'.join(sheet_type) if sheet_type else '-'
            lines.append(f"| {name} | {info.dimensions} | {info.row_count} | {info.col_count} | "
                        f"{info.formula_count} | {info.cross_ref_out} | {info.cross_ref_in} | {type_str} |")
        lines.append("")
        
        # 数据流向图
        lines.append("## 3. 数据流向图\n")
        lines.append("```mermaid")
        lines.append("graph LR")
        for from_sheet, to_sheets in self.analysis.data_flow.items():
            for to_sheet in to_sheets:
                # 查找引用数量
                ref_count = 0
                for rel in self.analysis.relationships:
                    if rel.from_sheet == from_sheet and rel.to_sheet == to_sheet:
                        ref_count = rel.ref_count
                        break
                lines.append(f'    {from_sheet.replace("-", "_").replace(" ", "_")}["{from_sheet}"] '
                           f'-->|{ref_count}| {to_sheet.replace("-", "_").replace(" ", "_")}["{to_sheet}"]')
        lines.append("```")
        lines.append("")
        
        # Sheet关系详情
        lines.append("## 4. Sheet关系详情\n")
        if self.analysis.relationships:
            lines.append("| 源Sheet | 目标Sheet | 引用次数 | 关系类型 | 示例单元格 |")
            lines.append("|---------|-----------|----------|----------|------------|")
            for rel in sorted(self.analysis.relationships, key=lambda x: -x.ref_count):
                sample_cells = ', '.join(rel.ref_cells[:5])
                if len(rel.ref_cells) > 5:
                    sample_cells += f' ... (共{len(rel.ref_cells)}个)'
                lines.append(f"| {rel.from_sheet} | {rel.to_sheet} | {rel.ref_count} | "
                           f"{rel.relationship_type} | {sample_cells} |")
        else:
            lines.append("*没有发现跨Sheet引用*")
        lines.append("")
        
        # 跨Sheet引用详情（按目标Sheet分组）
        lines.append("## 5. 跨Sheet引用详情\n")
        refs_by_target: Dict[str, List[CrossSheetReference]] = defaultdict(list)
        for ref in self.analysis.cross_references:
            refs_by_target[ref.target_sheet].append(ref)
        
        for target_sheet, refs in sorted(refs_by_target.items(), key=lambda x: -len(x[1])):
            lines.append(f"### 被引用: {target_sheet} ({len(refs)}次)\n")
            lines.append("| 来源Sheet | 来源单元格 | 引用范围 | 公式 |")
            lines.append("|-----------|------------|----------|------|")
            for ref in refs[:20]:  # 只显示前20条
                formula_short = ref.source_formula[:50] + '...' if len(ref.source_formula) > 50 else ref.source_formula
                lines.append(f"| {ref.source_sheet} | {ref.source_cell} | {ref.target_range} | `{formula_short}` |")
            if len(refs) > 20:
                lines.append(f"| ... | 共 {len(refs)} 条引用 | | |")
            lines.append("")
        
        # 各Sheet关联关系
        lines.append("## 6. 各Sheet关联关系\n")
        for name, info in self.analysis.sheets.items():
            if info.related_sheets:
                lines.append(f"- **{name}**: 关联 {', '.join(info.related_sheets)}")
        lines.append("")
        
        # 写入文件
        content = '\n'.join(lines)
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"✅ 报告已导出: {output_path}")
        return str(output_path)
    
    def export_json(self, output_path: Optional[str] = None) -> str:
        """导出JSON格式结果"""
        if output_path is None:
            output_path = self.file_path.with_suffix('.multi-sheet-analysis.json')
        else:
            output_path = Path(output_path)
        
        # 转换为可序列化的字典
        result = {
            'file_name': self.analysis.file_name,
            'sheet_count': self.analysis.sheet_count,
            'sheet_names': self.analysis.sheet_names,
            'sheets': {k: asdict(v) for k, v in self.analysis.sheets.items()},
            'cross_references': [asdict(r) for r in self.analysis.cross_references],
            'relationships': [asdict(r) for r in self.analysis.relationships],
            'data_flow': self.analysis.data_flow,
            'summary_sheets': self.analysis.summary_sheets,
            'detail_sheets': self.analysis.detail_sheets,
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        
        print(f"✅ JSON已导出: {output_path}")
        return str(output_path)
    
    def print_summary(self):
        """打印分析摘要"""
        print("\n" + "="*60)
        print(f"📊 多Sheet关系分析摘要: {self.analysis.file_name}")
        print("="*60)
        
        print(f"\n📋 工作表: {self.analysis.sheet_count} 个")
        for name in self.analysis.sheet_names:
            info = self.analysis.sheets[name]
            markers = []
            if info.is_summary:
                markers.append("📊汇总")
            if info.is_detail:
                markers.append("📝明细")
            marker_str = ' '.join(markers) if markers else ''
            print(f"   - {name} ({info.row_count}行×{info.col_count}列, "
                  f"{info.formula_count}公式, 引出{info.cross_ref_out}/引入{info.cross_ref_in}) {marker_str}")
        
        print(f"\n🔗 跨Sheet引用: {len(self.analysis.cross_references)} 个")
        
        print(f"\n📈 数据流向:")
        for from_sheet, to_sheets in self.analysis.data_flow.items():
            print(f"   {from_sheet} → {', '.join(to_sheets)}")
        
        if self.analysis.relationships:
            print(f"\n🔝 主要关系 (引用次数前5):")
            top_rels = sorted(self.analysis.relationships, key=lambda x: -x.ref_count)[:5]
            for rel in top_rels:
                print(f"   {rel.from_sheet} → {rel.to_sheet}: {rel.ref_count}次 ({rel.relationship_type})")


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='Excel多Sheet关系分析工具')
    parser.add_argument('file', help='Excel文件路径')
    parser.add_argument('--output', '-o', help='输出文件路径（不含扩展名）')
    parser.add_argument('--json', action='store_true', help='同时导出JSON格式')
    parser.add_argument('--quiet', '-q', action='store_true', help='安静模式，不打印摘要')
    
    args = parser.parse_args()
    
    try:
        analyzer = MultiSheetAnalyzer(args.file)
        analyzer.analyze()
        
        if not args.quiet:
            analyzer.print_summary()
        
        # 导出报告
        md_path = analyzer.export_report(args.output + '.md' if args.output else None)
        
        if args.json:
            analyzer.export_json(args.output + '.json' if args.output else None)
        
        print(f"\n🎉 分析完成！")
        
    except Exception as e:
        print(f"❌ 分析失败: {e}")
        import traceback
        traceback.print_exc()
        exit(1)


if __name__ == '__main__':
    main()
