"""
管理中心 / 校区层级公共数据接口
提供与前端 localStorage 等价的后端 API。
"""

from typing import List, Optional

from fastapi import APIRouter, HTTPException, Query, Depends  # type: ignore
from ....core.dependencies import require_permission

from ....schemas.academic_dashboard import (
    CampusCoreSummary,
    CampusEmploymentAggregate,
    CampusEmploymentGoalsResult,
    ClassEmploymentSummaryRecord,
)
from ....services.academic_store import academic_store

router = APIRouter()


# -------------------- 核心数据 --------------------
@router.get(
    "/core-summary", 
    response_model=List[CampusCoreSummary], 
    summary="获取所有校区核心数据",
    dependencies=[Depends(require_permission("academic.core_dashboard.view"))]
)
async def get_core_summary() -> List[CampusCoreSummary]:
    return academic_store.list_core_summaries()


@router.put(
    "/core-summary", 
    response_model=List[CampusCoreSummary], 
    summary="替换全部校区核心数据",
    dependencies=[Depends(require_permission("academic.core_dashboard.edit"))]
)
async def replace_core_summary(records: List[CampusCoreSummary]) -> List[CampusCoreSummary]:
    return academic_store.replace_core_summaries(records)


@router.put(
    "/core-summary/{campus}",
    response_model=CampusCoreSummary,
    summary="更新/新增单个校区核心数据",
    dependencies=[Depends(require_permission("academic.core_dashboard.edit"))]
)
async def upsert_core_summary(campus: str, record: CampusCoreSummary) -> CampusCoreSummary:
    if campus.replace("校区", "").strip() != record.campus:
        raise HTTPException(status_code=400, detail="路径中的校区与数据不一致")
    return academic_store.upsert_core_summary(record)


# -------------------- 校区就业目标与结果 --------------------
@router.get(
    "/employment-goals",
    response_model=List[CampusEmploymentGoalsResult],
    summary="获取某校区的就业目标与结果",
)
async def list_employment_goals(
    campus: str = Query(..., description="校区名称，如“盛邦”或“盛邦校区”")
) -> List[CampusEmploymentGoalsResult]:
    records = academic_store.list_employment_goals(campus)
    if not records:
        raise HTTPException(status_code=404, detail=f"{campus} 校区暂无数据")
    return records


@router.put(
    "/employment-goals/{campus}",
    response_model=List[CampusEmploymentGoalsResult],
    summary="替换指定校区的就业目标与结果",
)
async def replace_employment_goals(
    campus: str,
    records: List[CampusEmploymentGoalsResult],
) -> List[CampusEmploymentGoalsResult]:
    normalized = campus.replace("校区", "").strip()
    normalized_records = [record.copy(update={"campus": normalized}) for record in records]
    return academic_store.replace_employment_goals(normalized, normalized_records)


@router.delete(
    "/employment-goals/{campus}",
    summary="清空指定校区的就业目标与结果",
)
async def clear_employment_goals(campus: str) -> dict:
    academic_store.clear_employment_goals(campus)
    return {"success": True}


@router.get(
    "/employment-goals/aggregate",
    response_model=List[CampusEmploymentAggregate],
    summary="按校区聚合就业目标与结果",
)
async def aggregate_employment_goals() -> List[CampusEmploymentAggregate]:
    return academic_store.aggregate_employment_goals()


# -------------------- 班级就业总结 --------------------
@router.get(
    "/class-employment-summary",
    response_model=List[ClassEmploymentSummaryRecord],
    summary="获取班级就业总结",
)
async def list_class_employment_summary(
    campus: Optional[str] = Query(None, description="校区名称，可选"),
    campus_cn: Optional[str] = Query(None, alias="校区"),
    class_code: Optional[str] = Query(None, description="班级名称，可选"),
    class_name_cn: Optional[str] = Query(None, alias="班级名称"),
    year: Optional[int] = Query(None, description="年份，可选"),
    year_cn: Optional[int] = Query(None, alias="年份"),
) -> List[ClassEmploymentSummaryRecord]:
    resolved_campus = campus_cn or campus
    resolved_class_code = class_name_cn or class_code
    resolved_year = year_cn if year_cn is not None else year
    records = academic_store.list_class_employment_summary(
        campus=resolved_campus,
        class_code=resolved_class_code,
    )
    if resolved_year is not None:
        records = [item for item in records if item.year == resolved_year]
    if not records:
        raise HTTPException(status_code=404, detail="暂无匹配数据")
    return records


@router.put(
    "/class-employment-summary",
    response_model=ClassEmploymentSummaryRecord,
    summary="新增/更新班级就业总结",
)
async def upsert_class_employment_summary(
    record: ClassEmploymentSummaryRecord,
) -> ClassEmploymentSummaryRecord:
    return academic_store.upsert_class_employment_summary(record)


@router.delete(
    "/class-employment-summary",
    summary="删除班级就业总结",
)
async def delete_class_employment_summary(
    campus: Optional[str] = Query(None, description="校区名称，可选"),
    campus_cn: Optional[str] = Query(None, alias="校区"),
    class_code: Optional[str] = Query(None, description="班级名称，可选"),
    class_name_cn: Optional[str] = Query(None, alias="班级名称"),
) -> dict:
    resolved_campus = campus_cn or campus
    resolved_class_code = class_name_cn or class_code
    removed = academic_store.delete_class_employment_summary(
        campus=resolved_campus, class_code=resolved_class_code
    )
    if removed == 0:
        raise HTTPException(status_code=404, detail="没有匹配的记录")
    return {"success": True, "removed": removed}
