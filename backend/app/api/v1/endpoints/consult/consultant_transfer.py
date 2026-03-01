"""
咨询师转量API接口

实现咨询师之间批量转量功能：
1. 批量把某个咨询师的所有咨询量转给另一个咨询师
2. 标记转量来源，方便后续分析数据指标
3. 跨校区转量需要审批
"""

from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from datetime import datetime
from pydantic import BaseModel, Field

from .....core.database import get_db
from .....core.auth import get_current_active_user
from app.models.user import User
from app.models.consult.consultation_record import 咨询量主表, 咨询量明细表


router = APIRouter(prefix="/consultant-transfer", tags=["咨询师转量"])


# ==================== 请求/响应模型 ====================

class ConsultantInfo(BaseModel):
    """咨询师信息"""
    name: str = Field(..., description="咨询师姓名")
    campus: str = Field(..., description="所属校区")
    record_count: int = Field(..., description="当前咨询量数量")


class BatchTransferRequest(BaseModel):
    """批量转量请求"""
    source_consultant: str = Field(..., description="原咨询师")
    target_consultant: str = Field(..., description="目标咨询师")
    target_campus: Optional[str] = Field(None, description="目标校区（跨校区转量时需要）")
    reason: str = Field(..., description="转量原因")
    record_ids: Optional[List[int]] = Field(None, description="指定转量的记录ID列表（可选，为空则转全部）")


class BatchTransferResponse(BaseModel):
    """批量转量响应"""
    success: bool
    message: str
    total_count: int = Field(..., description="总记录数")
    transferred_count: int = Field(..., description="已转量数")
    pending_approval_count: int = Field(0, description="待审批数（跨校区）")
    failed_count: int = Field(0, description="失败数")
    is_cross_campus: bool = Field(False, description="是否跨校区转量")
    approval_required: bool = Field(False, description="是否需要审批")


class TransferApprovalRequest(BaseModel):
    """转量审批请求"""
    record_ids: List[int] = Field(..., description="待审批的记录ID列表")
    approved: bool = Field(..., description="是否批准")
    opinion: str = Field(..., description="审批意见")


class TransferApprovalResponse(BaseModel):
    """转量审批响应"""
    success: bool
    message: str
    approved_count: int = Field(0, description="批准数量")
    rejected_count: int = Field(0, description="拒绝数量")


class PendingApprovalRecord(BaseModel):
    """待审批记录"""
    record_id: int
    phone: Optional[str]
    name: Optional[str]
    source_consultant: str
    target_consultant: str
    source_campus: str
    target_campus: str
    apply_time: str
    applicant: str
    reason: str


class TransferApproverConfig(BaseModel):
    """转量审批人配置"""
    campus: str = Field(..., description="校区")
    approvers: List[str] = Field(..., description="审批人列表")


class TransferRecordHistory(BaseModel):
    """转量历史记录"""
    record_id: int
    phone: Optional[str]
    name: Optional[str]
    original_consultant: str
    target_consultant: str
    transfer_time: str
    operator: str
    transfer_type: str
    reason: Optional[str]


# ==================== API接口 ====================

