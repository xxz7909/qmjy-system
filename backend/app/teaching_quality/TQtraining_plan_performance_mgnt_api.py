"""
教学质量模块 - 教质部培训计划与成绩汇总表（管理端-月度明细）API
前缀：/api/v1/teaching-quality
POST /training-plan-performance-mgnt  保存/更新单条月度明细
"""
from fastapi import APIRouter, Depends, Query, Path as FPath, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.core.database import get_teaching_quality_db as get_db

from app.teaching_quality.TQcampus_training_plan_performance_mgnt_db import (
    init_training_plan_performance_mgnt_tables as init_tables,
    update_or_create_row,
    fetch_rows,
)
from app.teaching_quality.TQcampus_manager_analysis_db import (
    init_campus_manager_analysis_tables as init_ma_tables,
    fetch_rows as ma_fetch_rows,
    upsert_row as ma_upsert_row,
    replace_rows as ma_replace_rows,
)

router = APIRouter()


class MgntRow(BaseModel):
    """管理端培训计划月度明细行"""
    month: int
    trainingObjective: str = ""
    mainContent: str = ""
    trainingMethod: str = ""
    personInCharge: str = ""
    numberOfTrainees: int = 0
    numberOfQualified: int = 0
    examPassRate: float = 0
    averageScore: float = 0


class MgntListOutput(BaseModel):
    校区名称: str
    年份: int
    行列表: list[MgntRow] = Field(default_factory=list)


class SaveRequest(BaseModel):
    campus: str
    year: int
    month: int
    data: dict


@router.on_event("startup")
def _startup_init():
    try:
        init_tables()
    except Exception as e:
        print(f"[teaching-quality] 初始化教质部培训计划与成绩月度表失败: {e}")


def _norm_campus_name(c: str) -> str:
    return (c or "").replace("校区", "").strip()


@router.get("/training-plan-performance-mgnt", response_model=MgntListOutput)
def get_training_plan_performance_mgnt(
    campus: str = Query(..., description="校区名称"),
    year: int = Query(None, description="年份，默认当前年"),
    db: Session = Depends(get_db),
):
    """获取管理端培训计划与成绩月度明细"""
    if not campus:
        return MgntListOutput(校区名称=campus, 年份=year or 0, 行列表=[])

    if not year:
        from datetime import datetime
        year = datetime.now().year

    try:
        campus_norm = _norm_campus_name(campus)
        rows = fetch_rows(db, 校区名称=campus_norm, 年份=year)
        if not rows:
            rows = fetch_rows(db, 校区名称=campus, 年份=year)

        row_map = {r.月份: r for r in rows or []}

        out_rows = []
        for m in range(1, 13):
            r = row_map.get(m)
            out_rows.append(
                MgntRow(
                    month=m,
                    trainingObjective=getattr(r, "培训目标", "") or "" if r else "",
                    mainContent=getattr(r, "主要内容", "") or "" if r else "",
                    trainingMethod=getattr(r, "培训方式", "") or "" if r else "",
                    personInCharge=getattr(r, "负责人", "") or "" if r else "",
                    numberOfTrainees=int(getattr(r, "培训人数", 0) or 0) if r else 0,
                    numberOfQualified=int(getattr(r, "合格人数", 0) or 0) if r else 0,
                    examPassRate=float(getattr(r, "考试合格率", 0) or 0) if r else 0,
                    averageScore=float(getattr(r, "平均成绩", 0) or 0) if r else 0,
                )
            )

        return MgntListOutput(校区名称=campus, 年份=year, 行列表=out_rows)
    except Exception as e:
        print(f"[teaching-quality] 获取培训计划与成绩月度明细失败: {e}")
        return MgntListOutput(校区名称=campus, 年份=year, 行列表=[])


@router.post("/training-plan-performance-mgnt")
def save_training_plan_performance_item(
    request: SaveRequest,
    db: Session = Depends(get_db),
):
    """保存/更新教质部培训计划与成绩月度明细一条记录"""
    try:
        update_or_create_row(
            db,
            校区名称=request.campus,
            年份=request.year,
            月份=request.month,
            data=request.data,
        )
        db.commit()
        return {"success": True, "message": "保存成功"}
    except Exception as e:
        db.rollback()
        print(f"[teaching-quality] 保存教质部培训计划与成绩月度明细失败: {e}")
        return {"success": False, "message": f"保存失败: {str(e)}"}


# ====== 兼容挂载：在同一 router 下追加“校区经理功能分析”接口，避免改 main.py ======
# 已在文件头部静态导入 TQcampus_manager_analysis_db

from typing import List, Optional, Dict, Any


