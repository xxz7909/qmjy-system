"""分析 xlsx 文件"""
import openpyxl
import os

file_path = os.path.join(os.path.dirname(__file__), 'data', 'QMJY-ZX-005 XX校区咨询部前台数据汇总表（改后）.xlsx')

if not os.path.exists(file_path):
    print(f"文件不存在: {file_path}")
    exit(1)

wb = openpyxl.load_workbook(file_path, data_only=False)

for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    print(f"=" * 80)
    print(f"工作表: {sheet_name}")
    print(f"维度: {ws.max_row} 行 x {ws.max_column} 列")
    print("=" * 80)
    
    # 读取所有内容
    print("\n【表格内容】")
    for row_idx in range(1, min(80, ws.max_row + 1)):
        row_data = []
        for col_idx in range(1, min(20, ws.max_column + 1)):
            cell = ws.cell(row=row_idx, column=col_idx)
            v = cell.value
            if v is not None:
                s = str(v)[:25]
                row_data.append(s)
            else:
                row_data.append("")
        if any(row_data):
            # 格式化输出
            formatted = " | ".join(f"{x:25s}" for x in row_data[:10])
            print(f"行{row_idx:2d}: {formatted}")
    
    # 所有公式
    print("\n【公式列表】")
    formula_count = 0
    for row in ws.iter_rows():
        for cell in row:
            if cell.value and isinstance(cell.value, str) and cell.value.startswith("="):
                print(f"  {cell.column_letter}{cell.row}: {cell.value}")
                formula_count += 1
    print(f"\n公式总数: {formula_count}")
    
    # 合并单元格
    print("\n【合并单元格】")
    for merged_range in ws.merged_cells.ranges:
        print(f"  {merged_range}")
    
    print("\n")

wb.close()
