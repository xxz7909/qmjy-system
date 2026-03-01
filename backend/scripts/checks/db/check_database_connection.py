#!/usr/bin/env python3
# 用途: 检查数据库连接配置是否可用。
# -*- coding: utf-8 -*-
"""
检查当前数据库连接配置
确认插入用户数据时连接的是哪个数据库
"""

import sys
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

try:
    from app.core.config import settings
    from app.core.database import engine, SessionLocal
    from sqlalchemy import text
except ImportError as e:
    print(f"导入错误: {e}")
    print("请确保在项目根目录运行此脚本")
    sys.exit(1)

def check_database_connection():
    """检查数据库连接配置"""
    print("清美教育管理系统 - 数据库连接检查")
    print("=" * 60)
    
    # 1. 显示配置信息
    print("当前配置:")
    print(f"  数据库主机: {settings.DB_HOST}")
    print(f"  数据库端口: {settings.DB_PORT}")
    print(f"  数据库用户: {settings.DB_USER}")
    print(f"  数据库名称: {settings.DB_NAME}")
    print(f"  校区名称: {settings.CAMPUS_NAME}")
    print(f"  校区代码: {settings.CAMPUS_CODE}")
    
    # 2. 显示数据库连接URL
    print(f"\n数据库连接URL:")
    print(f"  {settings.DATABASE_URL}")
    
    # 3. 测试实际连接
    print(f"\n测试数据库连接...")
    try:
        with engine.connect() as conn:
            # 查询当前数据库
            result = conn.execute(text("SELECT DATABASE() as current_db"))
            current_db = result.fetchone()[0]
            print(f"  当前连接的数据库: {current_db}")
            
            # 查询数据库版本
            result = conn.execute(text("SELECT VERSION() as version"))
            version = result.fetchone()[0]
            print(f"  MySQL版本: {version}")
            
            # 查询数据库字符集
            result = conn.execute(text("SELECT @@character_set_database as charset"))
            charset = result.fetchone()[0]
            print(f"  数据库字符集: {charset}")
            
            # 检查users表是否存在
            result = conn.execute(text("SHOW TABLES LIKE 'users'"))
            table_exists = result.fetchone() is not None
            print(f"  users表存在: {'是' if table_exists else '否'}")
            
            if table_exists:
                # 查询users表结构
                result = conn.execute(text("DESCRIBE users"))
                columns = result.fetchall()
                print(f"  users表列数: {len(columns)}")
                
                # 查询用户数量
                result = conn.execute(text("SELECT COUNT(*) as user_count FROM users"))
                user_count = result.fetchone()[0]
                print(f"  当前用户数量: {user_count}")
                
                # 查询各校区用户数量
                result = conn.execute(text("""
                    SELECT campus, COUNT(*) as count 
                    FROM users 
                    GROUP BY campus 
                    ORDER BY count DESC
                """))
                campus_stats = result.fetchall()
                print(f"  按校区统计:")
                for campus, count in campus_stats:
                    print(f"    {campus or '未设置'}: {count} 人")
            
    except Exception as e:
        print(f"  连接失败: {e}")
        return False
    
    # 4. 验证配置是否正确
    print(f"\n验证结果:")
    if current_db == settings.DB_NAME:
        print(f"  [正确] 连接的数据库与配置一致: {current_db}")
    else:
        print(f"  [错误] 连接的数据库与配置不一致!")
        print(f"    配置的数据库: {settings.DB_NAME}")
        print(f"    实际连接的数据库: {current_db}")
        return False
    
    return True

def main():
    """主函数"""
    success = check_database_connection()
    
    if success:
        print(f"\n[完成] 数据库连接检查通过!")
        print(f"确认: 插入用户数据时连接的是 '{settings.DB_NAME}' 数据库")
    else:
        print(f"\n[错误] 数据库连接检查失败!")
        sys.exit(1)

if __name__ == "__main__":
    main()