class MA_Row(BaseModel):
    month: int
    campus: Optional[str] = None
    name: Optional[str] = None
    values: int = 0
    responsibility: int = 0
    execution: int = 0
    planning: int = 0
    organization: int = 0
    leadership: int = 0
    control: int = 0
    studentEmployment: int = 0
    reputationEnrollment: int = 0
    studentAttrition: int = 0
    furtherEducation: int = 0
    academicManagement: int = 0
    dormitoryManagement: int = 0
    remark: Optional[str] = None


class MA_ListOutput(BaseModel):
    campus: str
    year: int
    rows: List[MA_Row] = Field(default_factory=list)


class MA_SavePayload(BaseModel):
    校区名称: str
    年份: int
    行列表: List[MA_Row] = Field(default_factory=list)


def _norm_campus(c: str) -> str:
    return (c or "").replace("校区", "").strip()


def _to_ma_row(campus: str, r) -> MA_Row:
    if not r:
        return MA_Row(month=0, campus=campus)
    return MA_Row(
        month=int(getattr(r, "月份") or 0),
        campus=campus,
        name=getattr(r, "姓名", None),
        values=int(getattr(r, "价值观", 0) or 0),
        responsibility=int(getattr(r, "责任感", 0) or 0),
        execution=int(getattr(r, "执行力", 0) or 0),
        planning=int(getattr(r, "计划", 0) or 0),
        organization=int(getattr(r, "组织", 0) or 0),
        leadership=int(getattr(r, "领导", 0) or 0),
        control=int(getattr(r, "控制", 0) or 0),
        studentEmployment=int(getattr(r, "学员就业", 0) or 0),
        reputationEnrollment=int(getattr(r, "口碑招生", 0) or 0),
        studentAttrition=int(getattr(r, "学员流失", 0) or 0),
        furtherEducation=int(getattr(r, "升学", 0) or 0),
        academicManagement=int(getattr(r, "教务管理能力", 0) or 0),
        dormitoryManagement=int(getattr(r, "宿舍管理能力", 0) or 0),
        remark=getattr(r, "备注", None),
    )


@router.get("/training-plan-campus-manager-analysis", response_model=MA_ListOutput, summary="[培训计划模块]获取校区经理功能分析（按年）")
def get_manager_analysis(
    campus: str = Query(..., alias="campus"),
    year: int = Query(..., alias="year"),
    db: Session = Depends(get_db),
):
    init_ma_tables()
    campus_norm = _norm_campus(campus)

    rows = ma_fetch_rows(db, 校区名称=campus, 年份=year)
    if not rows:
        rows = ma_fetch_rows(db, 校区名称=campus_norm, 年份=year)
    if not rows and not campus_norm.endswith("校区"):
        rows = ma_fetch_rows(db, 校区名称=f"{campus_norm}校区", 年份=year)

    row_map = {int(getattr(r, "月份") or 0): r for r in rows or []}
    out_rows = [_to_ma_row(campus, row_map.get(m)) for m in range(1, 13)]
    return MA_ListOutput(campus=campus, year=year, rows=out_rows)


@router.put("/training-plan-campus-manager-analysis/{year}/{month}", response_model=MA_Row, summary="[培训计划模块]更新或新增指定月份记录")
def update_manager_analysis(
    year: int = FPath(...),
    month: int = FPath(...),
    payload: MA_Row = None,  # type: ignore[assignment]
    db: Session = Depends(get_db),
):
    init_ma_tables()
    if not payload or not payload.campus:
        raise HTTPException(status_code=400, detail="缺少校区")

    row = ma_upsert_row(
        db,
        校区名称=payload.campus,
        年份=year,
        月份=month,
        姓名=payload.name,
        价值观=payload.values,
        责任感=payload.responsibility,
        执行力=payload.execution,
        计划=payload.planning,
        组织=payload.organization,
        领导=payload.leadership,
        控制=payload.control,
        学员就业=payload.studentEmployment,
        口碑招生=payload.reputationEnrollment,
        学员流失=payload.studentAttrition,
        升学=payload.furtherEducation,
        教务管理能力=payload.academicManagement,
        宿舍管理能力=payload.dormitoryManagement,
        备注=payload.remark,
    )
    db.commit()

    return _to_ma_row(payload.campus, row)


@router.post("/training-plan-campus-manager-analysis", response_model=MA_ListOutput, summary="[培训计划模块]批量替换当年所有月份记录")
def replace_manager_analysis(payload: MA_SavePayload, db: Session = Depends(get_db)):
    init_ma_tables()
    rows_to_save: List[Dict[str, Any]] = []
    for r in payload.行列表:
        d = r.model_dump() if hasattr(r, "model_dump") else dict(r)
        rows_to_save.append(d)

    ma_replace_rows(db, 校区名称=payload.校区名称, 年份=payload.年份, 行列表=rows_to_save)
    db.commit()

    return get_manager_analysis(campus=payload.校区名称, year=payload.年份, db=db)
