"""
创建咨询缴费记录表
与咨询量深度绑定，为教质班主任提供细节信息
"""
import os
import psycopg

def create_tables():
    conn = psycopg.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        port=int(os.getenv('DB_PORT', '5432')),
        dbname=os.getenv('DB_NAME', 'qmjy'),
        user=os.getenv('DB_USER', 'postgres'),
        password=os.getenv('DB_PASSWORD', '')
    )
    cur = conn.cursor()

    # 删除旧表（如果存在）
    cur.execute('DROP TABLE IF EXISTS consult."咨询缴费明细表" CASCADE')
    cur.execute('DROP TABLE IF EXISTS consult."咨询缴费记录表" CASCADE')
    print("旧表已删除")

    # 创建缴费记录表（与咨询量一对一绑定）
    cur.execute('''
        CREATE TABLE IF NOT EXISTS consult."咨询缴费记录表" (
            "缴费ID" SERIAL PRIMARY KEY,
            "记录ID" INTEGER NOT NULL UNIQUE,
            "对象ID" INTEGER NOT NULL,
            "应交金额" INTEGER DEFAULT 0,
            "首款金额" INTEGER DEFAULT 0,
            "首款时间" TIMESTAMP,
            "首款方式" VARCHAR(50),
            "首款收款人" VARCHAR(50),
            "首款备注" VARCHAR(500),
            "已交总额" INTEGER DEFAULT 0,
            "欠费金额" INTEGER DEFAULT 0,
            "缴费状态" VARCHAR(20) DEFAULT '未缴费',
            "后续缴费次数" INTEGER DEFAULT 0,
            "班主任" VARCHAR(50),
            "班级" VARCHAR(100),
            "催缴状态" VARCHAR(50),
            "催缴备注" TEXT,
            "最后催缴时间" TIMESTAMP,
            "创建人" VARCHAR(50),
            "创建时间" TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            "更新时间" TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    print("咨询缴费记录表创建成功")

    # 创建后续缴费明细表
    cur.execute('''
        CREATE TABLE IF NOT EXISTS consult."咨询缴费明细表" (
            "明细ID" SERIAL PRIMARY KEY,
            "缴费ID" INTEGER NOT NULL REFERENCES consult."咨询缴费记录表"("缴费ID") ON DELETE CASCADE,
            "缴费金额" INTEGER NOT NULL,
            "缴费时间" TIMESTAMP NOT NULL,
            "缴费方式" VARCHAR(50),
            "收款人" VARCHAR(50),
            "凭证号" VARCHAR(100),
            "备注" VARCHAR(500),
            "创建人" VARCHAR(50),
            "创建时间" TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    print("咨询缴费明细表创建成功")

    # 创建索引
    cur.execute('CREATE INDEX IF NOT EXISTS idx_payment_record_id ON consult."咨询缴费记录表"("记录ID")')
    cur.execute('CREATE INDEX IF NOT EXISTS idx_payment_object_id ON consult."咨询缴费记录表"("对象ID")')
    cur.execute('CREATE INDEX IF NOT EXISTS idx_payment_status ON consult."咨询缴费记录表"("缴费状态")')
    cur.execute('CREATE INDEX IF NOT EXISTS idx_payment_teacher ON consult."咨询缴费记录表"("班主任")')
    cur.execute('CREATE INDEX IF NOT EXISTS idx_detail_payment_id ON consult."咨询缴费明细表"("缴费ID")')
    cur.execute('CREATE INDEX IF NOT EXISTS idx_detail_time ON consult."咨询缴费明细表"("缴费时间")')
    print("索引创建成功")

    # 添加注释
    cur.execute('''COMMENT ON TABLE consult."咨询缴费记录表" IS '咨询缴费记录表 - 与咨询量一对一绑定，记录缴费汇总信息' ''')
    cur.execute('''COMMENT ON TABLE consult."咨询缴费明细表" IS '咨询缴费明细表 - 记录后续每次缴费的详细信息' ''')
    cur.execute('''COMMENT ON COLUMN consult."咨询缴费记录表"."记录ID" IS '关联咨询量明细表的记录ID（唯一）' ''')
    cur.execute('''COMMENT ON COLUMN consult."咨询缴费记录表"."班主任" IS '分配的教质班主任' ''')
    cur.execute('''COMMENT ON COLUMN consult."咨询缴费记录表"."催缴状态" IS '催缴状态：无需催缴、待催缴、催缴中、已催缴' ''')
    print("注释添加成功")

    conn.commit()
    cur.close()
    conn.close()
    print("所有表创建完成!")

if __name__ == "__main__":
    create_tables()
