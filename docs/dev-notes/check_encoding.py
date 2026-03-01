#!/usr/bin/env python3
"""
文件编码检查脚本
扫描项目目录下所有文本文件，检测其编码格式

使用方法:
  python check_encoding.py              # 扫描当前目录
  python check_encoding.py /path/to/dir # 扫描指定目录
  python check_encoding.py --fix        # 检测并尝试转换非UTF-8文件为UTF-8
"""

import os
import sys
from pathlib import Path
from collections import defaultdict

# 尝试导入 chardet，如果没有则使用简单检测
try:
    import chardet
    HAS_CHARDET = True
except ImportError:
    HAS_CHARDET = False
    print("提示: 安装 chardet 可获得更准确的编码检测 (pip install chardet)")
    print()

# 要扫描的文本文件扩展名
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
    'eggs', '*.egg-info', 'htmlcov', '.tox',
}

# 要忽略的文件
IGNORE_FILES = {
    'package-lock.json', 'yarn.lock', 'pnpm-lock.yaml',
}


def simple_detect_encoding(file_path: Path) -> tuple[str, float]:
    """简单的编码检测（不依赖chardet）"""
    try:
        with open(file_path, 'rb') as f:
            raw = f.read(10000)  # 只读取前10KB
        
        # 检查 BOM
        if raw.startswith(b'\xef\xbb\xbf'):
            return 'UTF-8-BOM', 1.0
        if raw.startswith(b'\xff\xfe'):
            return 'UTF-16-LE', 1.0
        if raw.startswith(b'\xfe\xff'):
            return 'UTF-16-BE', 1.0
        
        # 尝试 UTF-8 解码
        try:
            raw.decode('utf-8')
            return 'UTF-8', 0.9
        except UnicodeDecodeError:
            pass
        
        # 尝试 GBK 解码
        try:
            raw.decode('gbk')
            return 'GBK', 0.7
        except UnicodeDecodeError:
            pass
        
        # 尝试 Latin-1（总是能成功）
        return 'ISO-8859-1', 0.5
        
    except Exception as e:
        return f'ERROR: {e}', 0.0


def detect_encoding(file_path: Path) -> tuple[str, float]:
    """检测文件编码"""
    if HAS_CHARDET:
        try:
            with open(file_path, 'rb') as f:
                raw = f.read(50000)  # 读取前50KB
            result = chardet.detect(raw)
            encoding = result.get('encoding', 'unknown')
            confidence = result.get('confidence', 0.0)
            
            # 标准化编码名称
            if encoding:
                encoding = encoding.upper()
                if encoding in ('ASCII', 'UTF-8'):
                    encoding = 'UTF-8'
                elif encoding in ('GB2312', 'GB18030', 'GBK'):
                    encoding = 'GBK'
            
            return encoding or 'unknown', confidence or 0.0
        except Exception as e:
            return f'ERROR: {e}', 0.0
    else:
        return simple_detect_encoding(file_path)


def should_scan_file(file_path: Path) -> bool:
    """判断是否应该扫描该文件"""
    # 检查文件名
    if file_path.name in IGNORE_FILES:
        return False
    
    # 检查扩展名
    suffix = file_path.suffix.lower()
    if suffix in TEXT_EXTENSIONS:
        return True
    
    # 无扩展名的特殊文件
    if file_path.name in {'Makefile', 'Dockerfile', 'Jenkinsfile', '.env'}:
        return True
    
    # .env.xxx 文件
    if file_path.name.startswith('.env'):
        return True
    
    return False


def should_ignore_dir(dir_name: str) -> bool:
    """判断是否应该忽略该目录"""
    return dir_name in IGNORE_DIRS or dir_name.startswith('.')


def scan_directory(root_path: Path) -> dict:
    """扫描目录下所有文件的编码"""
    results = defaultdict(list)
    
    for dirpath, dirnames, filenames in os.walk(root_path):
        # 过滤要忽略的目录
        dirnames[:] = [d for d in dirnames if not should_ignore_dir(d)]
        
        current_dir = Path(dirpath)
        
        for filename in filenames:
            file_path = current_dir / filename
            
            if not should_scan_file(file_path):
                continue
            
            try:
                encoding, confidence = detect_encoding(file_path)
                rel_path = file_path.relative_to(root_path)
                results[encoding].append({
                    'path': str(rel_path),
                    'confidence': confidence,
                    'full_path': file_path
                })
            except Exception as e:
                results['ERROR'].append({
                    'path': str(file_path.relative_to(root_path)),
                    'confidence': 0.0,
                    'error': str(e)
                })
    
    return results


