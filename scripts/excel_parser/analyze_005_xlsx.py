"""
分析 QMJY-ZX-005 XX校区咨询部前台数据汇总表（改后）.xlsx
使用 excel_parser 工具包
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from excel_analyzer import ExcelAnalyzer
from table_structure_analyzer import TableStructureAnalyzer
from formula_executor import FormulaExecutor

def main():
    file_path = os.path.join(os.path.dirname(__file__), 'data', 'QMJY-ZX-005 XX校区咨询部前台数据汇总表（改后）.xlsx')
    
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return
    
    print("=" * 80)
    print("Excel 深度分析报告")
    print("=" * 80)
    
    # 1. 使用 ExcelAnalyzer 分析
    print("\n【1. Excel 基础结构分析】")
    analyzer = ExcelAnalyzer(file_path)
    result = analyzer.analyze()
    
    for sheet_name, sheet_data in result['sheets'].items():
        print(f"\n工作表: {sheet_name}")
        print(f"  维度: {sheet_data['dimensions']['rows']} 行 x {sheet_data['dimensions']['cols']} 列")
        
        # 公式分析
        formulas = sheet_data.get('formulas', {})
        if formulas:
            print(f"\n  公式数量: {len(formulas)}")
            print("  公式详情 (前30个):")
            for i, (cell, formula) in enumerate(list(formulas.items())[:30]):
                print(f"    {cell}: {formula}")
        
        # 合并单元格
        merged = sheet_data.get('merged_cells', [])
        if merged:
            print(f"\n  合并单元格数量: {len(merged)}")
            print("  合并区域 (前15个):")
            for m in merged[:15]:
                print(f"    {m}")
    
    # 2. 使用 TableStructureAnalyzer 分析表格结构
    print("\n" + "=" * 80)
    print("【2. 表格结构分析】")
    print("=" * 80)
    
    struct_analyzer = TableStructureAnalyzer(file_path)
    struct_result = struct_analyzer.analyze()
    
    for sheet_name, sheet_struct in struct_result['sheets'].items():
        print(f"\n工作表: {sheet_name}")
        
        # 表头信息
        headers = sheet_struct.get('headers', {})
        if headers:
            print(f"\n  表头行: {headers.get('header_rows', [])}")
            print(f"  表头内容: {headers.get('header_cells', [])[:20]}")
        
        # 数据区域
        data_regions = sheet_struct.get('data_regions', [])
        if data_regions:
            print(f"\n  数据区域数量: {len(data_regions)}")
            for i, region in enumerate(data_regions[:5]):
                print(f"    区域{i+1}: {region}")
        
        # 汇总行
        summary_rows = sheet_struct.get('summary_rows', [])
        if summary_rows:
            print(f"\n  汇总行: {summary_rows[:10]}")
    
    # 3. 读取具体单元格内容来理解表格布局
    print("\n" + "=" * 80)
    print("【3. 表格内容详细分析】")
    print("=" * 80)
    
    import openpyxl
    wb = openpyxl.load_workbook(file_path, data_only=False)
    
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        print(f"\n工作表: {sheet_name}")
        print("-" * 60)
        
        # 读取前50行，分析表格结构
        print("\n前50行内容预览:")
        for row_idx in range(1, min(51, ws.max_row + 1)):
            row_data = []
            for col_idx in range(1, min(15, ws.max_column + 1)):
                cell = ws.cell(row=row_idx, column=col_idx)
                value = cell.value
                if value is not None:
                    # 如果是公式，显示公式
                    if isinstance(value, str) and value.startswith('='):
                        row_data.append(f"[F:{value[:30]}]")
                    else:
                        row_data.append(str(value)[:15])
                else:
                    row_data.append("")
            
            # 只打印非空行
            if any(row_data):
                print(f"  行{row_idx:2d}: {' | '.join(row_data)}")
    
    wb.close()
    
    # 4. 公式依赖分析
    print("\n" + "=" * 80)
    print("【4. 公式依赖关系分析】")
    print("=" * 80)
    
    wb = openpyxl.load_workbook(file_path, data_only=False)
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        print(f"\n工作表: {sheet_name}")
        
        formula_cells = []
        for row in ws.iter_rows():
            for cell in row:
                if cell.value and isinstance(cell.value, str) and cell.value.startswith('='):
                    formula_cells.append({
                        'cell': f"{cell.column_letter}{cell.row}",
                        'formula': cell.value
                    })
        
        if formula_cells:
            print(f"  公式单元格总数: {len(formula_cells)}")
            print("\n  所有公式:")
            for fc in formula_cells:
                print(f"    {fc['cell']}: {fc['formula']}")
    
    wb.close()

if __name__ == "__main__":
    main()
