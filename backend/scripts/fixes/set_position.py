"""设置用户职位"""
import asyncio
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from app.models.user import User

# 数据库连接
DATABASE_URL = "postgresql+psycopg://qmdata_admin:qmdatapassword123@localhost:5432/account"
engine = create_engine(DATABASE_URL, echo=True)
Session = sessionmaker(bind=engine)

def set_user_position(username: str, position: str):
    """设置用户职位"""
    session = Session()
    try:
        # 查找用户
        user = session.query(User).filter(User.username == username).first()
        if not user:
            print(f"用户 {username} 不存在")
            return
        
        # 更新职位
        old_position = user.position
        user.position = position
        session.commit()
        
        print(f"✅ 更新成功:")
        print(f"  用户: {user.real_name} ({username})")
        print(f"  部门: {user.department}")
        print(f"  职位: {old_position} -> {position}")
        print(f"  校区: {user.campus}")
        
    except Exception as e:
        print(f"❌ 错误: {e}")
        session.rollback()
    finally:
        session.close()

if __name__ == "__main__":
    print("=== 设置用户职位 ===\n")
    
    # 设置杜鹏涛为学术总监
    set_user_position("dupengpao", "学术总监")
    
    print("\n设置完成！")
    print("\n职位说明:")
    print("  - 董事长: 可访问所有内容")
    print("  - 学术总监: 可访问所有内容")
    print("  - 其他职位: 根据部门和菜单配置的 requiredPositions 限制访问")
