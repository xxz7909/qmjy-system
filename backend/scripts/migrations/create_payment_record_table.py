"""
创建缴费记录表和缴费汇总表
"""
import os
import psycopg2

def create_tables():
    """创建缴费记录表和缴费汇总表"""
    
    # 直接指定数据库连接信息
    db_host = 'localhost'
    db_port = '5432'
    db_name = 'qmjy'
    db_user = 'postgres'
    db_pass = 'root'
    
    conn = psycopg2.connect(
        host=db_host,
        port=db_port,
        database=db_name,
        user=db_user,
        password=db_pass
    )
    conn.autocommit = True
    cur = conn.cursor()
    
    try:
        # 创建缴费记录表
        cur.execute("""
            CREATE TABLE IF NOT EXISTS consult."缴费记录表" (
                "缴费ID" SERIAL PRIMARY KEY,
                "记录ID" INTEGER NOT NULL,
                "对象ID" INTEGER NOT NULL,
                "缴费类型" VARCHAR(20) NOT NULL,
                "缴费金额" NUMERIC(12, 2) NOT NULL,
                "缴费时间" TIMESTAMP NOT NULL,
                "缴费方式" VARCHAR(50),
                "收款人" VARCHAR(100),
                "备注" TEXT,
                "凭证号" VARCHAR(100),
                "创建时间" TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                "创建人" VARCHAR(100),
                "更新时间" TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                "更新人" VARCHAR(100),
                CONSTRAINT "fk_缴费记录_记录ID" FOREIGN KEY ("记录ID") 
                    REFERENCES consult."咨询量明细表"("记录ID") ON DELETE CASCADE,
                CONSTRAINT "fk_缴费记录_对象ID" FOREIGN KEY ("对象ID") 
                    REFERENCES consult."咨询对象基本信息"("对象ID") ON DELETE CASCADE
            );
        """)
        print("✓ 缴费记录表创建成功")
        
        # 创建索引
        cur.execute("""
            CREATE INDEX IF NOT EXISTS "idx_缴费记录_记录ID" ON consult."缴费记录表"("记录ID");
        """)
        cur.execute("""
            CREATE INDEX IF NOT EXISTS "idx_缴费记录_对象ID" ON consult."缴费记录表"("对象ID");
        """)
        cur.execute("""
            CREATE INDEX IF NOT EXISTS "idx_缴费记录_缴费类型" ON consult."缴费记录表"("缴费类型");
        """)
        cur.execute("""
            CREATE INDEX IF NOT EXISTS "idx_缴费记录_缴费时间" ON consult."缴费记录表"("缴费时间");
        """)
        print("✓ 缴费记录表索引创建成功")
        
        # 创建缴费汇总表
        cur.execute("""
            CREATE TABLE IF NOT EXISTS consult."缴费汇总表" (
                "汇总ID" SERIAL PRIMARY KEY,
                "记录ID" INTEGER NOT NULL UNIQUE,
                "对象ID" INTEGER NOT NULL,
                "应交金额" NUMERIC(12, 2) DEFAULT 0,
                "首款金额" NUMERIC(12, 2) DEFAULT 0,
                "已交金额" NUMERIC(12, 2) DEFAULT 0,
                "欠费金额" NUMERIC(12, 2) DEFAULT 0,
                "缴费状态" VARCHAR(20) DEFAULT '未缴费',
                "后续交费次数" INTEGER DEFAULT 0,
                "创建时间" TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                "创建人" VARCHAR(100),
                "更新时间" TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                "更新人" VARCHAR(100),
                CONSTRAINT "fk_缴费汇总_记录ID" FOREIGN KEY ("记录ID") 
                    REFERENCES consult."咨询量明细表"("记录ID") ON DELETE CASCADE,
                CONSTRAINT "fk_缴费汇总_对象ID" FOREIGN KEY ("对象ID") 
                    REFERENCES consult."咨询对象基本信息"("对象ID") ON DELETE CASCADE
            );
        """)
        print("✓ 缴费汇总表创建成功")
        
        # 创建索引
        cur.execute("""
            CREATE INDEX IF NOT EXISTS "idx_缴费汇总_对象ID" ON consult."缴费汇总表"("对象ID");
        """)
        cur.execute("""
            CREATE INDEX IF NOT EXISTS "idx_缴费汇总_缴费状态" ON consult."缴费汇总表"("缴费状态");
        """)
        print("✓ 缴费汇总表索引创建成功")
        
        print("\n✓✓✓ 所有表和索引创建成功！")
        
    except Exception as e:
        print(f"✗ 创建失败: {e}")
        raise
    finally:
        cur.close()
        conn.close()

if __name__ == "__main__":
    create_tables()
