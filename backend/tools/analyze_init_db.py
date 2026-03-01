#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
分析init_db()函数会创建的数据库和表
"""

import sys
from pathlib import Path

# 添加backend路径到sys.path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

try:
    from app.core.config import settings, CAMPUS_CONFIGS, MODULE_CONFIGS
    from app.models.user import User, UserSession, UserRole, UserStatus
    from app.models.market import 投放明细表
    from app.models.partner import 合作方联系方式表
except ImportError as e:
    print(f"导入错误: {e}")
    print("请确保在项目根目录运行此脚本")
    sys.exit(1)

def analyze_databases():
    """分析会创建的数据库"""
    print("=" * 80)
    print("init_db() 函数会创建的数据库")
    print("=" * 80)
    
    print("\n1. 校区数据库 (7个):")
    print("-" * 60)
    for campus_code, config in CAMPUS_CONFIGS.items():
        print(f"  {campus_code:<12} -> {config['db_name']:<15} ({config['name']})")
    
    print("\n2. 功能模块数据库 (1个):")
    print("-" * 60)
    for module_code, config in MODULE_CONFIGS.items():
        print(f"  {module_code:<12} -> {config['db_name']:<15} ({config['name']})")
    
    print(f"\n总计: {len(CAMPUS_CONFIGS) + len(MODULE_CONFIGS)} 个数据库")

def analyze_tables():
    """分析会创建的表"""
    print("\n" + "=" * 80)
    print("init_db() 函数会创建的表")
    print("=" * 80)
    
    print("\n1. Account数据库中的表:")
    print("-" * 60)
    print("  users - 用户信息表")
    print("    - 主键: user_id (INT, AUTO_INCREMENT)")
    print("    - 基本信息: username, password_hash, real_name, email, phone")
    print("    - 组织信息: department, position, campus")
    print("    - 权限状态: role (ADMIN/MANAGER/TEACHER/CONSULTANT/STAFF/VIEWER)")
    print("    - 状态: status (ACTIVE/INACTIVE/SUSPENDED/PENDING)")
    print("    - 时间信息: created_at, updated_at, last_login")
    print("    - 其他: gender, entry_date, notes, is_superuser")
    print("    - 索引: username, email, department, campus, role, status, created_at")
    
    print("\n  user_sessions - 用户会话表")
    print("    - 主键: session_id (VARCHAR(255))")
    print("    - 关联: user_id (外键 -> users.user_id)")
    print("    - 会话信息: token, expires_at, created_at, is_active")
    print("    - 索引: user_id, expires_at, is_active")
    
    print("\n  投放明细表 - 市场投放数据表")
    print("    - 主键: 明细ID (INT, AUTO_INCREMENT)")
    print("    - 基本信息: 日期, 媒体来源, 消费金额")
    print("    - 投放数据: 展现量, 点击量, IP, PV")
    print("    - 转化数据: 对话量, 有效对话, 咨询量")
    print("    - 时间信息: 创建时间, 更新时间")
    print("    - 索引: 日期, 媒体来源")
    
    print("\n2. 市场数据库中的表:")
    print("-" * 60)
    print("  投放明细表 - 市场投放数据表")
    print("    - 与Account数据库中的投放明细表结构相同")
    print("    - 专门用于市场模块的数据管理")

def analyze_initial_data():
    """分析初始数据"""
    print("\n" + "=" * 80)
    print("init_db() 函数会插入的初始数据")
    print("=" * 80)
    
    print("\n1. 默认管理员用户:")
    print("-" * 60)
    print("  username: admin")
    print("  password: admin123 (bcrypt加密)")
    print("  real_name: 系统管理员")
    print("  email: admin@example.com")
    print("  department: 管理中心")
    print("  position: 系统管理员")
    print("  campus: 总部")
    print("  role: ADMIN")
    print("  status: ACTIVE")
    print("  is_superuser: True")
    print("  gender: 男")
    
    print("\n2. 所有校区员工数据:")
    print("-" * 60)
    print("  管理中心: 25人")
    print("  盛邦校区: 34人")
    print("  冀美校区: 32人")
    print("  晋美校区: 27人")
    print("  石美校区: 30人")
    print("  原美校区: 19人")
    print("  太美校区: 5人")
    print("  桂美校区: 19人")
    print("  总计: 191人")
    
    print("\n3. 员工角色分布:")
    print("-" * 60)
    print("  admin: 17人 (管理员)")
    print("  manager: 74人 (部门经理)")
    print("  teacher: 17人 (教师)")
    print("  staff: 62人 (普通员工)")

def analyze_execution_flow():
    """分析执行流程"""
    print("\n" + "=" * 80)
    print("init_db() 函数执行流程")
    print("=" * 80)
    
    print("\n1. 创建所有数据库")
    print("   - 调用 create_all_databases()")
    print("   - 创建7个校区数据库")
    print("   - 创建1个功能模块数据库")
    
    print("\n2. 创建Account数据库的表")
    print("   - 调用 Base.metadata.create_all(bind=engine)")
    print("   - 创建 users 表")
    print("   - 创建 user_sessions 表")
    print("   - 创建 投放明细表")
    
    print("\n3. 创建市场数据库的表")
    print("   - 创建市场数据库引擎")
    print("   - 调用 MarketBase.metadata.create_all()")
    print("   - 创建 投放明细表")
    
    print("\n4. 插入种子数据")
    print("   - 检查是否存在admin用户")
    print("   - 如果不存在，创建默认管理员用户")
    print("   - 检查用户总数")
    print("   - 如果只有admin用户，导入所有校区员工数据")
    
    print("\n5. 数据导入")
    print("   - 调用 import_all_campus_employees()")
    print("   - 执行7个校区的员工数据导入脚本")
    print("   - 生成bcrypt密码哈希")
    print("   - 插入到Account数据库的users表")

def main():
    """主函数"""
    print("清美教育管理系统 - init_db() 函数分析")
    print("=" * 80)
    print(f"当前配置数据库: {settings.DB_NAME}")
    print(f"数据库服务器: {settings.DB_HOST}:{settings.DB_PORT}")
    
    # 分析数据库
    analyze_databases()
    
    # 分析表结构
    analyze_tables()
    
    # 分析初始数据
    analyze_initial_data()
    
    # 分析执行流程
    analyze_execution_flow()
    
    print("\n" + "=" * 80)
    print("总结")
    print("=" * 80)
    print("init_db() 函数会:")
    print("1. 创建 8 个数据库 (7个校区 + 1个功能模块)")
    print("2. 创建 4 个表 (users, user_sessions, 投放明细表 x2)")
    print("3. 插入 1 个默认管理员用户")
    print("4. 导入 191 个校区员工数据")
    print("5. 完成完整的系统初始化")

if __name__ == "__main__":
    main()
