"""
校区感知的市场数据CRUD操作
根据用户选择的校区操作对应的投放明细表
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import text
from datetime import date
from decimal import Decimal
from ..core.campus_database import campus_db_manager

def 创建投放明细_校区(
    campus: str,
    日期: date,
    媒体来源: str,
    关键词: Optional[str] = None,
    展现次数: int = 0,
    点击次数: int = 0,
    消费金额: Decimal = Decimal('0.00'),
    咨询次数: int = 0,
    转化次数: int = 0,
    备注: Optional[str] = None
) -> dict:
    """
    创建投放明细记录（按校区分表）
    
    Args:
        campus: 校区名称
        日期: 投放日期
        媒体来源: 媒体来源
        关键词: 关键词
        展现次数: 展现次数
        点击次数: 点击次数
        消费金额: 消费金额
        咨询次数: 咨询次数
        转化次数: 转化次数
        备注: 备注
    
    Returns:
        创建的投放明细记录
    """
    try:
        db = campus_db_manager.get_market_session(campus)
        table_name = campus_db_manager.get_campus_table_name("投放明细表", campus)
        
        # 构建插入SQL
        insert_sql = f"""
        INSERT INTO `{table_name}` (
            日期, 校区, 媒体来源, 关键词, 展现次数, 点击次数, 消费金额,
            咨询次数, 转化次数, 备注
        ) VALUES (
            :日期, :校区, :媒体来源, :关键词, :展现次数, :点击次数, :消费金额,
            :咨询次数, :转化次数, :备注
        )
        """
        
        result = db.execute(text(insert_sql), {
            '日期': 日期,
            '校区': campus,
            '媒体来源': 媒体来源,
            '关键词': 关键词,
            '展现次数': 展现次数,
            '点击次数': 点击次数,
            '消费金额': 消费金额,
            '咨询次数': 咨询次数,
            '转化次数': 转化次数,
            '备注': 备注
        })
        
        db.commit()
        
        # 获取创建的记录
        select_sql = f"SELECT * FROM `{table_name}` WHERE 投放ID = :投放ID"
        record = db.execute(text(select_sql), {'投放ID': result.lastrowid}).fetchone()
        
        db.close()
        
        return dict(record._mapping) if record else None
        
    except Exception as e:
        if 'db' in locals():
            db.close()
        raise e

def 获取投放明细列表_校区(
    campus: str,
    跳过: int = 0,
    限制: int = 100,
    日期_开始: Optional[date] = None,
    日期_结束: Optional[date] = None,
    媒体来源: Optional[str] = None
) -> List[dict]:
    """
    获取投放明细列表（按校区分表）
    
    Args:
        campus: 校区名称
        跳过: 跳过的记录数
        限制: 限制返回的记录数
        日期_开始: 开始日期筛选
        日期_结束: 结束日期筛选
        媒体来源: 媒体来源筛选
    
    Returns:
        投放明细列表
    """
    try:
        db = campus_db_manager.get_market_session(campus)
        table_name = campus_db_manager.get_campus_table_name("投放明细表", campus)
        
        # 构建查询SQL
        where_conditions = []
        params = {}
        
        if 日期_开始:
            where_conditions.append("日期 >= :日期_开始")
            params['日期_开始'] = 日期_开始
        
        if 日期_结束:
            where_conditions.append("日期 <= :日期_结束")
            params['日期_结束'] = 日期_结束
        
        if 媒体来源:
            where_conditions.append("媒体来源 LIKE :媒体来源")
            params['媒体来源'] = f"%{媒体来源}%"
        
        where_clause = " AND ".join(where_conditions) if where_conditions else "1=1"
        
        select_sql = f"""
        SELECT * FROM `{table_name}` 
        WHERE {where_clause}
        ORDER BY 日期 DESC, 投放ID DESC
        LIMIT :限制 OFFSET :跳过
        """
        
        params.update({'限制': 限制, '跳过': 跳过})
        
        result = db.execute(text(select_sql), params)
        records = result.fetchall()
        
        db.close()
        
        return [dict(record._mapping) for record in records]
        
    except Exception as e:
        if 'db' in locals():
            db.close()
        raise e

def 获取投放明细_校区(
    campus: str,
    投放ID: int
) -> Optional[dict]:
    """
    根据ID获取投放明细（按校区分表）
    
    Args:
        campus: 校区名称
        投放ID: 投放ID
    
    Returns:
        投放明细记录
    """
    try:
        db = campus_db_manager.get_market_session(campus)
        table_name = campus_db_manager.get_campus_table_name("投放明细表", campus)
        
        select_sql = f"SELECT * FROM `{table_name}` WHERE 投放ID = :投放ID"
        result = db.execute(text(select_sql), {'投放ID': 投放ID})
        record = result.fetchone()
        
        db.close()
        
        return dict(record._mapping) if record else None
        
    except Exception as e:
        if 'db' in locals():
            db.close()
        raise e

def 更新投放明细_校区(
    campus: str,
    投放ID: int,
    **kwargs
) -> Optional[dict]:
    """
    更新投放明细记录（按校区分表）
    
    Args:
        campus: 校区名称
        投放ID: 投放ID
        **kwargs: 要更新的字段
    
    Returns:
        更新后的投放明细记录
    """
    try:
        db = campus_db_manager.get_market_session(campus)
        table_name = campus_db_manager.get_campus_table_name("投放明细表", campus)
        
        # 构建更新SQL
        set_clauses = []
        params = {'投放ID': 投放ID}
        
        for key, value in kwargs.items():
            if value is not None:
                set_clauses.append(f"{key} = :{key}")
                params[key] = value
        
        if not set_clauses:
            return None
        
        update_sql = f"""
        UPDATE `{table_name}` 
        SET {', '.join(set_clauses)}
        WHERE 投放ID = :投放ID
        """
        
        result = db.execute(text(update_sql), params)
        db.commit()
        
        if result.rowcount > 0:
            # 获取更新后的记录
            select_sql = f"SELECT * FROM `{table_name}` WHERE 投放ID = :投放ID"
            record = db.execute(text(select_sql), {'投放ID': 投放ID}).fetchone()
            db.close()
            return dict(record._mapping) if record else None
        else:
            db.close()
            return None
            
    except Exception as e:
        if 'db' in locals():
            db.close()
        raise e

def 删除投放明细_校区(
    campus: str,
    投放ID: int
) -> bool:
    """
    删除投放明细记录（按校区分表）
    
    Args:
        campus: 校区名称
        投放ID: 投放ID
    
    Returns:
        是否删除成功
    """
    try:
        db = campus_db_manager.get_market_session(campus)
        table_name = campus_db_manager.get_campus_table_name("投放明细表", campus)
        
        delete_sql = f"DELETE FROM `{table_name}` WHERE 投放ID = :投放ID"
        result = db.execute(text(delete_sql), {'投放ID': 投放ID})
        db.commit()
        
        success = result.rowcount > 0
        db.close()
        
        return success
        
    except Exception as e:
        if 'db' in locals():
            db.close()
        raise e

def 获取投放统计_校区(
    campus: str,
    日期_开始: Optional[date] = None,
    日期_结束: Optional[date] = None
) -> dict:
    """
    获取投放统计信息（按校区分表）
    
    Args:
        campus: 校区名称
        日期_开始: 开始日期
        日期_结束: 结束日期
    
    Returns:
        统计信息
    """
    try:
        db = campus_db_manager.get_market_session(campus)
        table_name = campus_db_manager.get_campus_table_name("投放明细表", campus)
        
        # 构建查询条件
        where_conditions = []
        params = {}
        
        if 日期_开始:
            where_conditions.append("日期 >= :日期_开始")
            params['日期_开始'] = 日期_开始
        
        if 日期_结束:
            where_conditions.append("日期 <= :日期_结束")
            params['日期_结束'] = 日期_结束
        
        where_clause = " AND ".join(where_conditions) if where_conditions else "1=1"
        
        stats_sql = f"""
        SELECT 
            COUNT(*) as 总记录数,
            SUM(展现次数) as 总展现次数,
            SUM(点击次数) as 总点击次数,
            SUM(消费金额) as 总消费金额,
            SUM(咨询次数) as 总咨询次数,
            SUM(转化次数) as 总转化次数,
            AVG(消费金额) as 平均消费金额,
            MAX(消费金额) as 最高消费金额,
            MIN(消费金额) as 最低消费金额
        FROM `{table_name}` 
        WHERE {where_clause}
        """
        
        result = db.execute(text(stats_sql), params)
        stats = result.fetchone()
        
        db.close()
        
        return dict(stats._mapping) if stats else {}
        
    except Exception as e:
        if 'db' in locals():
            db.close()
        raise e
