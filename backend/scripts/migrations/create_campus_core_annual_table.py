"""
创建校区核心年度数据表

用于保存01核心数据看板的年度市场网络中心数据
"""

from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 数据库连接
DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql://postgres:postgres@localhost:5432/qm_system')
engine = create_engine(DATABASE_URL)

# 创建表的SQL
CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS market.校区核心年度数据表 (
    id SERIAL PRIMARY KEY,
    year INTEGER NOT NULL,
    month INTEGER NOT NULL,
    campus VARCHAR(50) NOT NULL,
    
    -- 网络中心收入
    plan_income NUMERIC(12, 2),
    actual_income NUMERIC(12, 2),
    investment_ratio VARCHAR(20),
    
    -- 校区运营
    enrollment_conversion_rate VARCHAR(20),
    refund_count INTEGER DEFAULT 0,
    refund_rate VARCHAR(20),
    
    -- 网络中心计划报名
    plan_enrollment INTEGER DEFAULT 0,
    
    -- 校区报名
    gross_enrollment INTEGER DEFAULT 0,
    net_enrollment INTEGER DEFAULT 0,
    order_count INTEGER DEFAULT 0,
    enrollment_progress VARCHAR(20),
    net_cost NUMERIC(12, 2),
    
    -- 校区上门
    visit_count INTEGER DEFAULT 0,
    visit_rate VARCHAR(20),
    
    -- 网络中心计划咨询量
    plan_consult_volume INTEGER DEFAULT 0,
    
    -- 网络中心数据
    actual_consult_volume INTEGER DEFAULT 0,
    consult_completion_progress VARCHAR(20),
    consult_cost NUMERIC(12, 2),
    
    -- 网络中心计划消费
    plan_cost NUMERIC(12, 2),
    
    -- 实际消费
    actual_cost NUMERIC(12, 2),
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    CONSTRAINT unique_year_month_campus UNIQUE (year, month, campus)
);

-- 创建索引
CREATE INDEX IF NOT EXISTS idx_核心年度_年月校区 ON market.校区核心年度数据表(year, month, campus);

-- 添加注释
COMMENT ON TABLE market.校区核心年度数据表 IS '校区核心年度数据表 - 01核心数据看板';
COMMENT ON COLUMN market.校区核心年度数据表.year IS '年份';
COMMENT ON COLUMN market.校区核心年度数据表.month IS '月份(1-12)';
COMMENT ON COLUMN market.校区核心年度数据表.campus IS '校区名称';
COMMENT ON COLUMN market.校区核心年度数据表.plan_income IS '网络中心计划收入';
COMMENT ON COLUMN market.校区核心年度数据表.actual_income IS '网络中心实际收入';
COMMENT ON COLUMN market.校区核心年度数据表.investment_ratio IS '投产比';
COMMENT ON COLUMN market.校区核心年度数据表.enrollment_conversion_rate IS '报名转化率';
COMMENT ON COLUMN market.校区核心年度数据表.refund_count IS '退费数';
COMMENT ON COLUMN market.校区核心年度数据表.refund_rate IS '退费率';
COMMENT ON COLUMN market.校区核心年度数据表.plan_enrollment IS '网络中心计划报名';
COMMENT ON COLUMN market.校区核心年度数据表.gross_enrollment IS '毛报总数';
COMMENT ON COLUMN market.校区核心年度数据表.net_enrollment IS '净报名';
COMMENT ON COLUMN market.校区核心年度数据表.order_count IS '订座数';
COMMENT ON COLUMN market.校区核心年度数据表.enrollment_progress IS '报名进度';
COMMENT ON COLUMN market.校区核心年度数据表.net_cost IS '净成本';
COMMENT ON COLUMN market.校区核心年度数据表.visit_count IS '上门人数';
COMMENT ON COLUMN market.校区核心年度数据表.visit_rate IS '上门率';
COMMENT ON COLUMN market.校区核心年度数据表.plan_consult_volume IS '网络中心计划咨询量';
COMMENT ON COLUMN market.校区核心年度数据表.actual_consult_volume IS '实际总量';
COMMENT ON COLUMN market.校区核心年度数据表.consult_completion_progress IS '咨询量完成进度';
COMMENT ON COLUMN market.校区核心年度数据表.consult_cost IS '咨询量成本';
COMMENT ON COLUMN market.校区核心年度数据表.plan_cost IS '网络中心计划消费';
COMMENT ON COLUMN market.校区核心年度数据表.actual_cost IS '实际消费';
COMMENT ON COLUMN market.校区核心年度数据表.created_at IS '创建时间';
COMMENT ON COLUMN market.校区核心年度数据表.updated_at IS '更新时间';
"""

def create_table():
    """创建表"""
    try:
        with engine.connect() as conn:
            # 确保market schema存在
            conn.execute(text("CREATE SCHEMA IF NOT EXISTS market"))
            conn.commit()
            
            # 创建表
            conn.execute(text(CREATE_TABLE_SQL))
            conn.commit()
            
            print("✅ 校区核心年度数据表创建成功！")
            
            # 验证表是否创建成功
            result = conn.execute(text("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'market' 
                AND table_name = '校区核心年度数据表'
            """))
            
            if result.fetchone():
                print("✅ 表验证成功！")
            else:
                print("❌ 表验证失败！")
                
    except Exception as e:
        print(f"❌ 创建表失败: {str(e)}")
        raise

if __name__ == '__main__':
    print("开始创建校区核心年度数据表...")
    create_table()
    print("完成！")

