#!/usr/bin/env python3
"""
将项目中所有文本文件转换为 UTF-8 编码（无 BOM）
"""

import os
import sys
from pathlib import Path

try:
    import chardet
except ImportError:
    print("请先安装 chardet: pip install chardet")
    sys.exit(1)

# 要处理的文件扩展名
TEXT_EXTENSIONS = {
    '.py', '.js', '.ts', '.tsx', '.jsx', '.vue',
    '.html', '.htm', '.css', '.scss', '.less',
    '.json', '.yaml', '.yml', '.toml', '.ini', '.cfg',
    '.md', '.txt', '.rst', '.csv',
    '.sh', '.bat', '.cmd', '.ps1',
    '.sql', '.env', '.gitignore', '.dockerignore',
    '.xml', '.svg',
}

# 要忽略的目录
IGNORE_DIRS = {
    'node_modules', '.git', '__pycache__', '.venv', 'venv',
    'dist', 'build', '.next', '.nuxt', 'coverage',
    '.idea', '.vscode', '.pytest_cache', '.mypy_cache',
}

# 要忽略的文件
IGNORE_FILES = {
    'package-lock.json', 'yarn.lock', 'pnpm-lock.yaml',
}


def detect_encoding(file_path: Path) -> str:
    """检测文件编码"""
    with open(file_path, 'rb') as f:
        raw = f.read(50000)
    
    # 检查 BOM
    if raw.startswith(b'\xef\xbb\xbf'):
        return 'UTF-8-SIG'
    if raw.startswith(b'\xff\xfe'):
        return 'UTF-16-LE'
    if raw.startswith(b'\xfe\xff'):
        return 'UTF-16-BE'
    
    result = chardet.detect(raw)
    encoding = result.get('encoding', 'unknown')
    
    if encoding:
        encoding = encoding.upper()
        # 标准化编码名
        if encoding in ('ASCII',):
            return 'UTF-8'  # ASCII 是 UTF-8 的子集
        if encoding in ('GB2312', 'GB18030', 'GBK'):
            return 'GBK'
    
    return encoding or 'unknown'


def convert_file_to_utf8(file_path: Path, source_encoding: str) -> bool:
    """将文件转换为 UTF-8 编码"""
    try:
        # 读取原文件
        with open(file_path, 'rb') as f:
            raw = f.read()
        
        # 移除 BOM（如果有）
        if raw.startswith(b'\xef\xbb\xbf'):
            raw = raw[3:]
        
        # 解码
        if source_encoding == 'UTF-8-SIG':
            content = raw.decode('utf-8')
        elif source_encoding in ('unknown', None):
            # 尝试常见编码
            for enc in ['utf-8', 'gbk', 'latin-1']:
                try:
                    content = raw.decode(enc)
                    break
                except UnicodeDecodeError:
                    continue
            else:
                content = raw.decode('utf-8', errors='replace')
        else:
            try:
                content = raw.decode(source_encoding)
            except (UnicodeDecodeError, LookupError):
                # 尝试 GBK 或 UTF-8
                try:
                    content = raw.decode('gbk')
                except UnicodeDecodeError:
                    content = raw.decode('utf-8', errors='replace')
        
        # 写入 UTF-8（无 BOM）
        with open(file_path, 'w', encoding='utf-8', newline='') as f:
            f.write(content)
        
        return True
    except Exception as e:
        print(f"   ❌ 转换失败: {e}")
        return False


def should_process_file(file_path: Path) -> bool:
    """判断是否需要处理该文件"""
    if file_path.name in IGNORE_FILES:
        return False
    
    suffix = file_path.suffix.lower()
    if suffix in TEXT_EXTENSIONS:
        return True
    
    # 特殊文件
    if file_path.name in {'Makefile', 'Dockerfile', 'Jenkinsfile'}:
        return True
    if file_path.name.startswith('.env'):
        return True
    
    return False


def main():
    root_path = Path(__file__).parent.resolve()
    
    print("=" * 60)
    print("🔄 开始将所有文件转换为 UTF-8 编码")
    print(f"📁 目录: {root_path}")
    print("=" * 60)
    
    converted = 0
    skipped = 0
    failed = 0
    already_utf8 = 0
    
    for dirpath, dirnames, filenames in os.walk(root_path):
        # 过滤忽略的目录
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS and not d.startswith('.')]
        
        current_dir = Path(dirpath)
        
        for filename in filenames:
            file_path = current_dir / filename
            
            if not should_process_file(file_path):
                continue
            
            try:
                encoding = detect_encoding(file_path)
                rel_path = file_path.relative_to(root_path)
                
                if encoding in ('UTF-8', 'ASCII', 'utf-8', 'ascii'):
                    already_utf8 += 1
                    continue
                
                print(f"📝 {rel_path}")
                print(f"   原编码: {encoding} -> UTF-8")
                
                if convert_file_to_utf8(file_path, encoding):
                    converted += 1
                    print(f"   ✅ 已转换")
                else:
                    failed += 1
                    
            except Exception as e:
                print(f"❌ 处理 {file_path} 时出错: {e}")
                failed += 1
    
    print()
    print("=" * 60)
    print("📊 转换完成!")
    print(f"   ✅ 已转换: {converted} 个文件")
    print(f"   ⏭️  已是 UTF-8: {already_utf8} 个文件")
    print(f"   ❌ 失败: {failed} 个文件")
    print("=" * 60)


if __name__ == '__main__':
    main()
