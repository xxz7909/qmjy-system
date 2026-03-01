"""
自动修复 teaching-quality 目录下所有文件中的 Index 问题

问题：Index() 定义在 __table_args__ 中，与 extend_existing=True 一起使用时，
      会导致重复导入时 Index 对象被多次添加，create_all 时失败。

解决方案：
1. 从 __table_args__ 中移除 Index(...) 定义
2. 在 _migrate() 函数中的 create_all 之后添加 CREATE INDEX IF NOT EXISTS

此脚本自动扫描并修复所有 TQ*.py 文件
"""
import os
import re
from pathlib import Path


def extract_index_info(content: str) -> list:
    """提取 __table_args__ 中的 Index 定义信息"""
    # 匹配 Index("idx_xxx", "col1", "col2", ...)
    pattern = r'Index\s*\(\s*["\']([^"\']+)["\']\s*,\s*([^)]+)\)'
    matches = re.findall(pattern, content)
    
    result = []
    for idx_name, cols_str in matches:
        # 解析列名
        col_pattern = r'["\']([^"\']+)["\']'
        cols = re.findall(col_pattern, cols_str)
        if cols:
            result.append((idx_name, cols))
    
    return result


def get_table_name(content: str) -> str:
    """从内容中提取 __tablename__"""
    match = re.search(r'__tablename__\s*=\s*["\']([^"\']+)["\']', content)
    if match:
        return match.group(1)
    return None


def fix_table_args(content: str) -> str:
    """从 __table_args__ 中移除 Index 定义，添加注释"""
    # 匹配并替换 __table_args__ 中的 Index 行
    # 保留 UniqueConstraint 和其他约束
    
    # 首先找到 __table_args__ 块
    pattern = r'(__table_args__\s*=\s*\([^)]*Index\([^)]+\)[^)]*\))'
    
    def replace_index_line(match):
        block = match.group(1)
        # 移除 Index(...) 行
        lines = block.split('\n')
        new_lines = []
        found_index = False
        for line in lines:
            if 'Index(' in line and 'idx_' in line:
                found_index = True
                # 添加注释代替
                if not any('Index 移至' in l for l in new_lines):
                    indent = len(line) - len(line.lstrip())
                    new_lines.append(' ' * indent + '# Index 移至 _migrate() 中手动创建，避免重复定义导致 DuplicateTable 错误')
            else:
                new_lines.append(line)
        
        if found_index:
            return '\n'.join(new_lines)
        return block
    
    # 使用更精确的替换
    new_content = content
    
    # 找到所有 Index 行并替换
    index_pattern = r'(\s*)Index\s*\(\s*["\']idx_[^"\']+["\']\s*,[^)]+\),?\s*\n?'
    
    def replace_index_in_table_args(match):
        indent = match.group(1)
        # 检查是否在 __table_args__ 内
        return f'{indent}# Index 移至 _migrate() 中手动创建，避免重复定义导致 DuplicateTable 错误\n'
    
    # 只替换 __table_args__ 内的 Index
    # 先找到 __table_args__ 的范围
    ta_start = new_content.find('__table_args__')
    if ta_start == -1:
        return content
    
    # 找到 __table_args__ 的结束位置
    ta_end = ta_start
    paren_count = 0
    started = False
    for i in range(ta_start, len(new_content)):
        if new_content[i] == '(':
            paren_count += 1
            started = True
        elif new_content[i] == ')':
            paren_count -= 1
            if started and paren_count == 0:
                ta_end = i + 1
                break
    
    if ta_end <= ta_start:
        return content
    
    # 提取 __table_args__ 块
    ta_block = new_content[ta_start:ta_end]
    
    # 替换 Index 行
    lines = ta_block.split('\n')
    new_lines = []
    replaced = False
    comment_added = False
    for line in lines:
        if 'Index(' in line and 'idx_' in line:
            replaced = True
            if not comment_added:
                indent = len(line) - len(line.lstrip())
                new_lines.append(' ' * indent + '# Index 移至 _migrate() 中手动创建，避免重复定义导致 DuplicateTable 错误')
                comment_added = True
        else:
            new_lines.append(line)
    
    if replaced:
        new_ta_block = '\n'.join(new_lines)
        new_content = new_content[:ta_start] + new_ta_block + new_content[ta_end:]
    
    return new_content


