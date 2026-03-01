#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
简化版校区表初始化脚本
"""

import pymysql

def init_campus_tables():
    """初始化校区表"""
    try:
        # 连接数据库
        connection = pymysql.connect(
            host='localhost',
            port=3306,
            user='root',
            password='1234',
            charset='utf8mb4'
        )
        
        with connection.cursor() as cursor:
            print("开始初始化校区表...")
            
            # 支持的校区
            campuses = ["盛邦校区", "冀美校区", "校园校区", "晋美校区", "原美校区", "太美校区", "桂美校区"]
            campus_suffixes = ["shengbang", "jimei", "xiaoyuan", "jinmei", "yuanmei", "taimei", "guimei"]
            
            # 为就业数据库创建校区表
            print("\n创建就业模块校区表...")
            cursor.execute("CREATE DATABASE IF NOT EXISTS `就业` DEFAULT CHARACTER SET utf8mb4")
            
            for i, campus in enumerate(campuses):
                table_name = f"就业明细表_{campus_suffixes[i]}"
                create_sql = f"""
                CREATE TABLE IF NOT EXISTS `就业`.`{table_name}` (
                    明细ID INT AUTO_INCREMENT PRIMARY KEY COMMENT '明细ID',
                    序号 INT NOT NULL COMMENT '序号',
                    姓名 VARCHAR(50) NOT NULL COMMENT '姓名',
                    性别 VARCHAR(10) NOT NULL COMMENT '性别',
                    年龄 INT NOT NULL COMMENT '年龄',
                    所报专业 VARCHAR(50) NOT NULL COMMENT '所报专业',
                    学历 VARCHAR(20) NOT NULL COMMENT '学历',
                    联系电话 VARCHAR(20) NOT NULL COMMENT '联系电话',
                    入职时间 DATE NOT NULL COMMENT '入职时间',
                    校区 VARCHAR(50) NOT NULL DEFAULT '{campus}' COMMENT '所属校区',
                    就业地区 VARCHAR(50) NOT NULL COMMENT '就业地区',
                    就业单位 VARCHAR(200) NOT NULL COMMENT '就业单位',
                    就业岗位 VARCHAR(100) NOT NULL COMMENT '就业岗位',
                    转正薪资 TEXT COMMENT '转正薪资详情',
                    转正金额 DECIMAL(10,2) COMMENT '转正金额',
                    回访情况 TEXT COMMENT '回访情况',
                    回访入职公司 VARCHAR(200) COMMENT '回访入职公司',
                    回访转正金额 DECIMAL(10,2) COMMENT '回访转正金额',
                    创建时间 DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
                    更新时间 DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
                    INDEX idx_姓名 (姓名),
                    INDEX idx_入职时间 (入职时间),
                    INDEX idx_就业地区 (就业地区),
                    INDEX idx_就业单位 (就业单位),
                    INDEX idx_校区 (校区)
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='班级就业明细表 - {campus}';
                """
                cursor.execute(create_sql)
                print(f"  - 创建表: {table_name}")
            
            # 为市场数据库创建校区表
            print("\n创建市场模块校区表...")
            cursor.execute("CREATE DATABASE IF NOT EXISTS `市场` DEFAULT CHARACTER SET utf8mb4")
            
            for i, campus in enumerate(campuses):
                table_name = f"投放明细表_{campus_suffixes[i]}"
                create_sql = f"""
                CREATE TABLE IF NOT EXISTS `市场`.`{table_name}` (
                    投放ID INT AUTO_INCREMENT PRIMARY KEY COMMENT '投放ID',
                    日期 DATE NOT NULL COMMENT '投放日期',
                    校区 VARCHAR(50) NOT NULL DEFAULT '{campus}' COMMENT '所属校区',
                    媒体来源 VARCHAR(50) NOT NULL COMMENT '媒体来源',
                    关键词 VARCHAR(200) COMMENT '关键词',
                    展现次数 INT DEFAULT 0 COMMENT '展现次数',
                    点击次数 INT DEFAULT 0 COMMENT '点击次数',
                    消费金额 DECIMAL(10,2) DEFAULT 0.00 COMMENT '消费金额',
                    咨询次数 INT DEFAULT 0 COMMENT '咨询次数',
                    转化次数 INT DEFAULT 0 COMMENT '转化次数',
                    备注 TEXT COMMENT '备注',
                    创建时间 DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
                    更新时间 DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
                    INDEX idx_日期 (日期),
                    INDEX idx_校区 (校区),
                    INDEX idx_媒体来源 (媒体来源),
                    INDEX idx_日期_校区 (日期, 校区)
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='市场投放明细表 - {campus}';
                """
                cursor.execute(create_sql)
                print(f"  - 创建表: {table_name}")
            
            # 为合作方数据库创建校区表
            print("\n创建合作方模块校区表...")
            cursor.execute("CREATE DATABASE IF NOT EXISTS `合作方` DEFAULT CHARACTER SET utf8mb4")
            
            for i, campus in enumerate(campuses):
                table_name = f"合作方联系方式表_{campus_suffixes[i]}"
                create_sql = f"""
                CREATE TABLE IF NOT EXISTS `合作方`.`{table_name}` (
                    合作方ID INT AUTO_INCREMENT PRIMARY KEY COMMENT '合作方ID',
                    校区 VARCHAR(50) NOT NULL DEFAULT '{campus}' COMMENT '所属校区',
                    合作方名称 VARCHAR(100) NOT NULL COMMENT '合作方名称',
                    联系人 VARCHAR(50) COMMENT '联系人',
                    联系电话 VARCHAR(20) COMMENT '联系电话',
                    联系邮箱 VARCHAR(100) COMMENT '联系邮箱',
                    合作类型 VARCHAR(50) COMMENT '合作类型',
                    合作状态 VARCHAR(20) DEFAULT '正常' COMMENT '合作状态',
                    备注 TEXT COMMENT '备注',
                    创建时间 DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
                    更新时间 DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
                    INDEX idx_校区 (校区),
                    INDEX idx_合作方名称 (合作方名称),
                    INDEX idx_合作类型 (合作类型),
                    INDEX idx_合作状态 (合作状态)
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='合作方联系方式表 - {campus}';
                """
                cursor.execute(create_sql)
                print(f"  - 创建表: {table_name}")
            
            connection.commit()
            print("\n校区表初始化完成！")
            
            # 显示创建的表
            print("\n创建的校区表:")
            for database in ["就业", "市场", "合作方"]:
                print(f"\n{database}数据库:")
                cursor.execute(f"SHOW TABLES FROM `{database}`")
                tables = cursor.fetchall()
                for table in tables:
                    print(f"  - {table[0]}")
            
        connection.close()
        return True
        
    except Exception as e:
        print(f"初始化失败: {e}")
        return False

if __name__ == "__main__":
    init_campus_tables()
