# 用途: 检查考试成绩表是否存在与数据。
"""检查班级考试成绩记录数量"""
import sys
sys.path.insert(0, '.')

from app.core.database import engine
from sqlalchemy import text

with engine.connect() as conn:
    # 查看class_exam_scores表中的数据
    result = conn.execute(text("""
        SELECT id, campus_name, class_name, course_name, instructor_name
        FROM public.class_exam_scores
        WHERE class_name = '测试班级'
        ORDER BY id
    """))
    print("测试班级的考试成绩记录:")
    rows = result.fetchall()
    for row in rows:
        print(f"  ID: {row[0]}, 校区: {row[1]}, 班级: {row[2]}, 课程: {row[3]}, 讲师: {row[4]}")
    print(f"\n共 {len(rows)} 条记录")
