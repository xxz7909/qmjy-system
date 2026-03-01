"""
学术部日工作总结表 API
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Path, Body, Query
from sqlalchemy.orm import Session
from sqlalchemy import text
from pydantic import ValidationError
from datetime import date

from ....core.database import get_db, engine
from ....schemas.academic_daily_work_summary import (
    日总结创建,
    日总结更新,
    日总结列表响应,
    日总结全部响应,
    日总结行响应,
)
from ....crud import academic_daily_work_summary as crud

router = APIRouter()

def _ensure_daily_summary_schema() -> None:
    try:
        with engine.begin() as conn:
            conn.execute(text('ALTER TABLE academic."学术部日工作总结表" ADD COLUMN IF NOT EXISTS "班级" VARCHAR(50)'))
            conn.execute(text('UPDATE academic."学术部日工作总结表" SET "班级" = COALESCE("班级", \'\')'))
            conn.execute(text('UPDATE academic."学术部日工作总结表" SET "执行人" = COALESCE("执行人", \'\')'))
            conn.execute(text('DROP INDEX IF EXISTS academic."idx_日工作总结_校区日期序号"'))
            conn.execute(text(
                'CREATE UNIQUE INDEX IF NOT EXISTS "idx_日工作总结_校区日期执行人班级序号" '
                'ON academic."学术部日工作总结表" ("校区名称", "日期", "执行人", "班级", "序号")'
            ))
            conn.execute(text(
                'CREATE INDEX IF NOT EXISTS "idx_日工作总结_校区日期执行人班级" '
                'ON academic."学术部日工作总结表" ("校区名称", "日期", "执行人", "班级")'
            ))
    except Exception as e:
        print(f"[警告] 学术部日工作总结表迁移失败: {e}")

_ensure_daily_summary_schema()


@router.post(
    "/",
    response_model=日总结列表响应,
    summary="创建学术部日工作总结（按执行人/班级覆盖）",
)
async def create_daily_summary(
    数据: 日总结创建 = Body(..., description="日工作总结数据"),
    db: Session = Depends(get_db),
):
    try:
        if not 数据.执行人:
            raise HTTPException(status_code=400, detail="执行人不能为空")
        数据.班级 = 数据.班级 or ""
        行列表 = crud.创建(db, 数据)
        行数据 = [日总结行响应.model_validate(行) for 行 in 行列表]
        创建时间 = 行列表[0].创建时间 if 行列表 else None
        更新时间 = max((行.更新时间 for 行 in 行列表), default=None) if 行列表 else None
        return 日总结列表响应(
            校区名称=数据.校区名称,
            日期=数据.日期,
            星期=数据.星期,
            执行人=数据.执行人,
            班级=数据.班级,
            备注=数据.备注,
            行数据=行数据,
            创建时间=创建时间,
            更新时间=更新时间,
        )
    except ValidationError as e:
        raise HTTPException(status_code=422, detail=e.errors())
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"创建失败: {str(e)}")


# 重要：将更具体的路由放在通用路由之前，避免路由冲突
# /range 必须在 /{campus}/{day} 之前，否则 "range" 会被解析为日期参数
@router.get(
    "/{campus}/range",
    response_model=List[日总结列表响应],
    summary="获取学术部日工作总结（日期范围，按执行人分组）",
)
async def get_daily_summary_range(
    campus: str = Path(..., description="校区名称"),
    start_date: str = Query(..., description="开始日期，格式YYYY-MM-DD"),
    end_date: str = Query(..., description="结束日期，格式YYYY-MM-DD"),
    db: Session = Depends(get_db),
):
    """
    获取指定日期范围内的学术部日工作总结
    严格按照 academic.学术部日工作总结表.日期 字段进行筛选
    返回所有符合条件的数据（日期 >= start_date AND 日期 <= end_date）
    """
    try:
        from datetime import datetime, date
        # 解析日期字符串为 date 对象
        start_date_obj = datetime.strptime(start_date, '%Y-%m-%d').date()
        end_date_obj = datetime.strptime(end_date, '%Y-%m-%d').date()
        
        # 验证日期范围
        if start_date_obj > end_date_obj:
            raise HTTPException(status_code=400, detail="开始日期不能大于结束日期")
        
        # 调用 CRUD 函数，严格按照日期字段筛选
        行列表 = crud.获取范围(db, campus, start_date_obj, end_date_obj)
        
        # 记录查询结果数量，用于调试
        print(f"[日工作总结查询] 校区={campus}, 日期范围={start_date} 至 {end_date}, 查询到 {len(行列表)} 条记录")
        groups: dict[tuple[str, str, date], list] = {}
        for 行 in 行列表:
            key = (行.执行人 or "", 行.班级 or "", 行.日期)
            groups.setdefault(key, []).append(行)
        results: list[日总结列表响应] = []
        # 修复：groups.items() 返回 (key, value) 元组，其中 key 是 (执行人, 班级, 日期)
        # 所以排序 key 应该是 x[0][2]（日期）、x[0][0]（执行人）、x[0][1]（班级）
        for (执行人, 班级, 日期), rows in sorted(groups.items(), key=lambda x: (x[0][2], x[0][0], x[0][1])):
            行数据 = [日总结行响应.model_validate(row) for row in rows]
            星期 = rows[0].星期 if rows else None
            备注 = rows[0].备注 if rows else None
            创建时间 = rows[0].创建时间 if rows else None
            更新时间 = max((row.更新时间 for row in rows), default=None) if rows else None
            results.append(
                日总结列表响应(
                    校区名称=campus,
                    日期=日期,
                    星期=星期,
                    执行人=执行人,
                    班级=班级,
                    备注=备注,
                    行数据=行数据,
                    创建时间=创建时间,
                    更新时间=更新时间,
                )
            )
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取失败: {str(e)}")


@router.get(
    "/{campus}",
    response_model=日总结全部响应,
    summary="获取学术部日工作总结（全部日期或日期范围）",
)
async def get_daily_summary_all(
    campus: str = Path(..., description="校区名称"),
    start_date: Optional[date] = Query(None, description="开始日期，格式YYYY-MM-DD"),
    end_date: Optional[date] = Query(None, description="结束日期，格式YYYY-MM-DD"),
    db: Session = Depends(get_db),
):
    try:
        if start_date and end_date:
            行列表 = crud.获取范围(db, campus, start_date, end_date)
        else:
            行列表 = crud.获取全部(db, campus)
        行数据 = [日总结行响应.model_validate(行) for 行 in 行列表]
        return 日总结全部响应(校区名称=campus, 行数据=行数据)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取失败: {str(e)}")


@router.get(
    "/{campus}/{day}/groups",
    response_model=List[日总结列表响应],
    summary="获取学术部日工作总结（按执行人分组）",
)
async def get_daily_summary_groups(
    campus: str = Path(..., description="校区名称"),
    day: date = Path(..., description="日期，格式YYYY-MM-DD"),
    db: Session = Depends(get_db),
):
    try:
        行列表 = crud.获取(db, campus, day)
        groups: dict[tuple[str, str], list] = {}
        for 行 in 行列表:
            key = (行.执行人 or "", 行.班级 or "")
            groups.setdefault(key, []).append(行)
        results: list[日总结列表响应] = []
        for (执行人, 班级), rows in sorted(groups.items(), key=lambda x: (x[0][0], x[0][1])):
            行数据 = [日总结行响应.model_validate(row) for row in rows]
            星期 = rows[0].星期 if rows else None
            备注 = rows[0].备注 if rows else None
            创建时间 = rows[0].创建时间 if rows else None
            更新时间 = max((row.更新时间 for row in rows), default=None) if rows else None
            results.append(
                日总结列表响应(
                    校区名称=campus,
                    日期=day,
                    星期=星期,
                    执行人=执行人,
                    班级=班级,
                    备注=备注,
                    行数据=行数据,
                    创建时间=创建时间,
                    更新时间=更新时间,
                )
            )
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取失败: {str(e)}")


@router.get(
    "/{campus}/{day}",
    response_model=日总结列表响应,
    summary="获取学术部日工作总结",
)
async def get_daily_summary(
    campus: str = Path(..., description="校区名称"),
    day: date = Path(..., description="日期，格式YYYY-MM-DD"),
    executor: Optional[str] = Query(None, description="执行人"),
    class_name: Optional[str] = Query(None, description="班级"),
    db: Session = Depends(get_db),
):
    try:
        行列表 = crud.获取(db, campus, day, executor, class_name)
        if executor is None and class_name is None and 行列表:
            first_executor = 行列表[0].执行人 or ""
            first_class = 行列表[0].班级 or ""
            行列表 = crud.获取(db, campus, day, first_executor, first_class)
        行数据 = [日总结行响应.model_validate(行) for 行 in 行列表]
        星期 = 行列表[0].星期 if 行列表 else None
        执行人 = 行列表[0].执行人 if 行列表 else None
        班级 = 行列表[0].班级 if 行列表 else None
        备注 = 行列表[0].备注 if 行列表 else None
        创建时间 = 行列表[0].创建时间 if 行列表 else None
        更新时间 = max((行.更新时间 for 行 in 行列表), default=None) if 行列表 else None
        return 日总结列表响应(
            校区名称=campus,
            日期=day,
            星期=星期,
            执行人=执行人,
            班级=班级,
            备注=备注,
            行数据=行数据,
            创建时间=创建时间,
            更新时间=更新时间,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取失败: {str(e)}")


@router.put(
    "/{campus}/{day}",
    response_model=日总结列表响应,
    summary="更新学术部日工作总结（按执行人/班级替换）",
)
async def update_daily_summary(
    campus: str = Path(..., description="校区名称"),
    day: date = Path(..., description="日期，格式YYYY-MM-DD"),
    数据: 日总结更新 = Body(..., description="日工作总结数据"),
    db: Session = Depends(get_db),
):
    try:
        if not 数据.执行人:
            raise HTTPException(status_code=400, detail="执行人不能为空")
        数据.班级 = 数据.班级 or ""
        行列表 = crud.更新(db, campus, day, 数据)
        行数据 = [日总结行响应.model_validate(行) for 行 in 行列表]
        创建时间 = 行列表[0].创建时间 if 行列表 else None
        更新时间 = max((行.更新时间 for 行 in 行列表), default=None) if 行列表 else None
        return 日总结列表响应(
            校区名称=campus,
            日期=day,
            星期=数据.星期,
            执行人=数据.执行人,
            班级=数据.班级,
            备注=数据.备注,
            行数据=行数据,
            创建时间=创建时间,
            更新时间=更新时间,
        )
    except ValidationError as e:
        raise HTTPException(status_code=422, detail=e.errors())
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"更新失败: {str(e)}")


@router.delete(
    "/{campus}/{day}",
    summary="删除学术部日工作总结（支持按执行人/班级）",
)
async def delete_daily_summary(
    campus: str = Path(..., description="校区名称"),
    day: date = Path(..., description="日期"),
    executor: Optional[str] = Query(None, description="执行人"),
    class_name: Optional[str] = Query(None, description="班级"),
    db: Session = Depends(get_db),
):
    try:
        deleted = crud.删除(db, campus, day, executor, class_name)
        return {"success": True, "deleted": deleted}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"删除失败: {str(e)}")
