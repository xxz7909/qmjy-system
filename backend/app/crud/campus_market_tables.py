"""
各校区投放明细表CRUD操作
根据用户选择的校区操作对应的投放明细表
"""

from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import text
from datetime import date
from decimal import Decimal
from ..core.database import get_market_db
from ..models.market import (
    盛邦投放明细表,
    冀美投放明细表,
    石美投放明细表,
    晋美投放明细表,
    原美投放明细表,
    太美投放明细表,
    桂美投放明细表,
)

# 校区到模型的映射
CAMPUS_MODEL_MAP = {
    "盛邦校区": 盛邦投放明细表,
    "冀美校区": 冀美投放明细表,
    "石美校区": 石美投放明细表,
    "晋美校区": 晋美投放明细表,
    "原美校区": 原美投放明细表,
    "太美校区": 太美投放明细表,
    "桂美校区": 桂美投放明细表,
}


def get_campus_model(campus: str):
    """获取校区对应的模型类"""
    model = CAMPUS_MODEL_MAP.get(campus)
    if not model:
        raise ValueError(f"不支持的校区: {campus}")
    return model


def 创建投放明细_校区表(
    campus: str,
    日期: date,
    媒体来源: str,
    消费金额: Decimal = Decimal("0.00"),
    展现量: int = 0,
    点击量: int = 0,
    IP: int = 0,
    PV: int = 0,
    对话量: int = 0,
    有效对话: int = 0,
    咨询量: int = 0,
) -> Dict[str, Any]:
    """
    创建投放明细记录（使用各校区专用表）

    Args:
        campus: 校区名称
        日期: 投放日期
        媒体来源: 媒体来源
        消费金额: 消费金额
        展现量: 展现量
        点击量: 点击量
        IP: IP
        PV: PV
        对话量: 对话量
        有效对话: 有效对话
        咨询量: 咨询量

    Returns:
        创建的投放明细记录
    """
    try:
        db = next(get_market_db())
        model_class = get_campus_model(campus)

        # 创建新记录
        new_record = model_class(
            日期=日期,
            媒体来源=媒体来源,
            消费金额=消费金额,
            展现量=展现量,
            点击量=点击量,
            IP=IP,
            PV=PV,
            对话量=对话量,
            有效对话=有效对话,
            咨询量=咨询量,
        )

        db.add(new_record)
        db.commit()
        db.refresh(new_record)

        result = new_record.to_dict()
        db.close()

        return result

    except Exception as e:
        if "db" in locals():
            db.close()
        raise e


