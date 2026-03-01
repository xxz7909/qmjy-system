#!/usr/bin/env python3
"""
创建admin用户的Python脚本
包含SQL操作和bcrypt密码哈希生成
"""

import pymysql
import sys
import os
from datetime import datetime

# 添加backend路径到sys.path，以便导入安全模块
backend_path = os.path.join(os.path.dirname(__file__), '..', 'backend')
if backend_path not in sys.path:
    sys.path.insert(0, backend_path)

try:
    from app.core.security import security_manager
except ImportError as e:
    print(f"导入安全模块失败: {e}")
    print(f"尝试的路径: {backend_path}")
    print("请确保在项目根目录运行此脚本")
    sys.exit(1)

class AdminUserCreator:
    """Admin用户创建器"""
    
    def __init__(self, host='localhost', port=3306, user='root', password='1234', database='市场'):
        """
        初始化数据库连接参数
        
        Args:
            host: 数据库主机
            port: 数据库端口
            user: 数据库用户名
            password: 数据库密码
            database: 数据库名称
        """
        self.host = host
        self.port = port
        self.user = user
        self.password = password
        self.database = database
        self.connection = None
    
    def connect(self):
        """连接到数据库"""
        try:
            self.connection = pymysql.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.password,
                database=self.database,
                charset='utf8mb4',
                autocommit=False
            )
            print(f"✅ 成功连接到数据库: {self.database}")
            return True
        except Exception as e:
            print(f"❌ 数据库连接失败: {e}")
            return False
    
    def disconnect(self):
        """断开数据库连接"""
        if self.connection:
            self.connection.close()
            print("🔌 数据库连接已关闭")
    
    def check_admin_exists(self):
        """检查admin用户是否已存在"""
        try:
            with self.connection.cursor() as cursor:
                cursor.execute("SELECT COUNT(*) FROM users WHERE username = 'admin'")
                count = cursor.fetchone()[0]
                return count > 0
        except Exception as e:
            print(f"❌ 检查admin用户失败: {e}")
            return False
    
    def delete_admin_user(self):
        """删除现有的admin用户"""
        try:
            with self.connection.cursor() as cursor:
                cursor.execute("DELETE FROM users WHERE username = 'admin'")
                affected_rows = cursor.rowcount
                if affected_rows > 0:
                    print(f"🗑️ 已删除现有admin用户 (影响行数: {affected_rows})")
                else:
                    print("ℹ️ 没有找到现有的admin用户")
                return True
        except Exception as e:
            print(f"❌ 删除admin用户失败: {e}")
            return False
    
    def create_admin_user(self, password='admin'):
        """
        创建新的admin用户
        
        Args:
            password: admin用户密码
        """
        try:
            # 生成bcrypt密码哈希
            print(f"🔐 生成密码哈希...")
            password_hash = security_manager.get_password_hash(password)
            print(f"✅ 密码哈希生成成功: {password_hash[:20]}...")
            
            # 准备SQL语句
            sql = """
            INSERT INTO users (
                username,
                password_hash,
                real_name,
                email,
                department,
                position,
                campus,
                role,
                status,
                is_superuser,
                gender,
                created_at,
                updated_at
            ) VALUES (
                %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
            )
            """
            
            # 准备数据
            now = datetime.now()
            data = (
                'admin',                    # username
                password_hash,              # password_hash
                '系统管理员',               # real_name
                'admin@example.com',         # email
                '管理中心',                 # department
                '系统管理员',               # position
                '总部',                     # campus
                'admin',                    # role
                'active',                   # status
                True,                       # is_superuser
                '男',                       # gender
                now,                        # created_at
                now                         # updated_at
            )
            
            # 执行SQL
            with self.connection.cursor() as cursor:
                cursor.execute(sql, data)
                self.connection.commit()
                print("✅ admin用户创建成功")
                return True
                
        except Exception as e:
            print(f"❌ 创建admin用户失败: {e}")
            if self.connection:
                self.connection.rollback()
            return False
    
    def verify_admin_user(self):
        """验证admin用户是否创建成功"""
        try:
            with self.connection.cursor(pymysql.cursors.DictCursor) as cursor:
                cursor.execute("""
                    SELECT 
                        user_id,
                        username,
                        real_name,
                        email,
                        department,
                        position,
                        campus,
                        role,
                        status,
                        is_superuser,
                        gender,
                        created_at,
                        updated_at
                    FROM users 
                    WHERE username = 'admin'
                """)
                result = cursor.fetchone()
                
                if result:
                    print("✅ admin用户验证成功:")
                    print(f"   - 用户ID: {result['user_id']}")
                    print(f"   - 用户名: {result['username']}")
                    print(f"   - 真实姓名: {result['real_name']}")
                    print(f"   - 邮箱: {result['email']}")
                    print(f"   - 部门: {result['department']}")
                    print(f"   - 角色: {result['role']}")
                    print(f"   - 状态: {result['status']}")
                    print(f"   - 超级用户: {result['is_superuser']}")
                    print(f"   - 创建时间: {result['created_at']}")
                    return True
                else:
                    print("❌ admin用户验证失败: 未找到用户")
                    return False
                    
        except Exception as e:
            print(f"❌ 验证admin用户失败: {e}")
            return False
    
    def run(self, password='admin', force_recreate=False):
        """
        运行完整的admin用户创建流程
        
        Args:
            password: admin用户密码
            force_recreate: 是否强制重新创建
        """
        print("=" * 60)
        print("🚀 开始创建admin用户")
        print("=" * 60)
        
        # 连接数据库
        if not self.connect():
            return False
        
        try:
            # 检查admin用户是否存在
            admin_exists = self.check_admin_exists()
            
            if admin_exists:
                if force_recreate:
                    print("🔄 强制重新创建admin用户...")
                    if not self.delete_admin_user():
                        return False
                else:
                    print("⚠️ admin用户已存在")
                    choice = input("是否要重新创建? (y/N): ").strip().lower()
                    if choice in ['y', 'yes']:
                        if not self.delete_admin_user():
                            return False
                    else:
                        print("❌ 操作已取消")
                        return False
            
            # 创建admin用户
            print(f"👤 创建admin用户 (密码: {password})...")
            if not self.create_admin_user(password):
                return False
            
            # 验证创建结果
            print("🔍 验证admin用户...")
            if not self.verify_admin_user():
                return False
            
            print("=" * 60)
            print("🎉 admin用户创建完成!")
            print(f"📝 登录信息:")
            print(f"   - 用户名: admin")
            print(f"   - 密码: {password}")
            print("=" * 60)
            return True
            
        finally:
            self.disconnect()

def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description='创建admin用户')
    parser.add_argument('--host', default='localhost', help='数据库主机 (默认: localhost)')
    parser.add_argument('--port', type=int, default=3306, help='数据库端口 (默认: 3306)')
    parser.add_argument('--user', default='root', help='数据库用户名 (默认: root)')
    parser.add_argument('--password', default='1234', help='数据库密码 (默认: 1234)')
    parser.add_argument('--database', default='市场', help='数据库名称 (默认: 市场)')
    parser.add_argument('--admin-password', default='admin', help='admin用户密码 (默认: admin)')
    parser.add_argument('--force', action='store_true', help='强制重新创建admin用户')
    
    args = parser.parse_args()
    
    # 创建AdminUserCreator实例
    creator = AdminUserCreator(
        host=args.host,
        port=args.port,
        user=args.user,
        password=args.password,
        database=args.database
    )
    
    # 运行创建流程
    success = creator.run(
        password=args.admin_password,
        force_recreate=args.force
    )
    
    if success:
        print("✅ 脚本执行成功")
        sys.exit(0)
    else:
        print("❌ 脚本执行失败")
        sys.exit(1)

if __name__ == "__main__":
    main()
