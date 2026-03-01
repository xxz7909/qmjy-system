from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.market.douyin_daily_data import (
    DouyinDailyDataBulkSaveRequest,
    DouyinDailyDataBulkSaveResponse,
    DouyinDailyDataListResponse,
    DouyinDailyDataRowOut,
)
from app.services.market.douyin_daily_data import bulk_upsert_month, list_month

router = APIRouter()


# 校区标识到完整名称的映射（支持ID、简称、完整名称）
CAMPUS_TO_FULL_NAME = {
    # 数字ID映射
    '1': '河北盛邦校区',
    '2': '河北冀美校区',
    '3': '河北石美校区',
    '4': '山西晋美校区',
    '5': '山西原美校区',
    '6': '山西太美校区',
    '7': '广西桂美校区',
    '8': '贵州黔美校区',
    # 简称映射（前端实际传递的值）
    'shengbang': '河北盛邦校区',
    'jimei': '河北冀美校区',
    'shimei': '河北石美校区',
    'jinmei': '山西晋美校区',
    'yuanmei': '山西原美校区',
    'taimei': '山西太美校区',
    'guimei': '广西桂美校区',
    'qianmei': '贵州黔美校区',
    # 完整名称映射（直接返回）
    '河北盛邦校区': '河北盛邦校区',
    '河北冀美校区': '河北冀美校区',
    '河北石美校区': '河北石美校区',
    '山西晋美校区': '山西晋美校区',
    '山西原美校区': '山西原美校区',
    '山西太美校区': '山西太美校区',
    '广西桂美校区': '广西桂美校区',
    '贵州黔美校区': '贵州黔美校区',
}


def get_campus_full_name(campus_id_or_name: str) -> str:
    """
    将前端传递的校区ID、简称或名称转换为完整的校区名称
    - ID（如'1'） -> '河北盛邦校区'
    - 简称（如'shengbang'） -> '河北盛邦校区'
    - 完整名称（如'河北盛邦校区'） -> '河北盛邦校区'
    """
    full_name = CAMPUS_TO_FULL_NAME.get(campus_id_or_name, campus_id_or_name)
    return full_name


@router.get(
    '/douyin-daily-data',
    response_model=DouyinDailyDataListResponse,
    summary='获取市场部抖音日度数据（按校区+月份）',
)
def get_douyin_daily_data(
    campus: str = Query(..., description='校区名称或ID'),
    month: str = Query(..., description='月份，格式 YYYY-MM'),
    db: Session = Depends(get_db),
):
    # 将前端传递的ID转换为完整的校区名称
    campus_full_name = get_campus_full_name(campus)
    print(f"[GET] 接收到校区参数: {campus}, 转换为: {campus_full_name}")
    
    items = list_month(db, campus_full_name, month)
    return {
        'items': [
            DouyinDailyDataRowOut(
                id=i.id,
                campus=i.校区,
                date=i.日期,
                actual_income=i.抖音实际收入,
                refund_count=i.退费数,
                net_signup=i.净报名,
                gross_total=i.毛报总数,
                order_count=i.订座数,
                visit_count=i.上门人数,
                consult_count=i.抖音咨询量,
                consumption=i.抖音花费,
                display_count=i.展示次数,
                click_count=i.点击次数,
                avg_display_price=i.平均千次展示费用,
                conversion_count=i.转化数,
                form_submit_count=i.表单提交数,
                private_message_count=i.私信咨询数,
                phone_call_count=i.电话拨打数,
                online_consult_count=i.在线咨询数,
                coupon_receive_count=i.卡券领取数,
                smart_phone_count=i.智能电话数,
                effective_consult_count=i.有效咨询量,
            )
            for i in items
        ],
    }


@router.post(
    '/douyin-daily-data/bulk-save',
    response_model=DouyinDailyDataBulkSaveResponse,
    summary='批量保存市场部抖音日度数据（按校区+月份 upsert）',
)
def bulk_save_douyin_daily_data(payload: DouyinDailyDataBulkSaveRequest, db: Session = Depends(get_db)):
    # 将前端传递的ID转换为完整的校区名称
    campus_full_name = get_campus_full_name(payload.campus)
    print(f"[POST] 接收到校区参数: {payload.campus}, 转换为: {campus_full_name}")
    
    items = bulk_upsert_month(db, campus_full_name, payload.month, payload.rows)
    return {
        'saved_count': len(items),
        'items': [
            DouyinDailyDataRowOut(
                id=i.id,
                campus=i.校区,
                date=i.日期,
                actual_income=i.抖音实际收入,
                refund_count=i.退费数,
                net_signup=i.净报名,
                gross_total=i.毛报总数,
                order_count=i.订座数,
                visit_count=i.上门人数,
                consult_count=i.抖音咨询量,
                consumption=i.抖音花费,
                display_count=i.展示次数,
                click_count=i.点击次数,
                avg_display_price=i.平均千次展示费用,
                conversion_count=i.转化数,
                form_submit_count=i.表单提交数,
                private_message_count=i.私信咨询数,
                phone_call_count=i.电话拨打数,
                online_consult_count=i.在线咨询数,
                coupon_receive_count=i.卡券领取数,
                smart_phone_count=i.智能电话数,
                effective_consult_count=i.有效咨询量,
            )
            for i in items
        ],
    }