def 获取投放明细列表_校区表(
    campus: str,
    跳过: int = 0,
    限制: int = 100,
    日期_开始: Optional[date] = None,
    日期_结束: Optional[date] = None,
    媒体来源: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """
    获取投放明细列表（使用各校区专用表）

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
        db = next(get_market_db())
        model_class = get_campus_model(campus)

        # 构建查询
        query = db.query(model_class)

        # 添加筛选条件
        if 日期_开始:
            query = query.filter(model_class.日期 >= 日期_开始)

        if 日期_结束:
            query = query.filter(model_class.日期 <= 日期_结束)

        if 媒体来源:
            query = query.filter(model_class.媒体来源.like(f"%{媒体来源}%"))

        # 排序和分页
        records = (
            query.order_by(model_class.日期.desc(), model_class.明细ID.desc())
            .offset(跳过)
            .limit(限制)
            .all()
        )

        result = [record.to_dict() for record in records]
        db.close()

        return result

    except Exception as e:
        if "db" in locals():
            db.close()
        raise e


def 获取投放明细_校区表(campus: str, 投放ID: int) -> Optional[Dict[str, Any]]:
    """
    根据ID获取投放明细（使用各校区专用表）

    Args:
        campus: 校区名称
        投放ID: 投放ID

    Returns:
        投放明细记录
    """
    try:
        db = next(get_market_db())
        model_class = get_campus_model(campus)

        record = db.query(model_class).filter(model_class.明细ID == 投放ID).first()

        result = record.to_dict() if record else None
        db.close()

        return result

    except Exception as e:
        if "db" in locals():
            db.close()
        raise e


def 更新投放明细_校区表(campus: str, 投放ID: int, **kwargs) -> Optional[Dict[str, Any]]:
    """
    更新投放明细记录（使用各校区专用表）

    Args:
        campus: 校区名称
        投放ID: 投放ID
        **kwargs: 要更新的字段

    Returns:
        更新后的投放明细记录
    """
    try:
        db = next(get_market_db())
        model_class = get_campus_model(campus)

        # 查找记录
        record = db.query(model_class).filter(model_class.明细ID == 投放ID).first()
        if not record:
            db.close()
            return None

        # 更新字段
        for key, value in kwargs.items():
            if hasattr(record, key) and value is not None:
                setattr(record, key, value)

        db.commit()
        db.refresh(record)

        result = record.to_dict()
        db.close()

        return result

    except Exception as e:
        if "db" in locals():
            db.close()
        raise e


def 删除投放明细_校区表(campus: str, 投放ID: int) -> bool:
    """
    删除投放明细记录（使用各校区专用表）

    Args:
        campus: 校区名称
        投放ID: 投放ID

    Returns:
        是否删除成功
    """
    try:
        db = next(get_market_db())
        model_class = get_campus_model(campus)

        record = db.query(model_class).filter(model_class.明细ID == 投放ID).first()
        if not record:
            db.close()
            return False

        db.delete(record)
        db.commit()

        success = True
        db.close()

        return success

    except Exception as e:
        if "db" in locals():
            db.close()
        raise e


def 获取投放统计_校区表(
    campus: str, 日期_开始: Optional[date] = None, 日期_结束: Optional[date] = None
) -> Dict[str, Any]:
    """
    获取投放统计信息（使用各校区专用表）

    Args:
        campus: 校区名称
        日期_开始: 开始日期
        日期_结束: 结束日期

    Returns:
        统计信息
    """
    try:
        db = next(get_market_db())
        model_class = get_campus_model(campus)

        # 构建查询
        query = db.query(model_class)

        # 添加日期筛选
        if 日期_开始:
            query = query.filter(model_class.日期 >= 日期_开始)

        if 日期_结束:
            query = query.filter(model_class.日期 <= 日期_结束)

        # 计算统计信息
        from sqlalchemy import func

        stats = query.with_entities(
            func.count(model_class.明细ID).label("总记录数"),
            func.sum(model_class.展现量).label("总展现量"),
            func.sum(model_class.点击量).label("总点击量"),
            func.sum(model_class.消费金额).label("总消费金额"),
            func.sum(model_class.咨询量).label("总咨询量"),
            func.sum(model_class.对话量).label("总对话量"),
            func.sum(model_class.有效对话).label("总有效对话"),
            func.sum(model_class.IP).label("总IP"),
            func.sum(model_class.PV).label("总PV"),
            func.avg(model_class.消费金额).label("平均消费金额"),
            func.max(model_class.消费金额).label("最高消费金额"),
            func.min(model_class.消费金额).label("最低消费金额"),
        ).first()

        result = {
            "总记录数": stats.总记录数 or 0,
            "总展现量": stats.总展现量 or 0,
            "总点击量": stats.总点击量 or 0,
            "总消费金额": float(stats.总消费金额) if stats.总消费金额 else 0.0,
            "总咨询量": stats.总咨询量 or 0,
            "总对话量": stats.总对话量 or 0,
            "总有效对话": stats.总有效对话 or 0,
            "总IP": stats.总IP or 0,
            "总PV": stats.总PV or 0,
            "平均消费金额": float(stats.平均消费金额) if stats.平均消费金额 else 0.0,
            "最高消费金额": float(stats.最高消费金额) if stats.最高消费金额 else 0.0,
            "最低消费金额": float(stats.最低消费金额) if stats.最低消费金额 else 0.0,
        }

        db.close()

        return result

    except Exception as e:
        if "db" in locals():
            db.close()
        raise e
