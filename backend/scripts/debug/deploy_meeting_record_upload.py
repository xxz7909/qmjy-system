"""
快速部署脚本 - 会议记录文件上传功能
"""

import sys
import os

# 添加项目根目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def main():
    print("=" * 60)
    print("会议记录表文件上传功能 - 部署脚本")
    print("=" * 60)
    print()
    
    # 1. 检查上传目录
    print("1. 检查上传目录...")
    upload_dir = "D:/Documents/Desktop/1/qm-system/uploads/meeting-records"
    if os.path.exists(upload_dir):
        print(f"   ✓ 上传目录已存在: {upload_dir}")
    else:
        os.makedirs(upload_dir, exist_ok=True)
        print(f"   ✓ 已创建上传目录: {upload_dir}")
    print()
    
    # 2. 运行数据库迁移
    print("2. 运行数据库迁移...")
    try:
        from migrations.add_meeting_record_file_fields import upgrade
        upgrade()
        print("   ✓ 数据库迁移完成")
    except Exception as e:
        print(f"   ✗ 数据库迁移失败: {e}")
        print("   提示: 请确保数据库连接配置正确")
        return False
    print()
    
    # 3. 完成
    print("=" * 60)
    print("部署完成！")
    print("=" * 60)
    print()
    print("接下来的步骤:")
    print("1. 重启后端服务")
    print("2. 刷新前端页面")
    print("3. 测试文件上传功能")
    print()
    print("功能说明:")
    print("- '问题解决' 已改名为 '会议记录人'")
    print("- '问题待解决' 已改为 '会议纪要上传' (文件上传)")
    print("- 支持的文件格式: .pdf, .doc, .docx, .xls, .xlsx, .txt")
    print(f"- 文件存储位置: {upload_dir}")
    print()
    
    return True

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)

