"""
教学质量模块 - 男宿住宿明细表（年维度，手填）
Schema: teaching_quality

维度：校区名称 + 年份 + 序号（唯一）
"""
from typing import List, Dict, Any, Optional
from sqlalchemy import Column, Integer, String, Text, DateTime, UniqueConstraint, Index, text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import Session
import json

from app.core.database import TQBase as AccountBase
from app.core.database import engine, ensure_teaching_quality_schema

class 男宿住宿明细表(AccountBase):
    __tablename__ = "男宿住宿明细表"

    记录ID = Column(Integer, primary_key=True, autoincrement=True)

    校区名称 = Column(String(50), nullable=False)
    年份 = Column(Integer, nullable=False, default=0)
    序号 = Column(Integer, nullable=False, default=0)

    宿舍名称 = Column(String(200), nullable=True)
    管理老师 = Column(String(100), nullable=True)
    往任管理老师列表 = Column(JSONB, nullable=True)  # JSONB格式存储往任管理老师列表
    月份缴费数据 = Column(JSONB, nullable=True)  # JSONB格式存储月份缴费数据，格式：{"2025-12": {"amount": 300, "period": "...", "heating": 30, "nextAmount": 300, "nextTime": "..."}, ...}
    姓名 = Column(String(100), nullable=True)
    学生电话 = Column(String(50), nullable=True)
    家长电话 = Column(String(50), nullable=True)
    性别 = Column(String(10), nullable=True)
    对应班主任 = Column(String(100), nullable=True)
    入住日期 = Column(String(50), nullable=True)
    搬出时间 = Column(String(50), nullable=True)
    房间床位数 = Column(Integer, nullable=True)
    已住宿人数 = Column(Integer, nullable=True)
    剩余床位数 = Column(Integer, nullable=True)
    适合新生床位数 = Column(Integer, nullable=True)
    入住房型 = Column(String(200), nullable=True)  # 入住房型（X人间/上铺/下铺）
    是否住宿 = Column(String(10), nullable=True)
    缴费单价 = Column(Integer, nullable=True)
    实际缴纳押金 = Column(Integer, nullable=True)

    # 22年12月
    y22DecAmount = Column(Integer, nullable=True)
    y22DecPeriod = Column(String(200), nullable=True)
    y22DecHeating = Column(Integer, nullable=True)
    y22DecNextAmount = Column(Integer, nullable=True)
    y22DecNextTime = Column(String(100), nullable=True)

    # 23年 1-12 月
    y23JanAmount = Column(Integer, nullable=True); y23JanPeriod = Column(String(200), nullable=True); y23JanHeating = Column(Integer, nullable=True); y23JanNextAmount = Column(Integer, nullable=True); y23JanNextTime = Column(String(100), nullable=True)
    y23FebAmount = Column(Integer, nullable=True); y23FebPeriod = Column(String(200), nullable=True); y23FebHeating = Column(Integer, nullable=True); y23FebNextAmount = Column(Integer, nullable=True); y23FebNextTime = Column(String(100), nullable=True)
    y23MarAmount = Column(Integer, nullable=True); y23MarPeriod = Column(String(200), nullable=True); y23MarHeating = Column(Integer, nullable=True); y23MarNextAmount = Column(Integer, nullable=True); y23MarNextTime = Column(String(100), nullable=True)
    y23AprAmount = Column(Integer, nullable=True); y23AprPeriod = Column(String(200), nullable=True); y23AprHeating = Column(Integer, nullable=True); y23AprNextAmount = Column(Integer, nullable=True); y23AprNextTime = Column(String(100), nullable=True)
    y23MayAmount = Column(Integer, nullable=True); y23MayPeriod = Column(String(200), nullable=True); y23MayHeating = Column(Integer, nullable=True); y23MayNextAmount = Column(Integer, nullable=True); y23MayNextTime = Column(String(100), nullable=True)
    y23JunAmount = Column(Integer, nullable=True); y23JunPeriod = Column(String(200), nullable=True); y23JunHeating = Column(Integer, nullable=True); y23JunNextAmount = Column(Integer, nullable=True); y23JunNextTime = Column(String(100), nullable=True)
    y23JulAmount = Column(Integer, nullable=True); y23JulPeriod = Column(String(200), nullable=True); y23JulHeating = Column(Integer, nullable=True); y23JulNextAmount = Column(Integer, nullable=True); y23JulNextTime = Column(String(100), nullable=True)
    y23AugAmount = Column(Integer, nullable=True); y23AugPeriod = Column(String(200), nullable=True); y23AugHeating = Column(Integer, nullable=True); y23AugNextAmount = Column(Integer, nullable=True); y23AugNextTime = Column(String(100), nullable=True)
    y23SepAmount = Column(Integer, nullable=True); y23SepPeriod = Column(String(200), nullable=True); y23SepHeating = Column(Integer, nullable=True); y23SepNextAmount = Column(Integer, nullable=True); y23SepNextTime = Column(String(100), nullable=True)
    y23OctAmount = Column(Integer, nullable=True); y23OctPeriod = Column(String(200), nullable=True); y23OctHeating = Column(Integer, nullable=True); y23OctNextAmount = Column(Integer, nullable=True); y23OctNextTime = Column(String(100), nullable=True)
    y23NovAmount = Column(Integer, nullable=True); y23NovPeriod = Column(String(200), nullable=True); y23NovHeating = Column(Integer, nullable=True); y23NovNextAmount = Column(Integer, nullable=True); y23NovNextTime = Column(String(100), nullable=True)
    y23DecAmount = Column(Integer, nullable=True); y23DecPeriod = Column(String(200), nullable=True); y23DecHeating = Column(Integer, nullable=True); y23DecNextAmount = Column(Integer, nullable=True); y23DecNextTime = Column(String(100), nullable=True)

    住宿费小计 = Column(Integer, nullable=True)
    备注 = Column(Text, nullable=True)

    创建时间 = Column(DateTime, default=func.current_timestamp())
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())

    __table_args__ = (
        UniqueConstraint("校区名称", "年份", "序号"),
        Index(None, "校区名称", "年份"),
        {"schema": "teaching_quality", "extend_existing": True},
    )

