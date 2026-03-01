"""
创建电话标准化检查表的数据库表
"""
from app.core.database import engine
from sqlalchemy import text

def create_tables():
    with engine.connect() as conn:
        # 检查表是否存在
        result = conn.execute(text("""
            SELECT table_name FROM information_schema.tables 
            WHERE table_schema = 'consult' AND table_name IN ('电话标准化检查表', '电话标准化模板配置')
        """))
        existing = [row[0] for row in result]
        print('已存在的表:', existing)
        
        # 如果表不存在，创建它们
        if '电话标准化检查表' not in existing:
            conn.execute(text("""
                CREATE TABLE consult."电话标准化检查表" (
                    "记录ID" SERIAL PRIMARY KEY,
                    "校区" VARCHAR(50),
                    "咨询师" VARCHAR(50) NOT NULL,
                    "审核人" VARCHAR(50),
                    "日期" TIMESTAMP NOT NULL,
                    "学员姓名" VARCHAR(50),
                    "联系方式" VARCHAR(50),
                    "检查内容" JSONB,
                    "总结" TEXT,
                    "备注" TEXT,
                    "总分" INTEGER,
                    "得分" INTEGER,
                    "创建人ID" INTEGER,
                    "创建人姓名" VARCHAR(50),
                    "创建时间" TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    "更新时间" TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """))
            conn.execute(text('CREATE INDEX idx_phone_check_日期 ON consult."电话标准化检查表" ("日期")'))
            conn.execute(text('CREATE INDEX idx_phone_check_咨询师 ON consult."电话标准化检查表" ("咨询师")'))
            conn.execute(text('CREATE INDEX idx_phone_check_校区 ON consult."电话标准化检查表" ("校区")'))
            print('创建电话标准化检查表成功')
        else:
            print('电话标准化检查表已存在')
        
        if '电话标准化模板配置' not in existing:
            conn.execute(text("""
                CREATE TABLE consult."电话标准化模板配置" (
                    "模板ID" SERIAL PRIMARY KEY,
                    "模板名称" VARCHAR(100) NOT NULL,
                    "模板内容" JSONB,
                    "是否启用" INTEGER DEFAULT 1,
                    "是否默认" INTEGER DEFAULT 0,
                    "排序序号" INTEGER DEFAULT 0,
                    "备注" TEXT,
                    "创建人ID" INTEGER,
                    "创建人姓名" VARCHAR(50),
                    "校区" VARCHAR(50),
                    "创建时间" TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    "更新时间" TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """))
            conn.execute(text('CREATE INDEX idx_phone_template_是否启用 ON consult."电话标准化模板配置" ("是否启用")'))
            conn.execute(text('CREATE INDEX idx_phone_template_是否默认 ON consult."电话标准化模板配置" ("是否默认")'))
            print('创建电话标准化模板配置成功')
        else:
            print('电话标准化模板配置已存在')
        
        conn.commit()
        print('完成')

if __name__ == "__main__":
    create_tables()