def print_results(results: dict, root_path: Path):
    """打印扫描结果"""
    total_files = sum(len(files) for files in results.values())
    
    print("=" * 70)
    print(f"📁 扫描目录: {root_path}")
    print(f"📊 共扫描 {total_files} 个文本文件")
    print("=" * 70)
    
    # 按编码分组显示
    for encoding in sorted(results.keys()):
        files = results[encoding]
        count = len(files)
        
        # 根据编码类型选择颜色/图标
        if encoding == 'UTF-8':
            icon = '✅'
        elif encoding in ('GBK', 'GB2312', 'GB18030'):
            icon = '⚠️ '
        elif encoding == 'UTF-8-BOM':
            icon = '📝'
        elif encoding.startswith('ERROR'):
            icon = '❌'
        else:
            icon = '❓'
        
        print(f"\n{icon} {encoding}: {count} 个文件")
        print("-" * 50)
        
        # 显示文件列表（最多显示20个）
        for i, file_info in enumerate(files[:20]):
            conf = file_info['confidence']
            conf_str = f"({conf:.0%})" if conf < 1.0 else ""
            print(f"   {file_info['path']} {conf_str}")
        
        if count > 20:
            print(f"   ... 还有 {count - 20} 个文件")
    
    print("\n" + "=" * 70)
    
    # 统计摘要
    utf8_count = len(results.get('UTF-8', []))
    gbk_count = len(results.get('GBK', []))
    other_count = total_files - utf8_count - gbk_count
    
    print("📈 编码统计摘要:")
    print(f"   UTF-8:  {utf8_count} ({utf8_count/total_files*100:.1f}%)" if total_files > 0 else "   UTF-8:  0")
    print(f"   GBK:    {gbk_count} ({gbk_count/total_files*100:.1f}%)" if total_files > 0 else "   GBK:    0")
    print(f"   其他:   {other_count} ({other_count/total_files*100:.1f}%)" if total_files > 0 else "   其他:   0")
    print("=" * 70)
    
    # 如果有非UTF-8文件，给出建议
    if gbk_count > 0:
        print("\n💡 建议: 发现 GBK 编码文件，如果需要统一为 UTF-8，可以运行:")
        print("   python check_encoding.py --fix")


def convert_to_utf8(file_path: Path, source_encoding: str) -> bool:
    """将文件转换为 UTF-8 编码"""
    try:
        # 读取原文件
        with open(file_path, 'r', encoding=source_encoding) as f:
            content = f.read()
        
        # 写入 UTF-8 编码
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return True
    except Exception as e:
        print(f"   ❌ 转换失败: {e}")
        return False


def fix_encodings(results: dict, root_path: Path):
    """将非 UTF-8 文件转换为 UTF-8"""
    print("\n🔧 开始转换非 UTF-8 文件...")
    
    converted = 0
    failed = 0
    
    for encoding, files in results.items():
        if encoding in ('UTF-8', 'UTF-8-BOM', 'ASCII'):
            continue
        if encoding.startswith('ERROR'):
            continue
        
        for file_info in files:
            file_path = file_info['full_path']
            print(f"   转换: {file_info['path']} ({encoding} -> UTF-8)")
            
            if convert_to_utf8(file_path, encoding):
                converted += 1
            else:
                failed += 1
    
    print(f"\n✅ 转换完成: 成功 {converted} 个, 失败 {failed} 个")


def main():
    # 解析参数
    fix_mode = '--fix' in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    
    # 确定扫描目录
    if args:
        root_path = Path(args[0]).resolve()
    else:
        root_path = Path(__file__).parent.resolve()
    
    if not root_path.exists():
        print(f"❌ 目录不存在: {root_path}")
        sys.exit(1)
    
    print(f"🔍 正在扫描编码...")
    results = scan_directory(root_path)
    print_results(results, root_path)
    
    if fix_mode:
        fix_encodings(results, root_path)


if __name__ == '__main__':
    main()
