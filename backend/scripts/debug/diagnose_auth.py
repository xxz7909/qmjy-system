"""诊断权限问题"""
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from app.models.user import User

# 数据库连接
DATABASE_URL = "postgresql+psycopg://qmdata_admin:qmdatapassword123@localhost:5432/account"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)

def check_user_info(username: str):
    """检查用户信息"""
    session = Session()
    try:
        user = session.query(User).filter(User.username == username).first()
        if not user:
            print(f"❌ 用户 {username} 不存在")
            return
        
        print(f"\n{'='*60}")
        print(f"用户信息: {user.real_name} ({username})")
        print(f"{'='*60}")
        print(f"  部门 (department): {user.department or '未设置'}")
        print(f"  职位 (position):   {user.position or '未设置'}")
        print(f"  校区 (campus):     {user.campus or '未设置'}")
        print(f"  角色 (role):       {user.role.value if user.role else '未设置'}")
        print(f"  超级用户:          {user.is_superuser}")
        print(f"{'='*60}\n")
        
        # 检查问题
        issues = []
        if not user.department:
            issues.append("⚠️  部门未设置 - 用户可能访问所有菜单")
        if not user.position:
            issues.append("⚠️  职位未设置 - 无法进行职位限制")
        
        if issues:
            print("发现的问题:")
            for issue in issues:
                print(f"  {issue}")
        else:
            print("✅ 用户信息配置完整")
            
        # 权限说明
        print("\n权限规则:")
        if user.position in ['董事长', '学术总监']:
            print("  ✅ 高级管理员 - 可访问所有菜单和数据")
        elif user.department == '学术部':
            print("  📋 学术部用户 - 只能访问:")
            print("     - 学术部相关菜单")
            print("     - 标记为 common 的公共菜单")
            print("     - 教质部的班档案表（特殊权限）")
            print("  ❌ 不能访问:")
            print("     - 教质部其他菜单")
        elif user.department == '教质部':
            print("  📋 教质部用户 - 只能访问:")
            print("     - 教质部相关菜单")
            print("     - 标记为 common 的公共菜单")
            print("  ❌ 不能访问:")
            print("     - 学术部菜单")
            
    finally:
        session.close()

if __name__ == "__main__":
    print("\n" + "="*60)
    print("权限系统诊断工具")
    print("="*60)
    
    # 检查李建峰
    check_user_info("lijianfeng")
    
    # 检查杜鹏涛
    check_user_info("dupengpao")
    
    print("\n" + "="*60)
    print("重要提示:")
    print("="*60)
    print("1. 如果修改了 department 或 position 字段")
    print("2. 用户必须重新登录才能生效")
    print("3. 因为用户信息存储在前端的 localStorage 中")
    print("4. 或者清除浏览器的 localStorage 缓存")
    print("="*60 + "\n")
