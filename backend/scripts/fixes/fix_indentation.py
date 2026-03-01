"""
修复所有 TQ*.py 文件中的缩进问题

问题模式：
    AccountBase.metadata.create_all(...)
        # 手动幂等创建索引...
        with engine.begin() as conn:
            conn.execute(...)

应修复为：
    AccountBase.metadata.create_all(...)
    # 手动幂等创建索引...
    with engine.begin() as conn:
        conn.execute(...)
"""
import re
from pathlib import Path


def fix_indentation(content: str) -> str:
    """修复 create_all 后面的缩进问题"""
    # 匹配模式：create_all(...)\n + 多余缩进的注释 + 多余缩进的 with 语句
    pattern = r'(\.metadata\.create_all\([^)]+\))\n(\s+)(#.*幂等.*)\n(\s+)(with engine\.begin\(\) as conn:)\n(\s+)(conn\.execute\(.*\))'
    
    def fix_match(m):
        create_all = m.group(1)
        # 获取基础缩进（应该是 4 个空格）
        comment = m.group(3)
        with_stmt = m.group(5)
        execute = m.group(7)
        
        # 确保正确缩进：每个都用 4 个空格
        return f'{create_all}\n    {comment}\n    {with_stmt}\n        {execute}'
    
    # 先尝试简单替换
    new_content = content
    
    # 多行修复
    lines = new_content.split('\n')
    result_lines = []
    i = 0
    while i < len(lines):
        line = lines[i]
        
        # 检查是否是 create_all 行
        if '.metadata.create_all(' in line and line.rstrip().endswith(')'):
            result_lines.append(line)
            i += 1
            
            # 检查下一行是否是多余缩进的注释
            if i < len(lines):
                next_line = lines[i]
                # 如果是 8 空格缩进的注释，改为 4 空格
                if next_line.startswith('        #') and '幂等' in next_line:
                    result_lines.append('    ' + next_line.lstrip())
                    i += 1
                    
                    # 检查 with 语句
                    if i < len(lines):
                        with_line = lines[i]
                        if with_line.startswith('        with engine.begin()'):
                            result_lines.append('    ' + with_line.lstrip())
                            i += 1
                            
                            # 检查 conn.execute 语句（可能有多行）
                            while i < len(lines):
                                exec_line = lines[i]
                                if exec_line.startswith('            conn.execute('):
                                    result_lines.append('        ' + exec_line.lstrip())
                                    i += 1
                                else:
                                    break
                            continue
            continue
        
        result_lines.append(line)
        i += 1
    
    return '\n'.join(result_lines)


def process_file(filepath: Path) -> bool:
    """处理单个文件"""
    try:
        content = filepath.read_text(encoding='utf-8')
    except Exception as e:
        print(f"  [错误] 无法读取 {filepath.name}: {e}")
        return False
    
    # 检查是否有问题模式
    if '        # 手动幂等创建索引' not in content and '        #.*幂等' not in content:
        # 尝试其他模式
        if '.create_all(' not in content:
            return False
        # 检查是否已经正确
        lines = content.split('\n')
        has_issue = False
        for i, line in enumerate(lines):
            if '.create_all(' in line and line.rstrip().endswith(')'):
                if i + 1 < len(lines) and lines[i+1].startswith('        #'):
                    has_issue = True
                    break
        if not has_issue:
            return False
    
    new_content = fix_indentation(content)
    
    if new_content != content:
        filepath.write_text(new_content, encoding='utf-8')
        print(f"  [已修复] {filepath.name}")
        return True
    
    return False


def main():
    tq_dir = Path(__file__).resolve().parent / 'app' / 'teaching-quality'
    
    if not tq_dir.exists():
        print(f"错误: 目录不存在 {tq_dir}")
        return
    
    print(f"扫描目录: {tq_dir}")
    print("=" * 60)
    
    fixed_count = 0
    
    for filepath in sorted(tq_dir.glob('TQ*.py')):
        if process_file(filepath):
            fixed_count += 1
    
    print("=" * 60)
    print(f"完成: 修复 {fixed_count} 个文件")


if __name__ == '__main__':
    main()
