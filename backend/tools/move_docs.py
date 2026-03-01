"""
移动所有md文档到docs文件夹

保持目录结构，将md文件移动到docs目录
"""

import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import os
import shutil
from pathlib import Path


def move_md_files():
    """移动md文件到docs文件夹"""
    
    project_root = Path(__file__).parent
    docs_dir = project_root / "docs"
    
    # 确保docs目录存在
    docs_dir.mkdir(exist_ok=True)
    
    # 需要排除的文件（保留在原位置）
    exclude_files = {
        "README.md",  # 项目根README保留
    }
    
    # 需要排除的目录
    exclude_dirs = {
        "node_modules", "__pycache__", ".git", "venv", 
        "env", "dist", "build", ".venv"
    }
    
    # 需要保留原目录结构的子目录
    preserve_structure = {
        "sql", "backend", "fronted", "test"
    }
    
    print("="*70)
    print("📁 移动MD文档到docs文件夹")
    print("="*70)
    print(f"项目根目录：{project_root}")
    print(f"目标目录：{docs_dir}")
    print("="*70)
    print()
    
    moved_count = 0
    skipped_count = 0
    
    # 遍历所有md文件
    for md_file in project_root.rglob("*.md"):
        # 跳过docs目录本身
        if docs_dir in md_file.parents or md_file.parent == docs_dir:
            continue
        
        # 跳过排除的目录
        if any(excluded in md_file.parts for excluded in exclude_dirs):
            continue
        
        # 跳过排除的文件
        if md_file.name in exclude_files:
            print(f"⏭️ 保留：{md_file.relative_to(project_root)}")
            skipped_count += 1
            continue
        
        # 计算相对路径
        rel_path = md_file.relative_to(project_root)
        
        # 确定目标路径
        if rel_path.parts[0] in preserve_structure:
            # 保留子目录结构
            target_subdir = docs_dir / rel_path.parts[0]
            target_subdir.mkdir(exist_ok=True)
            target_path = docs_dir / rel_path
        else:
            # 放到docs根目录
            target_path = docs_dir / md_file.name
        
        # 确保目标目录存在
        target_path.parent.mkdir(parents=True, exist_ok=True)
        
        # 移动文件
        try:
            if target_path.exists():
                print(f"⚠️ 目标已存在，覆盖：{rel_path} → {target_path.relative_to(project_root)}")
                target_path.unlink()
            
            shutil.move(str(md_file), str(target_path))
            print(f"✅ 移动：{rel_path} → {target_path.relative_to(project_root)}")
            moved_count += 1
        except Exception as e:
            print(f"❌ 失败：{rel_path} - {e}")
    
    print()
    print("="*70)
    print("📊 移动完成统计")
    print("="*70)
    print(f"✅ 成功移动：{moved_count} 个文件")
    print(f"⏭️ 保留原位：{skipped_count} 个文件")
    print("="*70)
    print()
    
    # 列出docs目录结构
    print("📁 docs目录结构：")
    print("-"*70)
    
    for item in sorted(docs_dir.rglob("*.md")):
        rel = item.relative_to(docs_dir)
        indent = "  " * (len(rel.parts) - 1)
        print(f"{indent}📄 {rel}")
    
    print("-"*70)
    print()
    print("✅ 所有文档已整理完成！")
    print()


if __name__ == "__main__":
    move_md_files()

