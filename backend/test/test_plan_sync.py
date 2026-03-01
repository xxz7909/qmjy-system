"""
测试003表和007表的计划数据同步功能
"""
import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

# 数据库连接
DATABASE_URL = "os.getenv("DATABASE_URL", "postgresql://postgres:change-me@localhost:5432/qmjy")"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

def test_table_structure():
    """测试表结构是否包含数据类型字段"""
    print("=" * 60)
    print("测试1: 检查表结构")
    print("=" * 60)

    db = SessionLocal()
    try:
        # 检查咨询师月度计划数据表
        result = db.execute(text("""
            SELECT column_name, data_type
            FROM information_schema.columns
            WHERE table_schema = 'consult'
              AND table_name = '咨询师月度计划数据'
            ORDER BY ordinal_position
        """))

        print("\n咨询师月度计划数据表结构:")
        for row in result:
            print(f"  - {row.column_name}: {row.data_type}")

        # 检查校区月度财务数据表
        result = db.execute(text("""
            SELECT column_name, data_type
            FROM information_schema.columns
            WHERE table_schema = 'consult'
              AND table_name = '校区月度财务数据'
            ORDER BY ordinal_position
        """))

        print("\n校区月度财务数据表结构:")
        for row in result:
            print(f"  - {row.column_name}: {row.data_type}")

    except Exception as e:
        print(f"❌ 错误: {e}")
    finally:
        db.close()

def test_plan_data_by_type():
    """测试按类型查询计划数据"""
    print("\n" + "=" * 60)
    print("测试2: 按类型查询计划数据")
    print("=" * 60)

    db = SessionLocal()
    try:
        # 查询所有数据类型
        result = db.execute(text("""
            SELECT DISTINCT 数据类型
            FROM consult.咨询师月度计划数据
            WHERE 数据类型 IS NOT NULL
            ORDER BY 数据类型
        """))

        print("\n现有数据类型:")
        types = []
        for row in result:
            types.append(row[0])
            print(f"  - {row[0]}")

        if not types:
            print("  (无数据)")

        # 查询每种类型的数据量
        for data_type in ['网络', '渠道', '口碑', '网络_咨询师', '渠道_咨询师', '口碑_咨询师']:
            result = db.execute(text("""
                SELECT COUNT(*) as cnt
                FROM consult.咨询师月度计划数据
                WHERE 数据类型 = :data_type
            """), {"data_type": data_type})

            count = result.scalar()
            print(f"\n{data_type}: {count} 条记录")

    except Exception as e:
        print(f"❌ 错误: {e}")
    finally:
        db.close()

def test_financial_data():
    """测试校区月度财务数据"""
    print("\n" + "=" * 60)
    print("测试3: 校区月度财务数据")
    print("=" * 60)

    db = SessionLocal()
    try:
        # 查询所有数据类型
        result = db.execute(text("""
            SELECT DISTINCT 数据类型
            FROM consult.校区月度财务数据
            WHERE 数据类型 IS NOT NULL
            ORDER BY 数据类型
        """))

        print("\n现有数据类型:")
        for row in result:
            print(f"  - {row[0]}")

        # 查询每种类型的数据量
        for data_type in ['SEM', '新媒体', '市场口碑', '网络合作伙伴', '渠道', '口碑']:
            result = db.execute(text("""
                SELECT COUNT(*) as cnt,
                       SUM(COALESCE(计划收入, 0)) as total_income,
                       SUM(COALESCE(计划招生, 0)) as total_enrollment
                FROM consult.校区月度财务数据
                WHERE 数据类型 = :data_type
            """), {"data_type": data_type})

            row = result.fetchone()
            if row and row.cnt > 0:
                print(f"\n{data_type}:")
                print(f"  记录数: {row.cnt}")
                print(f"  计划收入总计: {row.total_income:,.0f}")
                print(f"  计划招生总计: {row.total_enrollment}")

    except Exception as e:
        print(f"❌ 错误: {e}")
    finally:
        db.close()

def test_insert_sample_data():
    """插入测试数据"""
    print("\n" + "=" * 60)
    print("测试4: 插入测试数据")
    print("=" * 60)

    db = SessionLocal()
    try:
        # 插入网络类型的咨询师计划数据
        db.execute(text("""
            INSERT INTO consult.咨询师月度计划数据
            (校区, 年份, 月份, 咨询师, 计划收入, 计划招生, 数据类型, 创建时间, 更新时间)
            VALUES
            ('测试校区', 2026, 1, '张三', 50000, 10, '网络_咨询师', NOW(), NOW()),
            ('测试校区', 2026, 1, '李四', 60000, 12, '渠道_咨询师', NOW(), NOW()),
            ('测试校区', 2026, 1, '王五', 40000, 8, '口碑_咨询师', NOW(), NOW())
            ON CONFLICT DO NOTHING
        """))

        db.commit()
        print("✅ 测试数据插入成功")

        # 查询插入的数据
        result = db.execute(text("""
            SELECT 咨询师, 数据类型, 计划收入, 计划招生
            FROM consult.咨询师月度计划数据
            WHERE 校区 = '测试校区' AND 年份 = 2026 AND 月份 = 1
            ORDER BY 咨询师
        """))

        print("\n插入的测试数据:")
        for row in result:
            print(f"  {row.咨询师} ({row.数据类型}): 收入={row.计划收入:,.0f}, 招生={row.计划招生}")

    except Exception as e:
        db.rollback()
        print(f"❌ 错误: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    print("开始测试003表和007表的计划数据同步功能\n")

    test_table_structure()
    test_plan_data_by_type()
    test_financial_data()
    test_insert_sample_data()

    print("\n" + "=" * 60)
    print("测试完成")
    print("=" * 60)
