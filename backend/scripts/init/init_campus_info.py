"""
初始化校区信息表
在 public schema 中创建 campus_info 表并填充默认数据
"""
import sys
import os

# 添加项目根目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy import create_engine, Column, Integer, String, DateTime, Index
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

# 直接构建数据库URL，避免复杂的导入链
from dotenv import load_dotenv

# 加载环境变量
env_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env.development')
if os.path.exists(env_file):
    load_dotenv(env_file)
else:
    load_dotenv()

DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = os.getenv('DB_PORT', '5432')
DB_USER = os.getenv('DB_USER', 'postgres')
DB_PASSWORD = os.getenv('DB_PASSWORD', 'postgres')
DB_NAME = os.getenv('DB_NAME', 'qm_system')

DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# 定义Base和Model
Base = declarative_base()

class CampusInfo(Base):
    """校区信息表 - 存储在public schema"""
    __tablename__ = "campus_info"
    __table_args__ = (
        Index('ix_campus_info_name', 'name'),
        Index('ix_campus_info_status', 'status'),
        Index('ix_campus_info_sort_order', 'sort_order'),
        {"schema": "public"}
    )
    
    id = Column(Integer, primary_key=True, autoincrement=True, comment="主键ID")
    name = Column(String(50), nullable=False, unique=True, comment="校区名称")
    code = Column(String(20), nullable=True, comment="校区代码")
    website = Column(String(255), nullable=True, default='#', comment="PC端网站地址")
    mobile_website = Column(String(255), nullable=True, default='#', comment="移动端网站地址")
    status = Column(String(20), nullable=True, default='active', comment="状态: active/inactive/maintenance")
    color = Column(String(20), nullable=True, default='#1890ff', comment="主题色")
    description = Column(String(500), nullable=True, comment="校区描述")
    address = Column(String(255), nullable=True, comment="校区地址")
    phone = Column(String(50), nullable=True, comment="联系电话")
    email = Column(String(100), nullable=True, comment="联系邮箱")
    sort_order = Column(Integer, nullable=True, default=0, comment="排序序号")
    created_at = Column(DateTime, default=datetime.utcnow, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, comment="更新时间")


def init_campus_info_table():
    """初始化校区信息表"""
    print(f"连接数据库: {DB_HOST}:{DB_PORT}/{DB_NAME}")
    
    engine = create_engine(DATABASE_URL)
    
    # 创建表（如果不存在）
    print("创建 campus_info 表...")
    Base.metadata.create_all(bind=engine, tables=[CampusInfo.__table__])
    print("表创建完成")
    
    # 创建会话
    Session = sessionmaker(bind=engine)
    session = Session()
    
    try:
        # 检查是否已有数据
        existing_count = session.query(CampusInfo).count()
        if existing_count > 0:
            print(f"表中已有 {existing_count} 条数据，跳过初始化")
            return
        
        # 插入默认校区数据
        default_campuses = [
            {"name": "盛邦校区", "website": "http://tsingmei.net", "mobile_website": "http://wap.tsingmei.net/", "color": "#1890ff", "sort_order": 1},
            {"name": "冀美校区", "website": "http://www.qingmeijy.com", "mobile_website": "http://wap.qingmeijy.com", "color": "#52c41a", "sort_order": 2},
            {"name": "石美校区", "website": "#", "mobile_website": "#", "color": "#f5222d", "sort_order": 3},
            {"name": "晋美校区", "website": "http://www.qingmeijy.cn", "mobile_website": "http://wap.qingmeijy.cn", "color": "#faad14", "sort_order": 4},
            {"name": "原美校区", "website": "http://www.qingmeiys.com", "mobile_website": "http://wap.qingmeiys.com", "color": "#722ed1", "sort_order": 5},
            {"name": "太美校区", "website": "#", "mobile_website": "#", "color": "#000000", "sort_order": 6},
            {"name": "桂美校区", "website": "http://www.tsingmeiit.com", "mobile_website": "http://wap.tsingmeiit.com", "color": "#1890ff", "sort_order": 7},
            {"name": "黔美校区", "website": "#", "mobile_website": "#", "color": "#eb2f96", "sort_order": 8},
        ]
        
        print("插入默认校区数据...")
        for campus_data in default_campuses:
            campus = CampusInfo(
                name=campus_data["name"],
                website=campus_data["website"],
                mobile_website=campus_data["mobile_website"],
                color=campus_data["color"],
                sort_order=campus_data["sort_order"],
                status="active",
            )
            session.add(campus)
        
        session.commit()
        print(f"成功插入 {len(default_campuses)} 条校区数据")
        
    except Exception as e:
        session.rollback()
        print(f"错误: {e}")
        raise
    finally:
        session.close()


def main():
    """主函数"""
    print("=" * 50)
    print("初始化校区信息表")
    print("=" * 50)
    
    try:
        init_campus_info_table()
        print("\n" + "=" * 50)
        print("初始化完成!")
        print("=" * 50)
    except Exception as e:
        print(f"\n初始化失败: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
