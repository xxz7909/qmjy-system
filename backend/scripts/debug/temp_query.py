# 临时查询脚本 - 检查class_exam_scores表
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))

# 加载环境变量
from dotenv import load_dotenv
load_dotenv()

from sqlalchemy import create_engine, text

# 直接使用数据库URL
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:080910@localhost:5432/qm")

engine = create_engine(DATABASE_URL)

with engine.connect() as conn:
    # 查询所有记录
    result = conn.execute(text("""
        SELECT id, campus_name, class_name, course_name 
        FROM public.class_exam_scores 
        ORDER BY class_name, course_name
    """))
    rows = result.fetchall()
    
    print("=" * 60)
    print("class_exam_scores 表中的所有记录:")
    print("=" * 60)
    
    if not rows:
        print("表中没有数据!")
    else:
        for r in rows:
            print(f"ID: {r[0]}, 校区: {r[1]}, 班级: {r[2]}, 课程: {r[3]}")
        print("-" * 60)
        print(f"共 {len(rows)} 条记录")
        
        # 按班级分组统计
        class_courses = {}
        for r in rows:
            cls = r[2]
            if cls not in class_courses:
                class_courses[cls] = []
            class_courses[cls].append(r[3])
        
        print("\n按班级分组:")
        for cls, courses in class_courses.items():
            print(f"  班级 '{cls}': {len(courses)} 门课程 - {courses}")
