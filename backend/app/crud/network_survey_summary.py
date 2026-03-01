"""
网络调查汇总表 CRUD
"""

from sqlalchemy.orm import Session
from typing import Optional, List
from app.models.network_survey_summary import 网络调查汇总表
from app.schemas.network_survey_summary import NetworkSurveySummaryCreate, NetworkSurveySummaryUpdate


# 默认平台配置
DEFAULT_PLATFORMS = [
    {"key": "boss", "label": "Boss直聘"},
    {"key": "zhilian", "label": "智联招聘"},
]

# 默认城市配置
DEFAULT_CITIES = [
    {"key": "beijing", "label": "北京"},
    {"key": "shanghai", "label": "上海"},
    {"key": "guangzhou", "label": "广州"},
    {"key": "shijiazhuang", "label": "石家庄"},
    {"key": "taiyuan", "label": "太原"},
    {"key": "nanning", "label": "南宁"},
]

# 默认校区列表
DEFAULT_CAMPUSES = ['盛邦', '冀美', '石美', '晋美', '原美', '太美', '桂美']


def get_by_year(db: Session, year: int) -> Optional[网络调查汇总表]:
    """根据年份获取记录"""
    return db.query(网络调查汇总表).filter(网络调查汇总表.年份 == year).first()


def get_by_id(db: Session, record_id: int) -> Optional[网络调查汇总表]:
    """根据ID获取记录"""
    return db.query(网络调查汇总表).filter(网络调查汇总表.id == record_id).first()


def get_all(db: Session, skip: int = 0, limit: int = 100) -> List[网络调查汇总表]:
    """获取所有记录"""
    return db.query(网络调查汇总表).offset(skip).limit(limit).all()


def create(db: Session, data: NetworkSurveySummaryCreate) -> 网络调查汇总表:
    """创建记录"""
    db_obj = 网络调查汇总表(
        年份=data.年份,
        platforms=[p.dict() for p in data.platforms] if data.platforms else DEFAULT_PLATFORMS,
        cities=[c.dict() for c in data.cities] if data.cities else DEFAULT_CITIES,
        rows=[r.dict() for r in data.rows] if data.rows else [],
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj


def update(db: Session, db_obj: 网络调查汇总表, data: NetworkSurveySummaryUpdate) -> 网络调查汇总表:
    """更新记录"""
    update_data = data.dict(exclude_unset=True)
    
    # 处理嵌套对象
    if 'platforms' in update_data and update_data['platforms'] is not None:
        update_data['platforms'] = [p if isinstance(p, dict) else p.dict() for p in update_data['platforms']]
    if 'cities' in update_data and update_data['cities'] is not None:
        update_data['cities'] = [c if isinstance(c, dict) else c.dict() for c in update_data['cities']]
    if 'rows' in update_data and update_data['rows'] is not None:
        update_data['rows'] = [r if isinstance(r, dict) else r.dict() for r in update_data['rows']]
    
    for field, value in update_data.items():
        setattr(db_obj, field, value)
    
    db.commit()
    db.refresh(db_obj)
    return db_obj


def delete(db: Session, record_id: int) -> bool:
    """删除记录"""
    db_obj = get_by_id(db, record_id)
    if db_obj:
        db.delete(db_obj)
        db.commit()
        return True
    return False


def upsert_by_year(db: Session, data: NetworkSurveySummaryCreate) -> 网络调查汇总表:
    """根据年份插入或更新记录"""
    existing = get_by_year(db, data.年份)
    if existing:
        update_data = NetworkSurveySummaryUpdate(
            platforms=data.platforms,
            cities=data.cities,
            rows=data.rows,
        )
        return update(db, existing, update_data)
    else:
        return create(db, data)


def create_default_for_year(db: Session, year: int) -> 网络调查汇总表:
    """为指定年份创建默认数据"""
    # 生成默认行数据
    default_rows = []
    for campus in DEFAULT_CAMPUSES:
        row_data = {"campus": campus, "major": "", "data": {}}
        for platform in DEFAULT_PLATFORMS:
            for city in DEFAULT_CITIES:
                key = f"{platform['key']}_{city['key']}"
                row_data["data"][key] = 0
        default_rows.append(row_data)
    
    db_obj = 网络调查汇总表(
        年份=year,
        platforms=DEFAULT_PLATFORMS,
        cities=DEFAULT_CITIES,
        rows=default_rows,
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj


def add_platform(db: Session, record_id: int, platform_key: str, platform_label: str) -> Optional[网络调查汇总表]:
    """添加平台"""
    db_obj = get_by_id(db, record_id)
    if not db_obj:
        return None
    
    # 检查是否已存在
    platforms = db_obj.platforms or []
    if any(p['key'] == platform_key for p in platforms):
        return db_obj
    
    # 添加新平台
    platforms.append({"key": platform_key, "label": platform_label})
    db_obj.platforms = platforms
    
    # 更新所有行数据，添加新平台的城市数据
    cities = db_obj.cities or []
    rows = db_obj.rows or []
    for row in rows:
        for city in cities:
            key = f"{platform_key}_{city['key']}"
            if key not in row.get('data', {}):
                row['data'][key] = 0
    db_obj.rows = rows
    
    db.commit()
    db.refresh(db_obj)
    return db_obj


def remove_platform(db: Session, record_id: int, platform_key: str) -> Optional[网络调查汇总表]:
    """删除平台"""
    db_obj = get_by_id(db, record_id)
    if not db_obj:
        return None
    
    # 删除平台
    platforms = [p for p in (db_obj.platforms or []) if p['key'] != platform_key]
    db_obj.platforms = platforms
    
    # 删除行数据中该平台的数据
    cities = db_obj.cities or []
    rows = db_obj.rows or []
    for row in rows:
        data = row.get('data', {})
        for city in cities:
            key = f"{platform_key}_{city['key']}"
            data.pop(key, None)
        row['data'] = data
    db_obj.rows = rows
    
    db.commit()
    db.refresh(db_obj)
    return db_obj


def add_city(db: Session, record_id: int, city_key: str, city_label: str) -> Optional[网络调查汇总表]:
    """添加城市"""
    db_obj = get_by_id(db, record_id)
    if not db_obj:
        return None
    
    # 检查是否已存在
    cities = db_obj.cities or []
    if any(c['key'] == city_key for c in cities):
        return db_obj
    
    # 添加新城市
    cities.append({"key": city_key, "label": city_label})
    db_obj.cities = cities
    
    # 更新所有行数据，添加新城市的平台数据
    platforms = db_obj.platforms or []
    rows = db_obj.rows or []
    for row in rows:
        for platform in platforms:
            key = f"{platform['key']}_{city_key}"
            if key not in row.get('data', {}):
                row['data'][key] = 0
    db_obj.rows = rows
    
    db.commit()
    db.refresh(db_obj)
    return db_obj


def remove_city(db: Session, record_id: int, city_key: str) -> Optional[网络调查汇总表]:
    """删除城市"""
    db_obj = get_by_id(db, record_id)
    if not db_obj:
        return None
    
    # 删除城市
    cities = [c for c in (db_obj.cities or []) if c['key'] != city_key]
    db_obj.cities = cities
    
    # 删除行数据中该城市的数据
    platforms = db_obj.platforms or []
    rows = db_obj.rows or []
    for row in rows:
        data = row.get('data', {})
        for platform in platforms:
            key = f"{platform['key']}_{city_key}"
            data.pop(key, None)
        row['data'] = data
    db_obj.rows = rows
    
    db.commit()
    db.refresh(db_obj)
    return db_obj
