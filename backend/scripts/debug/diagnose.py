#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Windows Server 2019 数据库连接诊断脚本
运行: python diagnose.py
"""

import sys
import os

print("=" * 60)
print("Windows Server 2019 数据库连接诊断")
print("=" * 60)

# 1. 检查 Python 版本
print(f"\n[1] Python 版本: {sys.version}")
print(f"    平台: {sys.platform}")

# 2. 检查当前目录
print(f"\n[2] 当前工作目录: {os.getcwd()}")

# 3. 检查环境变量
print("\n[3] 数据库相关环境变量:")
db_vars = ['DB_HOST', 'DB_PORT', 'DB_USER', 'DB_PASSWORD', 'DB_NAME', 'APP_ENV']
for var in db_vars:
    value = os.environ.get(var, '(未设置)')
    if var == 'DB_PASSWORD' and value != '(未设置)':
        value = '***' + value[-2:] if len(value) > 2 else '***'
    print(f"    {var}: {value}")

# 4. 检查 .env.test 文件
print("\n[4] 检查配置文件:")
from pathlib import Path
project_root = Path(__file__).resolve().parent.parent
env_files = ['.env', '.env.test', '.env.development', '.env.production']
for env_file in env_files:
    env_path = project_root / env_file
    if env_path.exists():
        print(f"    ✓ {env_file} 存在: {env_path}")
    else:
        print(f"    ✗ {env_file} 不存在")

# 5. 检查 psycopg3 是否安装
print("\n[5] 检查数据库驱动:")
try:
    import psycopg
    print(f"    ✓ psycopg3 已安装: {psycopg.__version__}")
except ImportError as e:
    print(f"    ✗ psycopg3 未安装: {e}")
    print("      请运行: pip install 'psycopg[binary]==3.2.3'")

try:
    import psycopg2
    print(f"    ✓ psycopg2 已安装 (旧版)")
except ImportError:
    print("    ○ psycopg2 未安装 (正常，我们使用 psycopg3)")

# 6. 检查 PostgreSQL 连接
print("\n[6] 测试 PostgreSQL 连接:")

# 从 .env.test 读取配置
db_config = {
    'host': 'localhost',
    'port': 5432,
    'user': 'postgres',
    'password': '1234',
    'dbname': 'qmjy'
}

env_test_path = project_root / '.env.test'
if env_test_path.exists():
    try:
        with open(env_test_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    key = key.strip()
                    value = value.strip()
                    if key == 'DB_HOST':
                        db_config['host'] = value
                    elif key == 'DB_PORT':
                        db_config['port'] = int(value)
                    elif key == 'DB_USER':
                        db_config['user'] = value
                    elif key == 'DB_PASSWORD':
                        db_config['password'] = value
                    elif key == 'DB_NAME':
                        db_config['dbname'] = value
        print(f"    从 .env.test 读取配置成功")
    except Exception as e:
        print(f"    读取 .env.test 失败: {e}")

print(f"    连接参数: host={db_config['host']}, port={db_config['port']}, user={db_config['user']}, dbname={db_config['dbname']}")

# 尝试用 psycopg3 连接
try:
    import psycopg
    conn_str = f"host={db_config['host']} port={db_config['port']} user={db_config['user']} password={db_config['password']} dbname=postgres"
    print(f"    尝试连接到 postgres 数据库...")
    
    with psycopg.connect(conn_str) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT version();")
            version = cur.fetchone()[0]
            print(f"    ✓ PostgreSQL 连接成功!")
            print(f"      版本: {version[:50]}...")
            
            # 检查目标数据库是否存在
            cur.execute("SELECT datname FROM pg_database WHERE datname = %s", (db_config['dbname'],))
            if cur.fetchone():
                print(f"    ✓ 数据库 '{db_config['dbname']}' 存在")
            else:
                print(f"    ✗ 数据库 '{db_config['dbname']}' 不存在!")
                print(f"      请创建数据库: CREATE DATABASE {db_config['dbname']};")
                
except Exception as e:
    print(f"    ✗ PostgreSQL 连接失败: {e}")
    print("\n    可能的原因:")
    print("    1. PostgreSQL 服务未启动")
    print("    2. 用户名/密码错误")
    print("    3. 防火墙阻止了 5432 端口")
    print("    4. pg_hba.conf 未允许本地连接")
    print("\n    检查 PostgreSQL 服务:")
    print("       sc query postgresql*")
    print("       或: net start postgresql*")

# 7. 检查 SQLAlchemy 连接
print("\n[7] 测试 SQLAlchemy 连接:")
try:
    from sqlalchemy import create_engine, text
    
    # 使用 psycopg3 驱动
    db_url = f"postgresql+psycopg://{db_config['user']}:{db_config['password']}@{db_config['host']}:{db_config['port']}/{db_config['dbname']}"
    print(f"    连接 URL: postgresql+psycopg://***@{db_config['host']}:{db_config['port']}/{db_config['dbname']}")
    
    engine = create_engine(db_url, echo=False)
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        print(f"    ✓ SQLAlchemy + psycopg3 连接成功!")
        
except Exception as e:
    print(f"    ✗ SQLAlchemy 连接失败: {e}")

# 8. 检查网络端口
print("\n[8] 检查网络端口:")
import socket
ports_to_check = [5432, 8000, 5173]
for port in ports_to_check:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    result = sock.connect_ex(('127.0.0.1', port))
    if result == 0:
        print(f"    ✓ 端口 {port} 已被占用/监听")
    else:
        print(f"    ○ 端口 {port} 空闲")
    sock.close()

print("\n" + "=" * 60)
print("诊断完成!")
print("=" * 60)
