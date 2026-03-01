"""
学术部教员访谈记录表 API
"""

from fastapi import APIRouter, Depends, HTTPException, Path, Body
from sqlalchemy.orm import Session
from pydantic import ValidationError

from ....core.database import get_db
from ....schemas.academic_staff_interview import (
    访谈记录创建,
    访谈记录更新,
    访谈记录响应,
    访谈月份列表响应,
    访谈行,
)
from ....crud import academic_staff_interview as crud

router = APIRouter()


@router.get(
    "/{campus}/{year}/months",
    response_model=访谈月份列表响应,
    summary="获取访谈记录已有月份",
)
async def list_interview_months(
    campus: str = Path(..., description="校区名称"),
    year: int = Path(..., ge=2000, le=2100, description="年份"),
    db: Session = Depends(get_db),
):
    try:
        months = crud.获取月份列表(db, campus, year)
        return 访谈月份列表响应(校区名称=campus, 年份=year, 月份列表=months)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取月份失败: {str(e)}")


@router.get(
    "/{campus}/{year}/{month}",
    response_model=访谈记录响应,
    summary="获取访谈记录表",
)
async def get_interview_record(
    campus: str = Path(..., description="校区名称"),
    year: int = Path(..., ge=2000, le=2100),
    month: int = Path(..., ge=1, le=12),
    db: Session = Depends(get_db),
):
    record = crud.获取(db, campus, year, month)
    if not record:
        default_rows = [访谈行(序号=i + 1, 访谈对象='', 月份内容={}) for i in range(24)]
        return 访谈记录响应(校区名称=campus, 年份=year, 月份=month, 表格数据=default_rows)
    return 访谈记录响应(
        校区名称=campus,
        年份=year,
        月份=month,
        表格数据=record.表格数据,
        更新时间=record.更新时间,
    )


@router.post(
    "/",
    response_model=访谈记录响应,
    summary="创建访谈记录表",
)
async def create_interview_record(
    数据: 访谈记录创建 = Body(..., description="访谈记录数据"),
    db: Session = Depends(get_db),
):
    try:
        record = crud.创建(db, 数据)
        return 访谈记录响应(
            校区名称=record.校区名称,
            年份=record.年份,
            月份=record.月份,
            表格数据=record.表格数据,
            更新时间=record.更新时间,
        )
    except ValidationError as e:
        raise HTTPException(status_code=422, detail=e.errors())
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"创建失败: {str(e)}")


@router.put(
    "/{campus}/{year}/{month}",
    response_model=访谈记录响应,
    summary="更新访谈记录表",
)
async def update_interview_record(
    campus: str = Path(..., description="校区名称"),
    year: int = Path(..., ge=2000, le=2100),
    month: int = Path(..., ge=1, le=12),
    数据: 访谈记录更新 = Body(..., description="访谈记录表数据"),
    db: Session = Depends(get_db),
):
    try:
        record = crud.更新(db, campus, year, month, 数据)
        return 访谈记录响应(
            校区名称=record.校区名称,
            年份=record.年份,
            月份=record.月份,
            表格数据=record.表格数据,
            更新时间=record.更新时间,
        )
    except ValidationError as e:
        raise HTTPException(status_code=422, detail=e.errors())
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"更新失败: {str(e)}")


@router.delete(
    "/{campus}/{year}/{month}",
    summary="删除访谈记录表",
)
async def delete_interview_record(
    campus: str = Path(..., description="校区名称"),
    year: int = Path(..., ge=2000, le=2100),
    month: int = Path(..., ge=1, le=12),
    db: Session = Depends(get_db),
):
    try:
        deleted = crud.删除(db, campus, year, month)
        return {"success": True, "deleted": deleted}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"删除失败: {str(e)}")
