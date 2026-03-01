"""
教学质量模块 - QT班就业信息表 API
前缀：/api/v1/teaching-quality
GET  /qt-class-employment-info?campus=..&year=YYYY&clazz=班级名
POST /qt-class-employment-info { 校区名称, 年份, 班级名称, 行列表 }
POST /qt-class-employment-info/upload 上传Excel文件并自动解析
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, UploadFile, File, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
import re
from openpyxl import load_workbook
from datetime import datetime

from app.core.database import get_teaching_quality_db as get_db
from app.teaching_quality.TQ_class_employment_info_db import (
    init_qt_class_employment_tables as init_tables,
    fetch_rows,
    replace_rows,
    _normalize_campus_name,
)
from app.teaching_quality.TQclass_file_record_db import (
    fetch_class_file_rows,
    init_class_file_tables,
)

router = APIRouter()


class Row(BaseModel):
    serialNumber: Optional[int] = None
    name: Optional[str] = None
    gender: Optional[str] = None
    age: Optional[int] = None
    idCard: Optional[str] = None
    reportedMajor: Optional[str] = None
    education: Optional[str] = None
    major: Optional[str] = None
    graduateSchool: Optional[str] = None
    highestDegreeCert: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    graduationDate: Optional[str] = None  # 毕业时间
    entryDate: Optional[str] = None
    employmentRegion: Optional[str] = None
    employmentCompany: Optional[str] = None
    employmentPosition: Optional[str] = None
    probationarySalary: Optional[int] = None
    regularSalary: Optional[int] = None
    followUpStatus: Optional[str] = None
    followUpAssessmentSalary: Optional[int] = None


class ListOutput(BaseModel):
    校区名称: str
    年份: int
    班级名称: str
    行列表: List[Row] = Field(default_factory=list)


class SavePayload(BaseModel):
    校区名称: str
    年份: int
    班级名称: str
    行列表: List[Row] = Field(default_factory=list)


@router.on_event("startup")
def _startup_init():
    try:
        init_tables()
    except Exception as e:
        print(f"[teaching-quality] 初始化 QT班就业信息表失败: {e}")


@router.get(
    "/qt-class-employment-info",
    response_model=ListOutput,
    summary="获取 QT班就业信息表（按班级）",
)
def get_rows(
    campus: str = Query(..., alias="campus"),
    year: int = Query(..., alias="year"),
    clazz: str = Query(..., alias="clazz"),
    db: Session = Depends(get_db),
):
    init_tables()
    rows = fetch_rows(db, 校区名称=campus, 年份=year, 班级名称=clazz)

    # 若该班本年度尚未有就业信息，则从"班级档案表"拉取学生信息做一次性初始化写入
    if not rows:
        try:
            init_class_file_tables()
            # 兼容"盛邦/盛邦校区"写法
            variants = {str(campus).strip()}
            if str(campus).endswith("校区"):
                variants.add(str(campus)[:-2])
            else:
                variants.add(str(campus) + "校区")

            cf_rows = []
            for cp in variants:
                cf_rows = fetch_class_file_rows(db, 校区名称=cp, 班级名称=clazz)
                if cf_rows:
                    break

            if cf_rows:
                mapped: list[dict] = []
                serial_num = 1
                for r in cf_rows:
                    # 获取学员状态和审批无需就业状态
                    student_status = str(getattr(r, "学员状态", "") or "").strip()
                    employment_approval_status = str(getattr(r, "审批无需就业", "") or "").strip()
                    student_name = str(getattr(r, "姓名", "") or "").strip()
                    
                    # 筛选条件：
                    # 1. 排除审批无需就业为"无需就业"的学生
                    # 2. 排除学员状态为"休学"、"退学"、"退费"的学生
                    if not student_name:
                        continue
                    if employment_approval_status == "无需就业":
                        continue
                    if student_status in ["休学", "退学", "退费"]:
                        continue
                    
                    # 年龄优先使用"毕业年龄"，没有则用"入学年龄"，否则空
                    try:
                        # 优先取毕业年龄，其次是入学年龄，最后才是 0
                        age_text = getattr(r, "毕业年龄", None) or getattr(r, "入学年龄", None) or "0"
                        age_val = int(age_text) or None
                    except (ValueError, TypeError):
                        age_val = None
                    mapped.append({
                        "serialNumber": serial_num,
                        "name": student_name,
                        "gender": getattr(r, "性别", None),
                        "idCard": getattr(r, "身份证号", None),
                        "age": age_val,
                        "reportedMajor": getattr(r, "所报专业", None),
                        "education": getattr(r, "学历", None),
                        "major": getattr(r, "过往专业", None),
                        "graduateSchool": getattr(r, "毕业学校", None),
                        "highestDegreeCert": getattr(r, "最高学历及性质", None),
                        "phone": getattr(r, "联系电话", None),
                        "address": getattr(r, "通信地址", None),
                        # 从班级档案表获取毕业时间
                        "graduationDate": getattr(r, "毕业时间", None) or getattr(r, "graduationDate", None) or getattr(r, "毕业日期", None) or getattr(r, "结业时间", None) or getattr(r, "结业日期", None),
                        # 就业相关初始为空，由班主任/就业老师后续维护
                        "entryDate": None,
                        "employmentRegion": None,
                        "employmentCompany": None,
                        "employmentPosition": None,
                        "probationarySalary": None,
                        "regularSalary": None,
                        "followUpStatus": None,
                        "followUpAssessmentSalary": None,
                    })
                    serial_num += 1
                replace_rows(
                    db,
                    校区名称=campus,
                    年份=year,
                    班级名称=clazz,
                    行列表=mapped,
                )
                db.commit()
                rows = fetch_rows(db, 校区名称=campus, 年份=year, 班级名称=clazz)
        except Exception as _e:
            # 初始化失败不影响页面，返回空模板由前端编辑
            pass

    # 若已存在数据但身份证号或年龄缺失，可尝试用班级档案表进行补全一次（仅补全空字段）
    if rows and any(getattr(r, "身份证号", None) in (None, "") or getattr(r, "年龄", None) in (None, 0) for r in rows):
        try:
            init_class_file_tables()
            cf_rows = fetch_class_file_rows(db, 校区名称=campus, 班级名称=clazz)
            cf_map = {getattr(c, "姓名", None): c for c in cf_rows}
            updated = False
            for r in rows:
                if getattr(r, "身份证号", None) in (None, "") or getattr(r, "年龄", None) in (None, 0):
                    cf = cf_map.get(r.姓名)
                    if cf:
                        if getattr(r, "身份证号", None) in (None, ""):
                            r.身份证号 = getattr(cf, "身份证号", None)
                            updated = True
                        if getattr(r, "年龄", None) in (None, 0):
                            try:
                                age_text = getattr(cf, "毕业年龄", None) or getattr(cf, "入学年龄", None)
                                if age_text:
                                    r.年龄 = int(age_text)
                                    updated = True
                            except Exception:
                                pass
            if updated:
                db.commit()
        except Exception:
            pass

    out_rows: List[Row] = []
    for r in rows:
        out_rows.append(
            Row(
                serialNumber=r.序号,
                name=r.姓名,
                gender=r.性别,
                idCard=getattr(r, "身份证号", None),
                age=r.年龄,
                reportedMajor=r.所报专业,
                education=r.学历,
                major=r.专业,
                graduateSchool=r.毕业学校,
                highestDegreeCert=r.最高学历证书及性质,
                phone=r.联系电话,
                address=r.通信地址,
                graduationDate=getattr(r, "毕业时间", None),
                entryDate=r.入职时间,
                employmentRegion=r.就业地区,
                employmentCompany=r.就业单位,
                employmentPosition=r.就业岗位,
                probationarySalary=r.试用期薪资,
                regularSalary=r.转正薪资,
                followUpStatus=getattr(r, "回访情况", None),
                followUpAssessmentSalary=r.回访考核薪资,
            )
        )
    # 返回时使用标准化的校区名称
    normalized_campus = _normalize_campus_name(campus)
    return ListOutput(校区名称=normalized_campus, 年份=year, 班级名称=clazz, 行列表=out_rows)


@router.post(
    "/qt-class-employment-info",
    response_model=ListOutput,
    summary="保存 QT班就业信息表（按班级覆盖写入）",
)
def save_rows(payload: SavePayload, db: Session = Depends(get_db)):
    init_tables()
    replace_rows(
        db,
        校区名称=payload.校区名称,
        年份=payload.年份,
        班级名称=payload.班级名称,
        行列表=[row.model_dump() for row in payload.行列表],
    )
    db.commit()

    rows = fetch_rows(db, 校区名称=payload.校区名称, 年份=payload.年份, 班级名称=payload.班级名称)
    out_rows: List[Row] = []
    for r in rows:
        out_rows.append(
            Row(
                serialNumber=r.序号,
                name=r.姓名,
                gender=r.性别,
                idCard=getattr(r, "身份证号", None),
                age=r.年龄,
                reportedMajor=r.所报专业,
                education=r.学历,
                major=r.专业,
                graduateSchool=r.毕业学校,
                highestDegreeCert=r.最高学历证书及性质,
                phone=r.联系电话,
                address=r.通信地址,
                graduationDate=getattr(r, "毕业时间", None),
                entryDate=r.入职时间,
                employmentRegion=r.就业地区,
                employmentCompany=r.就业单位,
                employmentPosition=r.就业岗位,
                probationarySalary=r.试用期薪资,
                regularSalary=r.转正薪资,
                followUpStatus=getattr(r, "回访情况", None),
                followUpAssessmentSalary=r.回访考核薪资,
            )
        )
    # 返回时使用标准化的校区名称
    normalized_campus = _normalize_campus_name(payload.校区名称)
    return ListOutput(校区名称=normalized_campus, 年份=payload.年份, 班级名称=payload.班级名称, 行列表=out_rows)


# 注意：/qt-class-employment-summary 路由已由 TQ_class_employment_summary_api.py 提供
# 此文件仅提供 /qt-class-employment-info 路由（班级就业信息明细表）
# 避免路由重复定义导致冲突
