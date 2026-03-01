"""
财务收入和退费CRUD操作
007财务收入和退费 - 管理中心核心数据
"""

from typing import List, Optional, Tuple
from decimal import Decimal
from sqlalchemy.orm import Session
from sqlalchemy import and_, desc, func as sql_func

from app.models.consult.financial_income_refund import 校区月度财务数据, 管理中心核心数据汇总
from app.schemas.consult.financial_income_refund import (
    校区月度财务数据创建,
    校区月度财务数据更新,
    管理中心核心数据汇总创建,
    管理中心核心数据汇总更新,
)


class 校区月度财务数据CRUD:
    """校区月度财务数据CRUD操作"""

    @staticmethod
    def create(db: Session, obj_in: 校区月度财务数据创建) -> 校区月度财务数据:
        """创建记录"""
        db_obj = 校区月度财务数据(
            年份=obj_in.年份,
            月份=obj_in.月份,
            校区=obj_in.校区,
            数据类型=obj_in.数据类型,
            计划收入=obj_in.计划收入 or Decimal("0"),
            实际收入=obj_in.实际收入 or Decimal("0"),
            计划招生=obj_in.计划招生 or 0,
            实际招生=obj_in.实际招生 or 0,
            退费人数=obj_in.退费人数 or 0,
            创建人ID=obj_in.创建人ID,
            创建人姓名=obj_in.创建人姓名,
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    @staticmethod
    def get_by_id(db: Session, record_id: int) -> Optional[校区月度财务数据]:
        """根据ID获取记录"""
        return db.query(校区月度财务数据).filter(
            校区月度财务数据.记录ID == record_id
        ).first()

    @staticmethod
    def get_by_key(
        db: Session,
        year: int,
        month: int,
        campus: str,
        data_type: str
    ) -> Optional[校区月度财务数据]:
        """根据年份、月份、校区、数据类型获取唯一记录"""
        return db.query(校区月度财务数据).filter(
            and_(
                校区月度财务数据.年份 == year,
                校区月度财务数据.月份 == month,
                校区月度财务数据.校区 == campus,
                校区月度财务数据.数据类型 == data_type
            )
        ).first()

    @staticmethod
    def get_campus_monthly_data(
        db: Session,
        year: int,
        campus: str,
        data_type: str
    ) -> List[校区月度财务数据]:
        """获取某校区某年某数据类型的全年（1-12月）数据
        
        支持模糊匹配：移除省份前缀后进行匹配
        例如："河北盛邦校区" 会匹配 "盛邦校区"
        """
        # 先尝试精确匹配
        exact_result = db.query(校区月度财务数据).filter(
            and_(
                校区月度财务数据.年份 == year,
                校区月度财务数据.校区 == campus,
                校区月度财务数据.数据类型 == data_type
            )
        ).order_by(校区月度财务数据.月份).all()
        
        if exact_result:
            return exact_result
        
        # 如果精确匹配失败，尝试移除省份前缀后匹配
        core_name = campus.replace("校区", "").strip()
        for prefix in ["河北", "广西", "贵州", "山西", "山东", "河南", "陕西", "甘肃", "内蒙古"]:
            if core_name.startswith(prefix):
                core_name = core_name[len(prefix):].strip()
                break
        
        # 如果移除了前缀，尝试用核心名称匹配
        if core_name != campus.replace("校区", "").strip():
            fuzzy_campus = core_name + "校区" if not core_name.endswith("校区") else core_name
            return db.query(校区月度财务数据).filter(
                and_(
                    校区月度财务数据.年份 == year,
                    校区月度财务数据.校区 == fuzzy_campus,
                    校区月度财务数据.数据类型 == data_type
                )
            ).order_by(校区月度财务数据.月份).all()
        
        return []

    @staticmethod
    def get_campus_all_types(
        db: Session,
        year: int,
        campus: str
    ) -> List[校区月度财务数据]:
        """获取某校区某年所有数据类型的全部数据
        
        支持模糊匹配：移除省份前缀后进行匹配
        """
        # 先尝试精确匹配
        exact_result = db.query(校区月度财务数据).filter(
            and_(
                校区月度财务数据.年份 == year,
                校区月度财务数据.校区 == campus
            )
        ).order_by(校区月度财务数据.数据类型, 校区月度财务数据.月份).all()
        
        if exact_result:
            return exact_result
        
        # 如果精确匹配失败，尝试移除省份前缀后匹配
        core_name = campus.replace("校区", "").strip()
        for prefix in ["河北", "广西", "贵州", "山西", "山东", "河南", "陕西", "甘肃", "内蒙古"]:
            if core_name.startswith(prefix):
                core_name = core_name[len(prefix):].strip()
                break
        
        if core_name != campus.replace("校区", "").strip():
            fuzzy_campus = core_name + "校区" if not core_name.endswith("校区") else core_name
            return db.query(校区月度财务数据).filter(
                and_(
                    校区月度财务数据.年份 == year,
                    校区月度财务数据.校区 == fuzzy_campus
                )
            ).order_by(校区月度财务数据.数据类型, 校区月度财务数据.月份).all()
        
        return []

    @staticmethod
    def get_multi(
        db: Session,
        year: Optional[int] = None,
        campus: Optional[str] = None,
        data_type: Optional[str] = None,
        skip: int = 0,
        limit: int = 1000
    ) -> Tuple[List[校区月度财务数据], int]:
        """获取记录列表（支持筛选和分页）"""
        query = db.query(校区月度财务数据)

        conditions = []
        if year:
            conditions.append(校区月度财务数据.年份 == year)
        if campus:
            conditions.append(校区月度财务数据.校区 == campus)
        if data_type:
            conditions.append(校区月度财务数据.数据类型 == data_type)

        if conditions:
            query = query.filter(and_(*conditions))

        total = query.count()
        items = query.order_by(
            desc(校区月度财务数据.年份),
            校区月度财务数据.校区,
            校区月度财务数据.数据类型,
            校区月度财务数据.月份
        ).offset(skip).limit(limit).all()

        return items, total

    @staticmethod
    def update(db: Session, obj_in: 校区月度财务数据更新) -> Optional[校区月度财务数据]:
        """更新记录"""
        db_obj = 校区月度财务数据CRUD.get_by_id(db, obj_in.记录ID)
        if not db_obj:
            return None

        update_data = obj_in.model_dump(exclude_unset=True, exclude={'记录ID'})
        for field, value in update_data.items():
            if value is not None:
                setattr(db_obj, field, value)

        db.commit()
        db.refresh(db_obj)
        return db_obj

    @staticmethod
    def upsert(db: Session, obj_in: 校区月度财务数据创建) -> 校区月度财务数据:
        """创建或更新记录（根据年份、月份、校区、数据类型）"""
        existing = 校区月度财务数据CRUD.get_by_key(
            db, obj_in.年份, obj_in.月份, obj_in.校区, obj_in.数据类型
        )

        if existing:
            # 更新现有记录
            if obj_in.计划收入 is not None:
                existing.计划收入 = obj_in.计划收入
            if obj_in.实际收入 is not None:
                existing.实际收入 = obj_in.实际收入
            if obj_in.计划招生 is not None:
                existing.计划招生 = obj_in.计划招生
            if obj_in.实际招生 is not None:
                existing.实际招生 = obj_in.实际招生
            if obj_in.退费人数 is not None:
                existing.退费人数 = obj_in.退费人数
            db.commit()
            db.refresh(existing)
            return existing
        else:
            # 创建新记录
            return 校区月度财务数据CRUD.create(db, obj_in)

    @staticmethod
    def delete(db: Session, record_id: int) -> bool:
        """删除记录"""
        db_obj = 校区月度财务数据CRUD.get_by_id(db, record_id)
        if not db_obj:
            return False
        db.delete(db_obj)
        db.commit()
        return True

    @staticmethod
    def get_yearly_summary_by_campus(
        db: Session,
        year: int,
        campus: str,
        data_type: str
    ) -> dict:
        """获取某校区某年某数据类型的年度汇总
        
        支持模糊匹配：移除省份前缀后进行匹配
        """
        # 先尝试精确匹配
        result = db.query(
            sql_func.sum(校区月度财务数据.计划收入).label('计划收入'),
            sql_func.sum(校区月度财务数据.实际收入).label('实际收入'),
            sql_func.sum(校区月度财务数据.计划招生).label('计划招生'),
            sql_func.sum(校区月度财务数据.实际招生).label('实际招生'),
            sql_func.sum(校区月度财务数据.退费人数).label('退费人数'),
        ).filter(
            and_(
                校区月度财务数据.年份 == year,
                校区月度财务数据.校区 == campus,
                校区月度财务数据.数据类型 == data_type
            )
        ).first()
        
        # 如果精确匹配有结果，直接返回
        if result and (result.计划收入 or result.实际收入 or result.计划招生 or result.实际招生 or result.退费人数):
            return {
                '计划收入': float(result.计划收入 or 0),
                '实际收入': float(result.实际收入 or 0),
                '计划招生': int(result.计划招生 or 0),
                '实际招生': int(result.实际招生 or 0),
                '退费人数': int(result.退费人数 or 0),
            }
        
        # 如果精确匹配失败，尝试移除省份前缀后匹配
        core_name = campus.replace("校区", "").strip()
        for prefix in ["河北", "广西", "贵州", "山西", "山东", "河南", "陕西", "甘肃", "内蒙古"]:
            if core_name.startswith(prefix):
                core_name = core_name[len(prefix):].strip()
                break
        
        if core_name != campus.replace("校区", "").strip():
            fuzzy_campus = core_name + "校区" if not core_name.endswith("校区") else core_name
            result = db.query(
                sql_func.sum(校区月度财务数据.计划收入).label('计划收入'),
                sql_func.sum(校区月度财务数据.实际收入).label('实际收入'),
                sql_func.sum(校区月度财务数据.计划招生).label('计划招生'),
                sql_func.sum(校区月度财务数据.实际招生).label('实际招生'),
                sql_func.sum(校区月度财务数据.退费人数).label('退费人数'),
            ).filter(
                and_(
                    校区月度财务数据.年份 == year,
                    校区月度财务数据.校区 == fuzzy_campus,
                    校区月度财务数据.数据类型 == data_type
                )
            ).first()

        return {
            '计划收入': float(result.计划收入 or 0),
            '实际收入': float(result.实际收入 or 0),
            '计划招生': int(result.计划招生 or 0),
            '实际招生': int(result.实际招生 or 0),
            '退费人数': int(result.退费人数 or 0),
        }

    @staticmethod
    def get_all_campus_yearly_plan_summary(
        db: Session,
        year: int,
        data_type: str
    ) -> list:
        """获取所有校区某年某数据类型的年度计划汇总（用于子表1校区汇总）
        
        从校区月度财务数据表按校区分组聚合，返回每个校区的年度计划收入和计划招生。
        替代原来从咨询师维度聚合的方式。
        """
        results = db.query(
            校区月度财务数据.校区,
            sql_func.sum(校区月度财务数据.计划收入).label('计划收入'),
            sql_func.sum(校区月度财务数据.计划招生).label('计划招生'),
        ).filter(
            and_(
                校区月度财务数据.年份 == year,
                校区月度财务数据.数据类型 == data_type
            )
        ).group_by(校区月度财务数据.校区).all()

        return [
            {
                '校区': r.校区,
                '计划收入': float(r.计划收入 or 0),
                '计划招生': int(r.计划招生 or 0),
            }
            for r in results
        ]


class 管理中心核心数据汇总CRUD:
    """管理中心核心数据汇总CRUD操作"""

    @staticmethod
    def create(db: Session, obj_in: 管理中心核心数据汇总创建) -> 管理中心核心数据汇总:
        """创建记录"""
        db_obj = 管理中心核心数据汇总(
            年份=obj_in.年份,
            校区=obj_in.校区,
            数据类型=obj_in.数据类型,
            计划收入=obj_in.计划收入 or Decimal("0"),
            实际收入=obj_in.实际收入 or Decimal("0"),
            计划招生=obj_in.计划招生 or 0,
            实际招生=obj_in.实际招生 or 0,
            退费人数=obj_in.退费人数 or 0,
            创建人ID=obj_in.创建人ID,
            创建人姓名=obj_in.创建人姓名,
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    @staticmethod
    def get_by_id(db: Session, record_id: int) -> Optional[管理中心核心数据汇总]:
        """根据ID获取记录"""
        return db.query(管理中心核心数据汇总).filter(
            管理中心核心数据汇总.记录ID == record_id
        ).first()

    @staticmethod
    def get_by_key(
        db: Session,
        year: int,
        campus: str,
        data_type: str
    ) -> Optional[管理中心核心数据汇总]:
        """根据年份、校区、数据类型获取唯一记录"""
        return db.query(管理中心核心数据汇总).filter(
            and_(
                管理中心核心数据汇总.年份 == year,
                管理中心核心数据汇总.校区 == campus,
                管理中心核心数据汇总.数据类型 == data_type
            )
        ).first()

    @staticmethod
    def get_by_year_and_type(
        db: Session,
        year: int,
        data_type: str
    ) -> List[管理中心核心数据汇总]:
        """获取某年某数据类型的所有校区数据（用于TAB1）"""
        return db.query(管理中心核心数据汇总).filter(
            and_(
                管理中心核心数据汇总.年份 == year,
                管理中心核心数据汇总.数据类型 == data_type
            )
        ).order_by(管理中心核心数据汇总.校区).all()

    @staticmethod
    def get_all_by_year(
        db: Session,
        year: int
    ) -> List[管理中心核心数据汇总]:
        """获取某年所有校区所有数据类型的数据"""
        return db.query(管理中心核心数据汇总).filter(
            管理中心核心数据汇总.年份 == year
        ).order_by(
            管理中心核心数据汇总.数据类型,
            管理中心核心数据汇总.校区
        ).all()

    @staticmethod
    def update(db: Session, obj_in: 管理中心核心数据汇总更新) -> Optional[管理中心核心数据汇总]:
        """更新记录"""
        db_obj = 管理中心核心数据汇总CRUD.get_by_id(db, obj_in.记录ID)
        if not db_obj:
            return None

        update_data = obj_in.model_dump(exclude_unset=True, exclude={'记录ID'})
        for field, value in update_data.items():
            if value is not None:
                setattr(db_obj, field, value)

        db.commit()
        db.refresh(db_obj)
        return db_obj

    @staticmethod
    def upsert(db: Session, obj_in: 管理中心核心数据汇总创建) -> 管理中心核心数据汇总:
        """创建或更新记录（根据年份、校区、数据类型）"""
        existing = 管理中心核心数据汇总CRUD.get_by_key(
            db, obj_in.年份, obj_in.校区, obj_in.数据类型
        )

        if existing:
            # 更新现有记录
            if obj_in.计划收入 is not None:
                existing.计划收入 = obj_in.计划收入
            if obj_in.实际收入 is not None:
                existing.实际收入 = obj_in.实际收入
            if obj_in.计划招生 is not None:
                existing.计划招生 = obj_in.计划招生
            if obj_in.实际招生 is not None:
                existing.实际招生 = obj_in.实际招生
            if obj_in.退费人数 is not None:
                existing.退费人数 = obj_in.退费人数
            db.commit()
            db.refresh(existing)
            return existing
        else:
            # 创建新记录
            return 管理中心核心数据汇总CRUD.create(db, obj_in)

    @staticmethod
    def delete(db: Session, record_id: int) -> bool:
        """删除记录"""
        db_obj = 管理中心核心数据汇总CRUD.get_by_id(db, record_id)
        if not db_obj:
            return False
        db.delete(db_obj)
        db.commit()
        return True

    @staticmethod
    def sync_from_monthly_data(
        db: Session,
        year: int,
        campus: str,
        data_type: str
    ) -> 管理中心核心数据汇总:
        """从校区月度数据同步汇总数据"""
        # 获取年度汇总
        summary = 校区月度财务数据CRUD.get_yearly_summary_by_campus(
            db, year, campus, data_type
        )

        # 创建或更新汇总记录
        obj_in = 管理中心核心数据汇总创建(
            年份=year,
            校区=campus,
            数据类型=data_type,
            计划收入=Decimal(str(summary['计划收入'])),
            实际收入=Decimal(str(summary['实际收入'])),
            计划招生=summary['计划招生'],
            实际招生=summary['实际招生'],
            退费人数=summary['退费人数'],
        )

        return 管理中心核心数据汇总CRUD.upsert(db, obj_in)

    @staticmethod
    def get_total_by_year_and_type(
        db: Session,
        year: int,
        data_type: str
    ) -> dict:
        """获取某年某数据类型的所有校区总计"""
        result = db.query(
            sql_func.sum(管理中心核心数据汇总.计划收入).label('计划收入'),
            sql_func.sum(管理中心核心数据汇总.实际收入).label('实际收入'),
            sql_func.sum(管理中心核心数据汇总.计划招生).label('计划招生'),
            sql_func.sum(管理中心核心数据汇总.实际招生).label('实际招生'),
            sql_func.sum(管理中心核心数据汇总.退费人数).label('退费人数'),
        ).filter(
            and_(
                管理中心核心数据汇总.年份 == year,
                管理中心核心数据汇总.数据类型 == data_type
            )
        ).first()

        return {
            '计划收入': float(result.计划收入 or 0),
            '实际收入': float(result.实际收入 or 0),
            '计划招生': int(result.计划招生 or 0),
            '实际招生': int(result.实际招生 or 0),
            '退费人数': int(result.退费人数 or 0),
        }