def add_index_creation_to_migrate(content: str, indexes: list, table_name: str) -> str:
    """在 _migrate() 函数中添加 CREATE INDEX IF NOT EXISTS"""
    if not indexes or not table_name:
        return content
    
    # 查找 _migrate 函数中的 create_all 调用
    create_all_pattern = r'(AccountBase\.metadata\.create_all\([^)]+\))'
    matches = list(re.finditer(create_all_pattern, content))
    
    if not matches:
        # 也尝试 TQBase 版本
        create_all_pattern = r'(TQBase\.metadata\.create_all\([^)]+\))'
        matches = list(re.finditer(create_all_pattern, content))
    
    if not matches:
        print(f"  [警告] 未找到 create_all 调用")
        return content
    
    # 找到在 _migrate 函数内的 create_all
    migrate_start = content.find('def _migrate(')
    if migrate_start == -1:
        print(f"  [警告] 未找到 _migrate 函数")
        return content
    
    # 找到 _migrate 函数的结束
    migrate_end = len(content)
    next_def = content.find('\ndef ', migrate_start + 1)
    if next_def != -1:
        migrate_end = next_def
    
    # 找到 _migrate 内的 create_all
    for m in matches:
        if migrate_start < m.start() < migrate_end:
            # 检查是否已经有 CREATE INDEX IF NOT EXISTS
            after_create_all = content[m.end():migrate_end]
            if 'CREATE INDEX IF NOT EXISTS' in after_create_all:
                print(f"  [跳过] 已有 CREATE INDEX IF NOT EXISTS")
                return content
            
            # 构建索引创建代码
            index_code_lines = [
                '',
                '        # 手动幂等创建索引，避免 Index 在 __table_args__ 中导致 DuplicateTable 错误',
                '        with engine.begin() as conn:'
            ]
            
            for idx_name, cols in indexes:
                cols_str = ', '.join(f'"{c}"' for c in cols)
                index_code_lines.append(
                    f'            conn.execute(text(\'CREATE INDEX IF NOT EXISTS "{idx_name}" ON teaching_quality."{table_name}" ({cols_str})\'))'
                )
            
            index_code = '\n'.join(index_code_lines)
            
            # 插入到 create_all 之后
            insert_pos = m.end()
            new_content = content[:insert_pos] + index_code + content[insert_pos:]
            
            return new_content
    
    print(f"  [警告] 未在 _migrate 中找到 create_all")
    return content


def check_text_import(content: str) -> str:
    """确保 text 已导入"""
    if 'from sqlalchemy import' in content and 'text' not in content.split('from sqlalchemy import')[1].split('\n')[0]:
        # 需要添加 text 导入
        content = content.replace('from sqlalchemy import', 'from sqlalchemy import text,', 1)
    return content


def fix_file(filepath: Path) -> bool:
    """修复单个文件"""
    print(f"检查: {filepath.name}")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 检查是否有 Index 在 __table_args__ 中
    if 'Index(' not in content or 'idx_' not in content:
        print(f"  [跳过] 无 Index 定义")
        return False
    
    # 检查是否已经有注释说明 Index 移至 _migrate
    if 'Index 移至' in content:
        print(f"  [跳过] 已修复")
        return False
    
    # 提取 Index 信息
    indexes = extract_index_info(content)
    if not indexes:
        print(f"  [跳过] 无法解析 Index 定义")
        return False
    
    print(f"  发现 {len(indexes)} 个 Index 定义: {[i[0] for i in indexes]}")
    
    # 获取表名
    table_name = get_table_name(content)
    if not table_name:
        print(f"  [警告] 无法获取表名")
        return False
    
    print(f"  表名: {table_name}")
    
    # 修复 __table_args__
    new_content = fix_table_args(content)
    
    # 添加索引创建代码
    new_content = add_index_creation_to_migrate(new_content, indexes, table_name)
    
    # 确保 text 已导入
    new_content = check_text_import(new_content)
    
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"  [已修复]")
        return True
    else:
        print(f"  [无变化]")
        return False


def main():
    # 获取 teaching-quality 目录
    script_dir = Path(__file__).resolve().parent
    tq_dir = script_dir / 'app' / 'teaching-quality'
    
    if not tq_dir.exists():
        print(f"错误: 目录不存在 {tq_dir}")
        return
    
    print(f"扫描目录: {tq_dir}")
    print("=" * 60)
    
    fixed_count = 0
    total_count = 0
    
    for filepath in sorted(tq_dir.glob('TQ*.py')):
        total_count += 1
        if fix_file(filepath):
            fixed_count += 1
    
    print("=" * 60)
    print(f"完成: 检查 {total_count} 个文件，修复 {fixed_count} 个文件")


if __name__ == '__main__':
    main()
