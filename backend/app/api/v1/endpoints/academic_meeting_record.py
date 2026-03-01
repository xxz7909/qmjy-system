"""
校区学术管理数据会议记录表 API
"""

from fastapi import APIRouter, Depends, HTTPException, Path, Body
from sqlalchemy.orm import Session
from pydantic import ValidationError

from ....core.database import get_db
from ....schemas.academic_meeting_record import 会议记录创建, 会议记录更新, 会议记录列表响应, 会议记录行响应
from ....crud import academic_meeting_record as crud

router = APIRouter()


@router.get(
    "/{campus}/{year}",
    response_model=会议记录列表响应,
    summary="获取会议记录表",
)
async def get_meeting_records(
    campus: str = Path(..., description="校区名称"),
    year: int = Path(..., ge=2000, le=2100, description="年份"),
    db: Session = Depends(get_db),
):
    try:
        行列表 = crud.获取(db, campus, year)
        行数据 = [会议记录行响应.model_validate(行) for 行 in 行列表]
        创建时间 = 行列表[0].创建时间 if 行列表 else None
        更新时间 = max((行.更新时间 for 行 in 行列表), default=None) if 行列表 else None
        return 会议记录列表响应(
            校区名称=campus,
            年份=year,
            行数据=行数据,
            创建时间=创建时间,
            更新时间=更新时间,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取失败: {str(e)}")


@router.post(
    "/",
    response_model=会议记录列表响应,
    summary="创建会议记录表（全量覆盖指定年份）",
)
async def create_meeting_records(
    数据: 会议记录创建 = Body(..., description="会议记录数据"),
    db: Session = Depends(get_db),
):
    try:
        行列表 = crud.创建(db, 数据)
        行数据 = [会议记录行响应.model_validate(行) for 行 in 行列表]
        创建时间 = 行列表[0].创建时间 if 行列表 else None
        更新时间 = max((行.更新时间 for 行 in 行列表), default=None) if 行列表 else None
        return 会议记录列表响应(
            校区名称=数据.校区名称,
            年份=数据.年份,
            行数据=行数据,
            创建时间=创建时间,
            更新时间=更新时间,
        )
    except ValidationError as e:
        raise HTTPException(status_code=422, detail=e.errors())
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"创建失败: {str(e)}")


@router.put(
    "/{campus}/{year}",
    response_model=会议记录列表响应,
    summary="更新会议记录表（全量替换）",
)
async def update_meeting_records(
    campus: str = Path(..., description="校区名称"),
    year: int = Path(..., ge=2000, le=2100, description="年份"),
    数据: 会议记录更新 = Body(..., description="会议记录行数据"),
    db: Session = Depends(get_db),
):
    try:
        行列表 = crud.更新(db, campus, year, 数据)
        行数据 = [会议记录行响应.model_validate(行) for 行 in 行列表]
        创建时间 = 行列表[0].创建时间 if 行列表 else None
        更新时间 = max((行.更新时间 for 行 in 行列表), default=None) if 行列表 else None
        return 会议记录列表响应(
            校区名称=campus,
            年份=year,
            行数据=行数据,
            创建时间=创建时间,
            更新时间=更新时间,
        )
    except ValidationError as e:
        raise HTTPException(status_code=422, detail=e.errors())
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"更新失败: {str(e)}")


@router.delete(
    "/{campus}/{year}",
    summary="删除会议记录表",
)
async def delete_meeting_records(
    campus: str = Path(..., description="校区名称"),
    year: int = Path(..., ge=2000, le=2100, description="年份"),
    db: Session = Depends(get_db),
):
    try:
        deleted = crud.删除(db, campus, year)
        return {"success": True, "deleted": deleted}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"删除失败: {str(e)}")