@router.get("/consultants", response_model=List[ConsultantInfo], summary="获取咨询师列表")
def get_consultants(
    campus: Optional[str] = Query(None, description="校区筛选"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    获取咨询师列表及其当前咨询量数量
    """
    query = db.query(
        咨询量明细表.咨询师,
        咨询量明细表.校区,
    ).filter(
        咨询量明细表.咨询师.isnot(None),
        咨询量明细表.咨询师 != '',
        咨询量明细表.是否无效量 != 1,
    )
    
    if campus:
        query = query.filter(咨询量明细表.校区 == campus)
    
    # 按咨询师和校区分组统计
    from sqlalchemy import func
    results = db.query(
        咨询量明细表.咨询师,
        咨询量明细表.校区,
        func.count(咨询量明细表.记录ID).label('count')
    ).filter(
        咨询量明细表.咨询师.isnot(None),
        咨询量明细表.咨询师 != '',
        咨询量明细表.是否无效量 != 1,
    )
    
    if campus:
        results = results.filter(咨询量明细表.校区 == campus)
    
    results = results.group_by(
        咨询量明细表.咨询师,
        咨询量明细表.校区
    ).all()
    
    return [
        ConsultantInfo(
            name=r[0],
            campus=r[1] or "未知校区",
            record_count=r[2]
        )
        for r in results
    ]


@router.get("/preview", summary="预览转量数据")
def preview_transfer(
    source_consultant: str = Query(..., description="原咨询师"),
    target_consultant: str = Query(..., description="目标咨询师"),
    target_campus: Optional[str] = Query(None, description="目标校区"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    预览转量操作会影响的数据
    """
    # 查询原咨询师的咨询量
    records = db.query(咨询量明细表).filter(
        咨询量明细表.咨询师 == source_consultant,
        咨询量明细表.是否无效量 != 1,
    ).all()
    
    if not records:
        return {
            "success": True,
            "total_count": 0,
            "records": [],
            "is_cross_campus": False,
            "approval_required": False,
        }
    
    # 判断是否跨校区
    source_campuses = set(r.校区 for r in records if r.校区)
    is_cross_campus = bool(target_campus and target_campus not in source_campuses)
    
    return {
        "success": True,
        "total_count": len(records),
        "records": [
            {
                "记录ID": r.记录ID,
                "电话": r.电话,
                "咨询者姓名": r.咨询者姓名,
                "校区": r.校区,
                "登记日期": r.登记日期.isoformat() if r.登记日期 else None,
                "状态": r.状态,
            }
            for r in records[:100]  # 最多返回100条预览
        ],
        "is_cross_campus": is_cross_campus,
        "approval_required": is_cross_campus,  # 跨校区需要审批
    }


@router.post("/batch", response_model=BatchTransferResponse, summary="批量转量")
def batch_transfer(
    request: BatchTransferRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    批量把某个咨询师的咨询量转给另一个咨询师
    
    - 同校区转量：直接执行
    - 跨校区转量：需要审批
    """
    operator = current_user.real_name or current_user.username
    now = datetime.now()
    
    # 构建查询条件
    query = db.query(咨询量明细表).filter(
        咨询量明细表.咨询师 == request.source_consultant,
        咨询量明细表.是否无效量 != 1,
    )
    
    # 如果指定了记录ID，则只转这些记录
    if request.record_ids:
        query = query.filter(咨询量明细表.记录ID.in_(request.record_ids))
    
    records = query.all()
    
    if not records:
        raise HTTPException(status_code=400, detail="没有找到可转量的记录")
    
    # 判断是否跨校区
    source_campuses = set(r.校区 for r in records if r.校区)
    target_campus = request.target_campus
    is_cross_campus = bool(target_campus and target_campus not in source_campuses)
    
    transferred_count = 0
    pending_approval_count = 0
    failed_count = 0
    
    for record in records:
        try:
            # 检查该条记录是否跨校区
            record_is_cross = target_campus and record.校区 != target_campus
            
            if record_is_cross:
                # 跨校区转量 - 需要审批
                record.转量审批状态 = "待审批"
                record.原咨询师 = request.source_consultant
                record.转自咨询师 = request.source_consultant
                record.原校区 = record.校区
                record.目标校区 = target_campus
                record.转量原因 = request.reason
                record.转量操作人 = operator
                record.转量时间 = now
                # 暂时不更新咨询师和校区，等审批通过后再更新
                pending_approval_count += 1
            else:
                # 同校区转量 - 直接执行
                record.原咨询师 = request.source_consultant
                record.转自咨询师 = request.source_consultant
                record.咨询师 = request.target_consultant
                record.是否已转量 = 1
                record.转量类型 = "咨询师转量"
                record.转量时间 = now
                record.转量操作人 = operator
                record.转量原因 = request.reason
                record.咨询师转量次数 = (record.咨询师转量次数 or 0) + 1
                
                if target_campus:
                    record.原校区 = record.校区
                    record.目标校区 = target_campus
                    record.校区 = target_campus
                
                transferred_count += 1
                
        except Exception as e:
            failed_count += 1
            print(f"转量记录 {record.记录ID} 失败: {e}")
    
    db.commit()
    
    return BatchTransferResponse(
        success=True,
        message=f"批量转量完成",
        total_count=len(records),
        transferred_count=transferred_count,
        pending_approval_count=pending_approval_count,
        failed_count=failed_count,
        is_cross_campus=is_cross_campus,
        approval_required=pending_approval_count > 0,
    )


@router.get("/pending-approvals", response_model=List[PendingApprovalRecord], summary="获取待审批的转量记录")
def get_pending_approvals(
    campus: Optional[str] = Query(None, description="目标校区筛选"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    获取待审批的跨校区转量记录
    """
    query = db.query(咨询量明细表).filter(
        咨询量明细表.转量审批状态 == "待审批"
    )
    
    if campus:
        query = query.filter(咨询量明细表.目标校区 == campus)
    
    records = query.all()
    
    return [
        PendingApprovalRecord(
            record_id=r.记录ID,
            phone=r.电话,
            name=r.咨询者姓名,
            source_consultant=r.原咨询师 or "",
            target_consultant="",  # 待审批状态时目标咨询师可能未定
            source_campus=r.原校区 or r.校区 or "",
            target_campus=r.目标校区 or "",
            apply_time=r.转量时间.isoformat() if r.转量时间 else "",
            applicant=r.转量操作人 or "",
            reason=r.转量原因 or "",
        )
        for r in records
    ]


@router.post("/approve", response_model=TransferApprovalResponse, summary="审批转量申请")
def approve_transfer(
    request: TransferApprovalRequest,
    target_consultant: str = Query(..., description="目标咨询师"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    审批跨校区转量申请
    """
    approver = current_user.real_name or current_user.username
    now = datetime.now()
    
    records = db.query(咨询量明细表).filter(
        咨询量明细表.记录ID.in_(request.record_ids),
        咨询量明细表.转量审批状态 == "待审批"
    ).all()
    
    approved_count = 0
    rejected_count = 0
    
    for record in records:
        record.转量审批人 = approver
        record.转量审批时间 = now
        record.转量审批意见 = request.opinion
        
        if request.approved:
            # 审批通过 - 执行转量
            record.转量审批状态 = "已通过"
            record.咨询师 = target_consultant
            record.校区 = record.目标校区
            record.是否已转量 = 1
            record.转量类型 = "跨校区咨询师转量"
            record.咨询师转量次数 = (record.咨询师转量次数 or 0) + 1
            approved_count += 1
        else:
            # 审批拒绝 - 恢复原状
            record.转量审批状态 = "已拒绝"
            # 清除转量相关字段
            record.目标校区 = None
            record.原校区 = None
            rejected_count += 1
    
    db.commit()
    
    return TransferApprovalResponse(
        success=True,
        message=f"审批完成，通过 {approved_count} 条，拒绝 {rejected_count} 条",
        approved_count=approved_count,
        rejected_count=rejected_count,
    )


@router.get("/history", response_model=List[TransferRecordHistory], summary="获取转量历史")
def get_transfer_history(
    consultant: Optional[str] = Query(None, description="咨询师筛选"),
    campus: Optional[str] = Query(None, description="校区筛选"),
    start_date: Optional[str] = Query(None, description="开始日期"),
    end_date: Optional[str] = Query(None, description="结束日期"),
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    获取咨询师转量历史记录
    """
    query = db.query(咨询量明细表).filter(
        咨询量明细表.转自咨询师.isnot(None)
    )
    
    if consultant:
        query = query.filter(
            (咨询量明细表.转自咨询师 == consultant) | 
            (咨询量明细表.咨询师 == consultant)
        )
    
    if campus:
        query = query.filter(
            (咨询量明细表.校区 == campus) |
            (咨询量明细表.原校区 == campus)
        )
    
    if start_date:
        query = query.filter(咨询量明细表.转量时间 >= start_date)
    
    if end_date:
        query = query.filter(咨询量明细表.转量时间 <= end_date)
    
    # 分页
    offset = (page - 1) * page_size
    records = query.order_by(咨询量明细表.转量时间.desc()).offset(offset).limit(page_size).all()
    
    return [
        TransferRecordHistory(
            record_id=r.记录ID,
            phone=r.电话,
            name=r.咨询者姓名,
            original_consultant=r.转自咨询师 or "",
            target_consultant=r.咨询师 or "",
            transfer_time=r.转量时间.isoformat() if r.转量时间 else "",
            operator=r.转量操作人 or "",
            transfer_type=r.转量类型 or "咨询师转量",
            reason=r.转量原因,
        )
        for r in records
    ]


@router.get("/statistics", summary="获取转量统计")
def get_transfer_statistics(
    campus: Optional[str] = Query(None, description="校区筛选"),
    start_date: Optional[str] = Query(None, description="开始日期"),
    end_date: Optional[str] = Query(None, description="结束日期"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    获取咨询师转量统计数据
    """
    from sqlalchemy import func
    
    query = db.query(咨询量明细表).filter(
        咨询量明细表.转自咨询师.isnot(None)
    )
    
    if campus:
        query = query.filter(咨询量明细表.校区 == campus)
    
    if start_date:
        query = query.filter(咨询量明细表.转量时间 >= start_date)
    
    if end_date:
        query = query.filter(咨询量明细表.转量时间 <= end_date)
    
    # 转出统计（按原咨询师分组）
    transfer_out = db.query(
        咨询量明细表.转自咨询师,
        func.count(咨询量明细表.记录ID).label('count')
    ).filter(
        咨询量明细表.转自咨询师.isnot(None)
    )
    if campus:
        transfer_out = transfer_out.filter(咨询量明细表.原校区 == campus)
    transfer_out = transfer_out.group_by(咨询量明细表.转自咨询师).all()
    
    # 转入统计（按当前咨询师分组）
    transfer_in = db.query(
        咨询量明细表.咨询师,
        func.count(咨询量明细表.记录ID).label('count')
    ).filter(
        咨询量明细表.转自咨询师.isnot(None)
    )
    if campus:
        transfer_in = transfer_in.filter(咨询量明细表.校区 == campus)
    transfer_in = transfer_in.group_by(咨询量明细表.咨询师).all()
    
    return {
        "success": True,
        "transfer_out": [
            {"consultant": r[0], "count": r[1]} for r in transfer_out
        ],
        "transfer_in": [
            {"consultant": r[0], "count": r[1]} for r in transfer_in
        ],
        "total_transfers": query.count(),
    }