_MIGRATED = False

def _migrate():
    global _MIGRATED
    if _MIGRATED:
        return
    ensure_teaching_quality_schema()
    AccountBase.metadata.create_all(bind=engine, tables=[男宿住宿明细表.__table__], checkfirst=True)
    _MIGRATED = True

def init_male_dormitory_detail_tables():
    _migrate()

def fetch_rows(db: Session, *, 校区名称: str, 年份: int) -> List[男宿住宿明细表]:
    _migrate()
    return (
        db.query(男宿住宿明细表)
        .filter(男宿住宿明细表.校区名称 == 校区名称, 男宿住宿明细表.年份 == 年份)
        .order_by(男宿住宿明细表.序号)
        .all()
    )

def replace_rows(db: Session, *, 校区名称: str, 年份: int, 行列表: List[Dict[str, Any]]):
    _migrate()
    db.query(男宿住宿明细表).filter(男宿住宿明细表.校区名称 == 校区名称, 男宿住宿明细表.年份 == 年份).delete()

    def _to_int(val) -> Optional[int]:
        try:
            if val in (None, ""):
                return None
            return int(str(val))
        except Exception:
            try:
                return int(float(val))
            except Exception:
                return None

    def _get(d: Dict[str, Any], *keys: str, text_only: bool = False):
        for k in keys:
            if k in d and d[k] not in (None, ""):
                return str(d[k]) if text_only else d[k]
        return None

    def _convert_monthly_payments_to_jsonb(r: Dict[str, Any], year: int) -> Optional[Dict[str, Any]]:
        """将月份缴费数据转换为JSONB格式
        格式: {"2025-12": {"amount": 300, "period": "...", "heating": 30, "nextAmount": 300, "nextTime": "..."}, ...}
        """
        monthly_data = {}
        
        # 月份映射：y22Dec -> 2024-12, y23Jan -> 2025-01, ...
        month_mapping = [
            ("y22Dec", year - 1, 12),
            ("y23Jan", year, 1), ("y23Feb", year, 2), ("y23Mar", year, 3), ("y23Apr", year, 4),
            ("y23May", year, 5), ("y23Jun", year, 6), ("y23Jul", year, 7), ("y23Aug", year, 8),
            ("y23Sep", year, 9), ("y23Oct", year, 10), ("y23Nov", year, 11), ("y23Dec", year, 12),
        ]
        
        for prefix, y, m in month_mapping:
            amount = _to_int(_get(r, f"{prefix}Amount"))
            period = _get(r, f"{prefix}Period", text_only=True)
            heating = _to_int(_get(r, f"{prefix}Heating"))
            next_amount = _to_int(_get(r, f"{prefix}NextAmount"))
            next_time = _get(r, f"{prefix}NextTime", text_only=True)
            
            # 只有当至少有一个字段有值时才添加
            if amount is not None or period or heating is not None or next_amount is not None or next_time:
                month_key = f"{y}-{m:02d}"
                monthly_data[month_key] = {
                    "amount": amount,
                    "period": period,
                    "heating": heating,
                    "nextAmount": next_amount,
                    "nextTime": next_time,
                }
        
        return monthly_data if monthly_data else None

    def _convert_past_managers_to_jsonb(r: Dict[str, Any]) -> Optional[List[Dict[str, Any]]]:
        """将往任管理老师列表转换为JSONB格式"""
        past_managers = _get(r, "往任管理老师列表", "pastManagers")
        if not past_managers:
            return None
        
        # 如果已经是列表或字典，直接返回
        if isinstance(past_managers, (list, dict)):
            if isinstance(past_managers, list):
                return past_managers
            return [past_managers]
        
        # 如果是字符串，尝试解析JSON
        if isinstance(past_managers, str):
            try:
                parsed = json.loads(past_managers)
                if isinstance(parsed, list):
                    return parsed
                elif isinstance(parsed, dict):
                    return [parsed]
            except (json.JSONDecodeError, TypeError):
                pass
        
        return None

    # 映射函数：前端英文字段 -> 表列
    for r in sorted(行列表, key=lambda x: _to_int(_get(x, "序号", "serialNumber")) or 0):
        row = 男宿住宿明细表(
            校区名称=校区名称,
            年份=int(年份 or 0),
            序号=_to_int(_get(r, "序号", "serialNumber")) or 0,
            宿舍名称=_get(r, "宿舍名称", "dormName", text_only=True),
            管理老师=_get(r, "管理老师", "manager", text_only=True),
            往任管理老师列表=_convert_past_managers_to_jsonb(r),
            月份缴费数据=_convert_monthly_payments_to_jsonb(r, 年份),
            姓名=_get(r, "姓名", "studentName", text_only=True),
            学生电话=_get(r, "学生电话", "studentPhone", text_only=True),
            家长电话=_get(r, "家长电话", "parentPhone", text_only=True),
            性别=_get(r, "性别", "gender", text_only=True),
            对应班主任=_get(r, "对应班主任", "headTeacher", text_only=True),
            入住日期=_get(r, "入住日期", "checkInDate", text_only=True),
            搬出时间=_get(r, "搬出时间", "checkOutDate", text_only=True),
            房间床位数=_to_int(_get(r, "房间床位数", "roomBedCount")),
            已住宿人数=_to_int(_get(r, "已住宿人数", "occupiedCount")),
            剩余床位数=_to_int(_get(r, "剩余床位数", "remainingBeds")),
            适合新生床位数=_to_int(_get(r, "适合新生床位数", "suitableNewBeds")),
            入住房型=_get(r, "入住房型", "roomType", text_only=True),
            是否住宿=_get(r, "是否住宿", "isLiving", text_only=True),
            缴费单价=_to_int(_get(r, "缴费单价", "unitPrice")),
            实际缴纳押金=_to_int(_get(r, "实际缴纳押金", "deposit")),
            y22DecAmount=_to_int(_get(r, "y22DecAmount", "y22DecAmount")),
            y22DecPeriod=_get(r, "y22DecPeriod", "y22DecPeriod", text_only=True),
            y22DecHeating=_to_int(_get(r, "y22DecHeating", "y22DecHeating")),
            y22DecNextAmount=_to_int(_get(r, "y22DecNextAmount", "y22DecNextAmount")),
            y22DecNextTime=_get(r, "y22DecNextTime", "y22DecNextTime", text_only=True),
            y23JanAmount=_to_int(_get(r, "y23JanAmount", "y23JanAmount")), y23JanPeriod=_get(r, "y23JanPeriod", "y23JanPeriod", text_only=True), y23JanHeating=_to_int(_get(r, "y23JanHeating", "y23JanHeating")), y23JanNextAmount=_to_int(_get(r, "y23JanNextAmount", "y23JanNextAmount")), y23JanNextTime=_get(r, "y23JanNextTime", "y23JanNextTime", text_only=True),
            y23FebAmount=_to_int(_get(r, "y23FebAmount", "y23FebAmount")), y23FebPeriod=_get(r, "y23FebPeriod", "y23FebPeriod", text_only=True), y23FebHeating=_to_int(_get(r, "y23FebHeating", "y23FebHeating")), y23FebNextAmount=_to_int(_get(r, "y23FebNextAmount", "y23FebNextAmount")), y23FebNextTime=_get(r, "y23FebNextTime", "y23FebNextTime", text_only=True),
            y23MarAmount=_to_int(_get(r, "y23MarAmount", "y23MarAmount")), y23MarPeriod=_get(r, "y23MarPeriod", "y23MarPeriod", text_only=True), y23MarHeating=_to_int(_get(r, "y23MarHeating", "y23MarHeating")), y23MarNextAmount=_to_int(_get(r, "y23MarNextAmount", "y23MarNextAmount")), y23MarNextTime=_get(r, "y23MarNextTime", "y23MarNextTime", text_only=True),
            y23AprAmount=_to_int(_get(r, "y23AprAmount", "y23AprAmount")), y23AprPeriod=_get(r, "y23AprPeriod", "y23AprPeriod", text_only=True), y23AprHeating=_to_int(_get(r, "y23AprHeating", "y23AprHeating")), y23AprNextAmount=_to_int(_get(r, "y23AprNextAmount", "y23AprNextAmount")), y23AprNextTime=_get(r, "y23AprNextTime", "y23AprNextTime", text_only=True),
            y23MayAmount=_to_int(_get(r, "y23MayAmount", "y23MayAmount")), y23MayPeriod=_get(r, "y23MayPeriod", "y23MayPeriod", text_only=True), y23MayHeating=_to_int(_get(r, "y23MayHeating", "y23MayHeating")), y23MayNextAmount=_to_int(_get(r, "y23MayNextAmount", "y23MayNextAmount")), y23MayNextTime=_get(r, "y23MayNextTime", "y23MayNextTime", text_only=True),
            y23JunAmount=_to_int(_get(r, "y23JunAmount", "y23JunAmount")), y23JunPeriod=_get(r, "y23JunPeriod", "y23JunPeriod", text_only=True), y23JunHeating=_to_int(_get(r, "y23JunHeating", "y23JunHeating")), y23JunNextAmount=_to_int(_get(r, "y23JunNextAmount", "y23JunNextAmount")), y23JunNextTime=_get(r, "y23JunNextTime", "y23JunNextTime", text_only=True),
            y23JulAmount=_to_int(_get(r, "y23JulAmount", "y23JulAmount")), y23JulPeriod=_get(r, "y23JulPeriod", "y23JulPeriod", text_only=True), y23JulHeating=_to_int(_get(r, "y23JulHeating", "y23JulHeating")), y23JulNextAmount=_to_int(_get(r, "y23JulNextAmount", "y23JulNextAmount")), y23JulNextTime=_get(r, "y23JulNextTime", "y23JulNextTime", text_only=True),
            y23AugAmount=_to_int(_get(r, "y23AugAmount", "y23AugAmount")), y23AugPeriod=_get(r, "y23AugPeriod", "y23AugPeriod", text_only=True), y23AugHeating=_to_int(_get(r, "y23AugHeating", "y23AugHeating")), y23AugNextAmount=_to_int(_get(r, "y23AugNextAmount", "y23AugNextAmount")), y23AugNextTime=_get(r, "y23AugNextTime", "y23AugNextTime", text_only=True),
            y23SepAmount=_to_int(_get(r, "y23SepAmount", "y23SepAmount")), y23SepPeriod=_get(r, "y23SepPeriod", "y23SepPeriod", text_only=True), y23SepHeating=_to_int(_get(r, "y23SepHeating", "y23SepHeating")), y23SepNextAmount=_to_int(_get(r, "y23SepNextAmount", "y23SepNextAmount")), y23SepNextTime=_get(r, "y23SepNextTime", "y23SepNextTime", text_only=True),
            y23OctAmount=_to_int(_get(r, "y23OctAmount", "y23OctAmount")), y23OctPeriod=_get(r, "y23OctPeriod", "y23OctPeriod", text_only=True), y23OctHeating=_to_int(_get(r, "y23OctHeating", "y23OctHeating")), y23OctNextAmount=_to_int(_get(r, "y23OctNextAmount", "y23OctNextAmount")), y23OctNextTime=_get(r, "y23OctNextTime", "y23OctNextTime", text_only=True),
            y23NovAmount=_to_int(_get(r, "y23NovAmount", "y23NovAmount")), y23NovPeriod=_get(r, "y23NovPeriod", "y23NovPeriod", text_only=True), y23NovHeating=_to_int(_get(r, "y23NovHeating", "y23NovHeating")), y23NovNextAmount=_to_int(_get(r, "y23NovNextAmount", "y23NovNextAmount")), y23NovNextTime=_get(r, "y23NovNextTime", "y23NovNextTime", text_only=True),
            y23DecAmount=_to_int(_get(r, "y23DecAmount", "y23DecAmount")), y23DecPeriod=_get(r, "y23DecPeriod", "y23DecPeriod", text_only=True), y23DecHeating=_to_int(_get(r, "y23DecHeating", "y23DecHeating")), y23DecNextAmount=_to_int(_get(r, "y23DecNextAmount", "y23DecNextAmount")), y23DecNextTime=_get(r, "y23DecNextTime", "y23DecNextTime", text_only=True),
            住宿费小计=_to_int(_get(r, "住宿费小计", "subtotal")),
            备注=_get(r, "备注", "remarks", text_only=True),
        )
        db.add(row)

    db.flush()

