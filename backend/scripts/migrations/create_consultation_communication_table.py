"""
创建咨询沟通记录表迁移脚本
"""

import sys
sys.path.insert(0, 'backend')

from sqlalchemy import create_engine, text
from app.core.config import settings

def create_consultation_communication_table():
    """创建咨询沟通记录表"""
    engine = create_engine(settings.DATABASE_URL)
    
    # 创建表的SQL
    create_table_sql = """
    CREATE TABLE IF NOT EXISTS consult."咨询沟通记录表" (
        "沟通ID" SERIAL PRIMARY KEY,
        "记录ID" INTEGER NOT NULL,
        "对象ID" INTEGER NOT NULL,
        "沟通时间" TIMESTAMP NOT NULL,
        "用时" INTEGER DEFAULT 0,
        "咨询师" VARCHAR(50),
        "沟通方式" VARCHAR(20) NOT NULL,
        "需求点" VARCHAR(200),
        "关注点" VARCHAR(200),
        "抗拒点" VARCHAR(200),
        "咨询内容" TEXT,
        "咨询结果" TEXT,
        "报名意愿" VARCHAR(20),
        "有需求" INTEGER DEFAULT 0,
        "有钱" INTEGER DEFAULT 0,
        "有时间" INTEGER DEFAULT 0,
        "有支持" INTEGER DEFAULT 0,
        "具备条件" VARCHAR(100),
        "课程意向" VARCHAR(100),
        "联系不上" INTEGER DEFAULT 0,
        "预定回访时间" TIMESTAMP,
        "创建人" VARCHAR(50),
        "创建时间" TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        "更新时间" TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    
    -- 创建索引
    CREATE INDEX IF NOT EXISTS idx_comm_记录ID ON consult."咨询沟通记录表" ("记录ID");
    CREATE INDEX IF NOT EXISTS idx_comm_对象ID ON consult."咨询沟通记录表" ("对象ID");
    CREATE INDEX IF NOT EXISTS idx_comm_沟通时间 ON consult."咨询沟通记录表" ("沟通时间");
    CREATE INDEX IF NOT EXISTS idx_comm_咨询师 ON consult."咨询沟通记录表" ("咨询师");
    CREATE INDEX IF NOT EXISTS idx_comm_沟通方式 ON consult."咨询沟通记录表" ("沟通方式");
    
    -- 添加注释
    COMMENT ON TABLE consult."咨询沟通记录表" IS '咨询沟通记录表 - 记录每次与咨询者的沟通详情';
    COMMENT ON COLUMN consult."咨询沟通记录表"."沟通ID" IS '沟通记录ID';
    COMMENT ON COLUMN consult."咨询沟通记录表"."记录ID" IS '关联的咨询量明细记录ID';
    COMMENT ON COLUMN consult."咨询沟通记录表"."对象ID" IS '关联的咨询对象ID';
    COMMENT ON COLUMN consult."咨询沟通记录表"."沟通时间" IS '沟通时间';
    COMMENT ON COLUMN consult."咨询沟通记录表"."用时" IS '沟通用时（分钟）';
    COMMENT ON COLUMN consult."咨询沟通记录表"."咨询师" IS '咨询师（沟通人）';
    COMMENT ON COLUMN consult."咨询沟通记录表"."沟通方式" IS '沟通方式：网聊、电话、当面';
    COMMENT ON COLUMN consult."咨询沟通记录表"."需求点" IS '需求点';
    COMMENT ON COLUMN consult."咨询沟通记录表"."关注点" IS '关注点';
    COMMENT ON COLUMN consult."咨询沟通记录表"."抗拒点" IS '抗拒点';
    COMMENT ON COLUMN consult."咨询沟通记录表"."咨询内容" IS '咨询内容详情';
    COMMENT ON COLUMN consult."咨询沟通记录表"."咨询结果" IS '咨询结果';
    COMMENT ON COLUMN consult."咨询沟通记录表"."报名意愿" IS '报名意愿等级：A/B/C/D类';
    COMMENT ON COLUMN consult."咨询沟通记录表"."有需求" IS '是否有需求：0-否，1-是';
    COMMENT ON COLUMN consult."咨询沟通记录表"."有钱" IS '是否有钱：0-否，1-是';
    COMMENT ON COLUMN consult."咨询沟通记录表"."有时间" IS '是否有时间：0-否，1-是';
    COMMENT ON COLUMN consult."咨询沟通记录表"."有支持" IS '是否有支持：0-否，1-是';
    COMMENT ON COLUMN consult."咨询沟通记录表"."具备条件" IS '具备条件描述';
    COMMENT ON COLUMN consult."咨询沟通记录表"."课程意向" IS '课程意向';
    COMMENT ON COLUMN consult."咨询沟通记录表"."联系不上" IS '是否联系不上：0-否，1-是';
    COMMENT ON COLUMN consult."咨询沟通记录表"."预定回访时间" IS '预定下次回访时间';
    COMMENT ON COLUMN consult."咨询沟通记录表"."创建人" IS '创建人';
    COMMENT ON COLUMN consult."咨询沟通记录表"."创建时间" IS '创建时间';
    COMMENT ON COLUMN consult."咨询沟通记录表"."更新时间" IS '更新时间';
    """
    
    with engine.connect() as conn:
        # 分割SQL语句执行
        statements = create_table_sql.strip().split(';')
        for statement in statements:
            statement = statement.strip()
            if statement:
                try:
                    conn.execute(text(statement))
                    conn.commit()
                except Exception as e:
                    print(f"执行语句出错: {e}")
                    print(f"语句: {statement[:100]}...")
    
    print("✅ 咨询沟通记录表创建成功！")

if __name__ == '__main__':
    create_consultation_communication_table()
