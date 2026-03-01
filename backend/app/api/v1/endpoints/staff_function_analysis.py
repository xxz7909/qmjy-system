"""
Campus staff function analysis APIs
"""

from fastapi import APIRouter, Depends, HTTPException, Query, Path
from sqlalchemy.orm import Session

from ....core.database import get_db
from ....schemas.staff_function_analysis import (
    StaffFunctionAnalysisCreate,
    StaffFunctionAnalysisUpdate,
    StaffFunctionAnalysisOut,
)
from ....crud import staff_function_analysis as crud

router = APIRouter()


@router.get("/", response_model=list[StaffFunctionAnalysisOut], summary="列表-校区学术部员工功能分析表")
def list_items(
    campus: str = Query(..., description="校区名称"),
    year: int | None = Query(None, description="年份，可选"),
    db: Session = Depends(get_db),
):
    return crud.list_records(db, 校区=campus, 年份=year)


@router.post("/", response_model=StaffFunctionAnalysisOut, summary="创建/覆盖（同校区+年份唯一）")
def create_or_replace(
    payload: StaffFunctionAnalysisCreate,
    db: Session = Depends(get_db),
):
    return crud.upsert(db, payload)


@router.put("/{record_id}", response_model=StaffFunctionAnalysisOut, summary="更新记录")
def update_item(
    record_id: int = Path(..., description="记录ID"),
    payload: StaffFunctionAnalysisUpdate = ...,
    db: Session = Depends(get_db),
):
    obj = crud.update(db, record_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="记录不存在")
    return obj


@router.delete("/{record_id}", summary="删除记录")
def delete_item(record_id: int, db: Session = Depends(get_db)):
    ok = crud.delete(db, record_id)
    if not ok:
        raise HTTPException(status_code=404, detail="记录不存在")
    return {"success": True}
