"""
批量为 _db.py 文件中的 _migrate 函数添加 _MIGRATED 全局标志保护
避免重复初始化导致数据库连接池耗尽
"""
import os
import re
from pathlib import Path

def add_migrate_flag(file_path: Path) -> bool:
    """为单个文件的 _migrate 函数添加 _MIGRATED 保护"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 检查是否已经有 _MIGRATED 标志
        if '_MIGRATED' in content:
            print(f"[跳过] {file_path.name} - 已有 _MIGRATED 标志")
            return False
        
        # 查找 def _migrate(): 或 def _migrate_xxx(): 函数
        # 匹配模式: def _migrate...():
        migrate_pattern = re.compile(
            r'^(def _migrate\w*\(\):)\s*\n'
            r'(\s+)(.*?)(?=\ndef |\nclass |\Z)',
            re.MULTILINE | re.DOTALL
        )
        
        def replace_migrate(match):
            func_def = match.group(1)  # def _migrate():
            indent = match.group(2)    # 函数体缩进
            body = match.group(3)      # 函数体
            
            # 提取函数名
            func_name_match = re.match(r'def (_migrate\w*)\(\)', func_def)
            if not func_name_match:
                return match.group(0)
            
            func_name = func_name_match.group(1)
            
            # 生成唯一的标志名
            if func_name == '_migrate':
                flag_name = '_MIGRATED'
            else:
                # _migrate_detail -> _MIGRATED_DETAIL
                suffix = func_name.replace('_migrate', '').upper()
                flag_name = f'_MIGRATED{suffix}'
            
            # 构建新的函数体
            new_body = f"""{flag_name} = False


{func_def}
{indent}global {flag_name}
{indent}if {flag_name}:
{indent}    return
{body.rstrip()}
{indent}{flag_name} = True

"""
            return new_body
        
        new_content = migrate_pattern.sub(replace_migrate, content)
        
        if new_content == content:
            print(f"[无变化] {file_path.name}")
            return False
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print(f"[已修复] {file_path.name}")
        return True
    
    except Exception as e:
        print(f"[错误] {file_path.name}: {e}")
        return False


def main():
    tq_dir = Path(__file__).parent / "app" / "teaching-quality"
    
    if not tq_dir.exists():
        print(f"目录不存在: {tq_dir}")
        return
    
    fixed_count = 0
    total_count = 0
    
    for db_file in sorted(tq_dir.glob("*_db.py")):
        total_count += 1
        if add_migrate_flag(db_file):
            fixed_count += 1
    
    print(f"\n总计: {total_count} 个文件，修复了 {fixed_count} 个文件")


if __name__ == "__main__":
    main()
