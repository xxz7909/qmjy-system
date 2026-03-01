"""
添加 数据类型 字段到 咨询师月度计划数据 表
用于支持按数据类型（SEM/新媒体/口碑等）分类存储计划数据
"""

from sqlalchemy import text
from app.core.database import engine

def add_data_type_column():
    """添加数据类型字段"""
    with engine.connect() as conn:
        # 检查字段是否已存在
        check_sql = text("""
            SELECT column_name 
            FROM information_schema.columns 
            WHERE table_schema = 'consult' 
            AND table_name = '咨询师月度计划数据' 
            AND column_name = '数据类型'
        """)
        
        result = conn.execute(check_sql)
        exists = result.fetchone() is not None
        
        if exists:
            print("✅ 字段 '数据类型' 已存在，无需添加")
            return
        
        # 添加字段
        alter_sql = text("""
            ALTER TABLE consult."咨询师月度计划数据"
            ADD COLUMN "数据类型" VARCHAR(50) DEFAULT '汇总';
        """)
        
        conn.execute(alter_sql)
        conn.commit()
        
        print("✅ 成功添加字段 '数据类型' 到 咨询师月度计划数据 表")
        
        # 添加注释
        comment_sql = text("""
            COMMENT ON COLUMN consult."咨询师月度计划数据"."数据类型" IS 
            '数据类型/量来源：SEM/新媒体/市场口碑/合作伙伴/口碑/渠道/校区新媒体/汇总'
        """)
        
        conn.execute(comment_sql)
        conn.commit()
        
        print("✅ 成功添加字段注释")
        
        # 更新唯一约束
        print("\n⚠️  需要手动更新唯一约束！")
        print("请执行以下SQL：")
        print("""
-- 1. 删除旧的唯一约束（如果存在）
ALTER TABLE consult."咨询师月度计划数据" 
DROP CONSTRAINT IF EXISTS uq_consultant_plan_year_month_campus_consultant;

-- 2. 添加新的唯一约束（包含数据类型）
ALTER TABLE consult."咨询师月度计划数据"
ADD CONSTRAINT uq_consultant_plan_year_month_campus_consultant_type
UNIQUE ("年份", "月份", "校区", "咨询师", "数据类型");

-- 3. 添加新索引
CREATE INDEX IF NOT EXISTS idx_consultant_plan_年份_校区_数据类型
ON consult."咨询师月度计划数据"("年份", "校区", "数据类型");
        """)

if __name__ == "__main__":
    try:
        add_data_type_column()
    except Exception as e:
        print(f"❌ 错误: {e}")
        import traceback
        traceback.print_exc()
