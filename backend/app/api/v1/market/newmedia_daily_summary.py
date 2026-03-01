from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, date
from typing import List, Optional
from decimal import Decimal

from app.core.database import get_db
from app.models.market.douyin_daily_data import 市场部抖音日度数据表
from app.models.market.kuaishou_daily_data import 市场部快手日度数据表
from app.models.market.xiaohongshu_daily_data import 市场部小红书日度数据表
from app.models.market.wechat_video_daily_data import 市场部微信视频号日度数据表
from app.models.market.bilibili_daily_data import 市场部B站日度数据表

router = APIRouter()


# 校区映射：统一校区名称
CAMPUS_MAPPING = {
    '河北盛邦校区': '盛邦',
    '河北冀美校区': '冀美',
    '河北石美校区': '石美',
    '山西晋美校区': '晋美',
    '山西原美校区': '原美',
    '山西太美校区': '太美',
    '广西桂美校区': '桂美',
    '贵州黔美校区': '黔美',
    '广西邕美校区': '邕美',
}


def normalize_campus_name(campus: str) -> str:
    """标准化校区名称"""
    return CAMPUS_MAPPING.get(campus, campus)


@router.get(
    '/douyin-platform-summary',
    summary='获取抖音平台数据汇总（按日期范围和校区）',
)
def get_douyin_platform_summary(
    start_date: str = Query(..., description='开始日期，格式 YYYY-MM-DD'),
    end_date: str = Query(..., description='结束日期，格式 YYYY-MM-DD'),
    db: Session = Depends(get_db),
):
    """
    汇总抖音平台的日度数据
    按校区分组，返回指定日期范围内的汇总数据
    
    返回字段：
    - campus: 校区名称
    - actual_consumption: 实际消费（抖音花费）
    - actual_consult_count: 实际咨询量（抖音咨询量）
    - visit_count: 上门人数
    - actual_registration: 实际报名（净报名）
    - actual_income: 实际收入（抖音实际收入）
    - display_count: 展示次数
    - click_count: 点击次数
抖音平台数据分析    - avg_thousand_display_cost: 平均千次展示费用（取最新记录的值）
    """
    try:
        # 解析日期
        start = datetime.strptime(start_date, '%Y-%m-%d').date()
        end = datetime.strptime(end_date, '%Y-%m-%d').date()
        
        # 存储各校区的汇总数据
        campus_summary = {}
        
        # 获取所有校区列表
        campus_list = db.query(市场部抖音日度数据表.校区).filter(
            市场部抖音日度数据表.日期 >= start,
            市场部抖音日度数据表.日期 <= end,
        ).distinct().all()
        
        for (campus_name,) in campus_list:
            # 汇总该校区的数据
            summary = db.query(
                func.sum(市场部抖音日度数据表.抖音花费).label('consumption'),
                func.sum(市场部抖音日度数据表.抖音咨询量).label('consult_count'),
                func.sum(市场部抖音日度数据表.上门人数).label('visit_count'),
                func.sum(市场部抖音日度数据表.净报名).label('net_signup'),
                func.sum(市场部抖音日度数据表.抖音实际收入).label('actual_income'),
                func.sum(市场部抖音日度数据表.展示次数).label('display_count'),
                func.sum(市场部抖音日度数据表.点击次数).label('click_count'),
            ).filter(
                市场部抖音日度数据表.校区 == campus_name,
                市场部抖音日度数据表.日期 >= start,
                市场部抖音日度数据表.日期 <= end,
            ).first()
            
            # 单独计算平均千次展示费用（只计算有效记录，排除0值）
            avg_cost_result = db.query(
                func.avg(市场部抖音日度数据表.平均千次展示费用).label('avg_cost'),
            ).filter(
                市场部抖音日度数据表.校区 == campus_name,
                市场部抖音日度数据表.日期 >= start,
                市场部抖音日度数据表.日期 <= end,
                市场部抖音日度数据表.平均千次展示费用 > 0,  # 只计算有效记录
            ).first()
            
            # 获取平均千次展示费用的平均值
            avg_cost = float(avg_cost_result.avg_cost) if avg_cost_result and avg_cost_result.avg_cost is not None else 0.0
            
            campus = normalize_campus_name(campus_name)
            campus_summary[campus] = {
                'campus': campus,
                'actual_consumption': float(summary.consumption or 0),
                'actual_consult_count': int(summary.consult_count or 0),
                'visit_count': int(summary.visit_count or 0),
                'actual_registration': int(summary.net_signup or 0),
                'actual_income': float(summary.actual_income or 0),
                'display_count': int(summary.display_count or 0),
                'click_count': int(summary.click_count or 0),
                'avg_thousand_display_cost': avg_cost,
            }
        
        # 计算总计
        total_summary = {
            'campus': '合计',
            'actual_consumption': 0,
            'actual_consult_count': 0,
            'visit_count': 0,
            'actual_registration': 0,
            'actual_income': 0,
            'display_count': 0,
            'click_count': 0,
            'avg_thousand_display_cost': 0,
        }
        
        # 用于计算各校区千次展示费用的简单平均
        campus_cost_sum = 0
        campus_cost_count = 0
        
        for campus_data in campus_summary.values():
            total_summary['actual_consumption'] += campus_data['actual_consumption']
            total_summary['actual_consult_count'] += campus_data['actual_consult_count']
            total_summary['visit_count'] += campus_data['visit_count']
            total_summary['actual_registration'] += campus_data['actual_registration']
            total_summary['actual_income'] += campus_data['actual_income']
            total_summary['display_count'] += campus_data['display_count']
            total_summary['click_count'] += campus_data['click_count']
            
            # 计算简单平均：所有校区的千次展示费用相加后除以校区数
            if campus_data['avg_thousand_display_cost'] > 0:
                campus_cost_sum += campus_data['avg_thousand_display_cost']
                campus_cost_count += 1
        
        # 计算总计的平均千次展示费用（简单平均）
        if campus_cost_count > 0:
            total_summary['avg_thousand_display_cost'] = campus_cost_sum / campus_cost_count
        
        # 返回结果：总计 + 各校区数据
        result = [total_summary] + list(campus_summary.values())
        
        return {
            'success': True,
            'data': result,
            'start_date': start_date,
            'end_date': end_date,
        }
        
    except Exception as e:
        return {
            'success': False,
            'error': str(e),
            'data': [],
        }


@router.get(
    '/kuaishou-platform-summary',
    summary='获取快手平台数据汇总（按日期范围和校区）',
)
def get_kuaishou_platform_summary(
    start_date: str = Query(..., description='开始日期，格式 YYYY-MM-DD'),
    end_date: str = Query(..., description='结束日期，格式 YYYY-MM-DD'),
    db: Session = Depends(get_db),
):
    """
    汇总快手平台的日度数据
    按校区分组，返回指定日期范围内的汇总数据
    
    返回字段：
    - campus: 校区名称
    - actual_consumption: 实际消费（快手花费）
    - actual_consult_count: 实际咨询量（快手咨询量）
    - visit_count: 上门人数
    - actual_registration: 实际报名（净报名）
    - actual_income: 实际收入（快手实际收入）
    - material_display_count: 素材曝光数
    - action_count: 行为数（行为点击数）
    - seal_cover_count: 封面曝光数
    - seal_click_count: 封面点击数
    """
    try:
        # 解析日期
        start = datetime.strptime(start_date, '%Y-%m-%d').date()
        end = datetime.strptime(end_date, '%Y-%m-%d').date()
        
        # 存储各校区的汇总数据
        campus_summary = {}
        
        # 获取所有校区列表
        campus_list = db.query(市场部快手日度数据表.校区).filter(
            市场部快手日度数据表.日期 >= start,
            市场部快手日度数据表.日期 <= end,
        ).distinct().all()
        
        for (campus_name,) in campus_list:
            # 汇总该校区的数据
            summary = db.query(
                func.sum(市场部快手日度数据表.快手花费).label('consumption'),
                func.sum(市场部快手日度数据表.快手咨询量).label('consult_count'),
                func.sum(市场部快手日度数据表.上门人数).label('visit_count'),
                func.sum(市场部快手日度数据表.净报名).label('net_signup'),
                func.sum(市场部快手日度数据表.快手实际收入).label('actual_income'),
                func.sum(市场部快手日度数据表.素材曝光数).label('material_display_count'),
                func.sum(市场部快手日度数据表.行为数).label('action_count'),
                func.sum(市场部快手日度数据表.封面曝光数).label('seal_cover_count'),
                func.sum(市场部快手日度数据表.封面点击数).label('seal_click_count'),
            ).filter(
                市场部快手日度数据表.校区 == campus_name,
                市场部快手日度数据表.日期 >= start,
                市场部快手日度数据表.日期 <= end,
            ).first()
            
            campus = normalize_campus_name(campus_name)
            campus_summary[campus] = {
                'campus': campus,
                'actual_consumption': float(summary.consumption or 0),
                'actual_consult_count': int(summary.consult_count or 0),
                'visit_count': int(summary.visit_count or 0),
                'actual_registration': int(summary.net_signup or 0),
                'actual_income': float(summary.actual_income or 0),
                'material_display_count': int(summary.material_display_count or 0),
                'action_count': int(summary.action_count or 0),
                'seal_cover_count': int(summary.seal_cover_count or 0),
                'seal_click_count': int(summary.seal_click_count or 0),
            }
        
        # 计算总计
        total_summary = {
            'campus': '合计',
            'actual_consumption': 0,
            'actual_consult_count': 0,
            'visit_count': 0,
            'actual_registration': 0,
            'actual_income': 0,
            'material_display_count': 0,
            'action_count': 0,
            'seal_cover_count': 0,
            'seal_click_count': 0,
        }
        
        for campus_data in campus_summary.values():
            total_summary['actual_consumption'] += campus_data['actual_consumption']
            total_summary['actual_consult_count'] += campus_data['actual_consult_count']
            total_summary['visit_count'] += campus_data['visit_count']
            total_summary['actual_registration'] += campus_data['actual_registration']
            total_summary['actual_income'] += campus_data['actual_income']
            total_summary['material_display_count'] += campus_data['material_display_count']
            total_summary['action_count'] += campus_data['action_count']
            total_summary['seal_cover_count'] += campus_data['seal_cover_count']
            total_summary['seal_click_count'] += campus_data['seal_click_count']
        
        # 返回结果：总计 + 各校区数据
        result = [total_summary] + list(campus_summary.values())
        
        return {
            'success': True,
            'data': result,
            'start_date': start_date,
            'end_date': end_date,
        }
        
    except Exception as e:
        return {
            'success': False,
            'error': str(e),
            'data': [],
        }


@router.get(
    '/newmedia-daily-summary',
    summary='获取新媒体日度数据汇总（按日期范围和校区）',
)
def get_newmedia_daily_summary(
    start_date: str = Query(..., description='开始日期，格式 YYYY-MM-DD'),
    end_date: str = Query(..., description='结束日期，格式 YYYY-MM-DD'),
    db: Session = Depends(get_db),
):
    """
    汇总所有新媒体平台（抖音、快手、小红书、视频号、B站）的日度数据
    按校区分组，返回指定日期范围内的汇总数据
    
    返回字段：
    - campus: 校区名称
    - actual_consumption: 实际消费（所有平台花费总和）
    - actual_consult_count: 实际咨询量（所有平台咨询量总和）
    - visit_count: 上门人数（所有平台上门人数总和）
    - actual_registration: 实际报名（所有平台净报名总和）
    - actual_income: 实际收入（所有平台实际收入总和）
    """
    try:
        # 解析日期
        start = datetime.strptime(start_date, '%Y-%m-%d').date()
        end = datetime.strptime(end_date, '%Y-%m-%d').date()
        
        # 存储各校区的汇总数据
        campus_summary = {}
        
        # 1. 汇总抖音数据
        douyin_data = db.query(
            市场部抖音日度数据表.校区,
            func.sum(市场部抖音日度数据表.抖音花费).label('consumption'),
            func.sum(市场部抖音日度数据表.抖音咨询量).label('consult_count'),
            func.sum(市场部抖音日度数据表.上门人数).label('visit_count'),
            func.sum(市场部抖音日度数据表.净报名).label('net_signup'),
            func.sum(市场部抖音日度数据表.抖音实际收入).label('actual_income'),
        ).filter(
            市场部抖音日度数据表.日期 >= start,
            市场部抖音日度数据表.日期 <= end,
        ).group_by(市场部抖音日度数据表.校区).all()
        
        for row in douyin_data:
            campus = normalize_campus_name(row.校区)
            if campus not in campus_summary:
                campus_summary[campus] = {
                    'campus': campus,
                    'actual_consumption': 0,
                    'actual_consult_count': 0,
                    'visit_count': 0,
                    'actual_registration': 0,
                    'actual_income': 0,
                }
            campus_summary[campus]['actual_consumption'] += float(row.consumption or 0)
            campus_summary[campus]['actual_consult_count'] += int(row.consult_count or 0)
            campus_summary[campus]['visit_count'] += int(row.visit_count or 0)
            campus_summary[campus]['actual_registration'] += int(row.net_signup or 0)
            campus_summary[campus]['actual_income'] += float(row.actual_income or 0)
        
        # 2. 汇总快手数据
        kuaishou_data = db.query(
            市场部快手日度数据表.校区,
            func.sum(市场部快手日度数据表.快手花费).label('consumption'),
            func.sum(市场部快手日度数据表.快手咨询量).label('consult_count'),
            func.sum(市场部快手日度数据表.上门人数).label('visit_count'),
            func.sum(市场部快手日度数据表.净报名).label('net_signup'),
            func.sum(市场部快手日度数据表.快手实际收入).label('actual_income'),
        ).filter(
            市场部快手日度数据表.日期 >= start,
            市场部快手日度数据表.日期 <= end,
        ).group_by(市场部快手日度数据表.校区).all()
        
        for row in kuaishou_data:
            campus = normalize_campus_name(row.校区)
            if campus not in campus_summary:
                campus_summary[campus] = {
                    'campus': campus,
                    'actual_consumption': 0,
                    'actual_consult_count': 0,
                    'visit_count': 0,
                    'actual_registration': 0,
                    'actual_income': 0,
                }
            campus_summary[campus]['actual_consumption'] += float(row.consumption or 0)
            campus_summary[campus]['actual_consult_count'] += int(row.consult_count or 0)
            campus_summary[campus]['visit_count'] += int(row.visit_count or 0)
            campus_summary[campus]['actual_registration'] += int(row.net_signup or 0)
            campus_summary[campus]['actual_income'] += float(row.actual_income or 0)
        
        # 3. 汇总小红书数据
        xiaohongshu_data = db.query(
            市场部小红书日度数据表.校区,
            func.sum(市场部小红书日度数据表.小红书消费).label('consumption'),
            func.sum(市场部小红书日度数据表.小红书总量).label('consult_count'),
            func.sum(市场部小红书日度数据表.上门人数).label('visit_count'),
            func.sum(市场部小红书日度数据表.净报名).label('net_signup'),
            func.sum(市场部小红书日度数据表.小红书实际收入).label('actual_income'),
        ).filter(
            市场部小红书日度数据表.日期 >= start,
            市场部小红书日度数据表.日期 <= end,
        ).group_by(市场部小红书日度数据表.校区).all()
        
        for row in xiaohongshu_data:
            campus = normalize_campus_name(row.校区)
            if campus not in campus_summary:
                campus_summary[campus] = {
                    'campus': campus,
                    'actual_consumption': 0,
                    'actual_consult_count': 0,
                    'visit_count': 0,
                    'actual_registration': 0,
                    'actual_income': 0,
                }
            campus_summary[campus]['actual_consumption'] += float(row.consumption or 0)
            campus_summary[campus]['actual_consult_count'] += int(row.consult_count or 0)
            campus_summary[campus]['visit_count'] += int(row.visit_count or 0)
            campus_summary[campus]['actual_registration'] += int(row.net_signup or 0)
            campus_summary[campus]['actual_income'] += float(row.actual_income or 0)
        
        # 4. 汇总视频号数据
        wechat_data = db.query(
            市场部微信视频号日度数据表.校区,
            func.sum(市场部微信视频号日度数据表.微信视频号消费).label('consumption'),
            func.sum(市场部微信视频号日度数据表.微信视频号总量).label('consult_count'),
            func.sum(市场部微信视频号日度数据表.上门人数).label('visit_count'),
            func.sum(市场部微信视频号日度数据表.净报名).label('net_signup'),
            func.sum(市场部微信视频号日度数据表.微信视频号实际收入).label('actual_income'),
        ).filter(
            市场部微信视频号日度数据表.日期 >= start,
            市场部微信视频号日度数据表.日期 <= end,
        ).group_by(市场部微信视频号日度数据表.校区).all()
        
        for row in wechat_data:
            campus = normalize_campus_name(row.校区)
            if campus not in campus_summary:
                campus_summary[campus] = {
                    'campus': campus,
                    'actual_consumption': 0,
                    'actual_consult_count': 0,
                    'visit_count': 0,
                    'actual_registration': 0,
                    'actual_income': 0,
                }
            campus_summary[campus]['actual_consumption'] += float(row.consumption or 0)
            campus_summary[campus]['actual_consult_count'] += int(row.consult_count or 0)
            campus_summary[campus]['visit_count'] += int(row.visit_count or 0)
            campus_summary[campus]['actual_registration'] += int(row.net_signup or 0)
            campus_summary[campus]['actual_income'] += float(row.actual_income or 0)
        
        # 5. 汇总B站数据
        bilibili_data = db.query(
            市场部B站日度数据表.校区,
            func.sum(市场部B站日度数据表.B站花费).label('consumption'),
            func.sum(市场部B站日度数据表.B站咨询量).label('consult_count'),
            func.sum(市场部B站日度数据表.上门人数).label('visit_count'),
            func.sum(市场部B站日度数据表.净报名).label('net_signup'),
            func.sum(市场部B站日度数据表.B站实际收入).label('actual_income'),
        ).filter(
            市场部B站日度数据表.日期 >= start,
            市场部B站日度数据表.日期 <= end,
        ).group_by(市场部B站日度数据表.校区).all()
        
        for row in bilibili_data:
            campus = normalize_campus_name(row.校区)
            if campus not in campus_summary:
                campus_summary[campus] = {
                    'campus': campus,
                    'actual_consumption': 0,
                    'actual_consult_count': 0,
                    'visit_count': 0,
                    'actual_registration': 0,
                    'actual_income': 0,
                }
            campus_summary[campus]['actual_consumption'] += float(row.consumption or 0)
            campus_summary[campus]['actual_consult_count'] += int(row.consult_count or 0)
            campus_summary[campus]['visit_count'] += int(row.visit_count or 0)
            campus_summary[campus]['actual_registration'] += int(row.net_signup or 0)
            campus_summary[campus]['actual_income'] += float(row.actual_income or 0)
        
        # 计算总计
        total_summary = {
            'campus': '合计',
            'actual_consumption': 0,
            'actual_consult_count': 0,
            'visit_count': 0,
            'actual_registration': 0,
            'actual_income': 0,
        }
        
        for campus_data in campus_summary.values():
            total_summary['actual_consumption'] += campus_data['actual_consumption']
            total_summary['actual_consult_count'] += campus_data['actual_consult_count']
            total_summary['visit_count'] += campus_data['visit_count']
            total_summary['actual_registration'] += campus_data['actual_registration']
            total_summary['actual_income'] += campus_data['actual_income']
        
        # 返回结果：总计 + 各校区数据
        result = [total_summary] + list(campus_summary.values())
        
        return {
            'success': True,
            'data': result,
            'start_date': start_date,
            'end_date': end_date,
        }
        
    except Exception as e:
        return {
            'success': False,
            'error': str(e),
            'data': [],
        }


@router.get(
    '/newmedia-monthly-summary',
    summary='获取新媒体月度汇总数据（按月份汇总，用于01看板）',
)
def get_newmedia_monthly_summary(
    year: str = Query(..., description='年份，格式 YYYY'),
    campus: str = Query(..., description='校区名称'),
    db: Session = Depends(get_db),
):
    """
    汇总指定校区、指定年份各月份的新媒体数据
    用于01市场部新媒体核心数据综合数据看板
    
    返回字段（按月份汇总所有平台）：
    - month: 月份（1-12）
    - actual_income: 实际收入
    - refund_count: 退费数
    - gross_enrollment: 毛报总数
    - net_enrollment: 净报名
    - order_count: 订座数
    - visit_count: 上门人数
    - actual_consult_volume: 实际咨询量
    - actual_cost: 实际消费
    """
    try:
        year_int = int(year)
        
        # 月度汇总数据
        monthly_data = {}
        for m in range(1, 13):
            monthly_data[m] = {
                'month': m,
                'actual_income': 0.0,
                'refund_count': 0,
                'gross_enrollment': 0,
                'net_enrollment': 0,
                'order_count': 0,
                'visit_count': 0,
                'actual_consult_volume': 0,
                'actual_cost': 0.0,
            }
        
        # 1. 汇总抖音数据
        douyin_data = db.query(
            func.extract('month', 市场部抖音日度数据表.日期).label('month'),
            func.sum(市场部抖音日度数据表.抖音实际收入).label('income'),
            func.sum(市场部抖音日度数据表.退费数).label('refund'),
            func.sum(市场部抖音日度数据表.毛报总数).label('gross'),
            func.sum(市场部抖音日度数据表.净报名).label('net'),
            func.sum(市场部抖音日度数据表.订座数).label('order_count'),
            func.sum(市场部抖音日度数据表.上门人数).label('visit'),
            func.sum(市场部抖音日度数据表.抖音咨询量).label('consult'),
            func.sum(市场部抖音日度数据表.抖音花费).label('cost'),
        ).filter(
            市场部抖音日度数据表.校区 == campus,
            func.extract('year', 市场部抖音日度数据表.日期) == year_int,
        ).group_by(func.extract('month', 市场部抖音日度数据表.日期)).all()
        
        for row in douyin_data:
            m = int(row.month)
            if m in monthly_data:
                monthly_data[m]['actual_income'] += float(row.income or 0)
                monthly_data[m]['refund_count'] += int(row.refund or 0)
                monthly_data[m]['gross_enrollment'] += int(row.gross or 0)
                monthly_data[m]['net_enrollment'] += int(row.net or 0)
                monthly_data[m]['order_count'] += int(row.order_count or 0)
                monthly_data[m]['visit_count'] += int(row.visit or 0)
                monthly_data[m]['actual_consult_volume'] += int(row.consult or 0)
                monthly_data[m]['actual_cost'] += float(row.cost or 0)
        
        # 2. 汇总快手数据
        kuaishou_data = db.query(
            func.extract('month', 市场部快手日度数据表.日期).label('month'),
            func.sum(市场部快手日度数据表.快手实际收入).label('income'),
            func.sum(市场部快手日度数据表.退费数).label('refund'),
            func.sum(市场部快手日度数据表.毛报总数).label('gross'),
            func.sum(市场部快手日度数据表.净报名).label('net'),
            func.sum(市场部快手日度数据表.订座数).label('order_count'),
            func.sum(市场部快手日度数据表.上门人数).label('visit'),
            func.sum(市场部快手日度数据表.快手咨询量).label('consult'),
            func.sum(市场部快手日度数据表.快手花费).label('cost'),
        ).filter(
            市场部快手日度数据表.校区 == campus,
            func.extract('year', 市场部快手日度数据表.日期) == year_int,
        ).group_by(func.extract('month', 市场部快手日度数据表.日期)).all()
        
        for row in kuaishou_data:
            m = int(row.month)
            if m in monthly_data:
                monthly_data[m]['actual_income'] += float(row.income or 0)
                monthly_data[m]['refund_count'] += int(row.refund or 0)
                monthly_data[m]['gross_enrollment'] += int(row.gross or 0)
                monthly_data[m]['net_enrollment'] += int(row.net or 0)
                monthly_data[m]['order_count'] += int(row.order_count or 0)
                monthly_data[m]['visit_count'] += int(row.visit or 0)
                monthly_data[m]['actual_consult_volume'] += int(row.consult or 0)
                monthly_data[m]['actual_cost'] += float(row.cost or 0)
        
        # 3. 汇总小红书数据
        xiaohongshu_data = db.query(
            func.extract('month', 市场部小红书日度数据表.日期).label('month'),
            func.sum(市场部小红书日度数据表.小红书实际收入).label('income'),
            func.sum(市场部小红书日度数据表.退费数).label('refund'),
            func.sum(市场部小红书日度数据表.毛报总数).label('gross'),
            func.sum(市场部小红书日度数据表.净报名).label('net'),
            func.sum(市场部小红书日度数据表.订座数).label('order_count'),
            func.sum(市场部小红书日度数据表.上门人数).label('visit'),
            func.sum(市场部小红书日度数据表.小红书总量).label('consult'),
            func.sum(市场部小红书日度数据表.小红书消费).label('cost'),
        ).filter(
            市场部小红书日度数据表.校区 == campus,
            func.extract('year', 市场部小红书日度数据表.日期) == year_int,
        ).group_by(func.extract('month', 市场部小红书日度数据表.日期)).all()
        
        for row in xiaohongshu_data:
            m = int(row.month)
            if m in monthly_data:
                monthly_data[m]['actual_income'] += float(row.income or 0)
                monthly_data[m]['refund_count'] += int(row.refund or 0)
                monthly_data[m]['gross_enrollment'] += int(row.gross or 0)
                monthly_data[m]['net_enrollment'] += int(row.net or 0)
                monthly_data[m]['order_count'] += int(row.order_count or 0)
                monthly_data[m]['visit_count'] += int(row.visit or 0)
                monthly_data[m]['actual_consult_volume'] += int(row.consult or 0)
                monthly_data[m]['actual_cost'] += float(row.cost or 0)
        
        # 4. 汇总视频号数据
        wechat_data = db.query(
            func.extract('month', 市场部微信视频号日度数据表.日期).label('month'),
            func.sum(市场部微信视频号日度数据表.微信视频号实际收入).label('income'),
            func.sum(市场部微信视频号日度数据表.退费数).label('refund'),
            func.sum(市场部微信视频号日度数据表.毛报总数).label('gross'),
            func.sum(市场部微信视频号日度数据表.净报名).label('net'),
            func.sum(市场部微信视频号日度数据表.订座数).label('order_count'),
            func.sum(市场部微信视频号日度数据表.上门人数).label('visit'),
            func.sum(市场部微信视频号日度数据表.微信视频号总量).label('consult'),
            func.sum(市场部微信视频号日度数据表.微信视频号消费).label('cost'),
        ).filter(
            市场部微信视频号日度数据表.校区 == campus,
            func.extract('year', 市场部微信视频号日度数据表.日期) == year_int,
        ).group_by(func.extract('month', 市场部微信视频号日度数据表.日期)).all()
        
        for row in wechat_data:
            m = int(row.month)
            if m in monthly_data:
                monthly_data[m]['actual_income'] += float(row.income or 0)
                monthly_data[m]['refund_count'] += int(row.refund or 0)
                monthly_data[m]['gross_enrollment'] += int(row.gross or 0)
                monthly_data[m]['net_enrollment'] += int(row.net or 0)
                monthly_data[m]['order_count'] += int(row.order_count or 0)
                monthly_data[m]['visit_count'] += int(row.visit or 0)
                monthly_data[m]['actual_consult_volume'] += int(row.consult or 0)
                monthly_data[m]['actual_cost'] += float(row.cost or 0)
        
        # 5. 汇总B站数据
        bilibili_data = db.query(
            func.extract('month', 市场部B站日度数据表.日期).label('month'),
            func.sum(市场部B站日度数据表.B站实际收入).label('income'),
            func.sum(市场部B站日度数据表.退费数).label('refund'),
            func.sum(市场部B站日度数据表.毛报总数).label('gross'),
            func.sum(市场部B站日度数据表.净报名).label('net'),
            func.sum(市场部B站日度数据表.订座数).label('order_count'),
            func.sum(市场部B站日度数据表.上门人数).label('visit'),
            func.sum(市场部B站日度数据表.B站咨询量).label('consult'),
            func.sum(市场部B站日度数据表.B站花费).label('cost'),
        ).filter(
            市场部B站日度数据表.校区 == campus,
            func.extract('year', 市场部B站日度数据表.日期) == year_int,
        ).group_by(func.extract('month', 市场部B站日度数据表.日期)).all()
        
        for row in bilibili_data:
            m = int(row.month)
            if m in monthly_data:
                monthly_data[m]['actual_income'] += float(row.income or 0)
                monthly_data[m]['refund_count'] += int(row.refund or 0)
                monthly_data[m]['gross_enrollment'] += int(row.gross or 0)
                monthly_data[m]['net_enrollment'] += int(row.net or 0)
                monthly_data[m]['order_count'] += int(row.order_count or 0)
                monthly_data[m]['visit_count'] += int(row.visit or 0)
                monthly_data[m]['actual_consult_volume'] += int(row.consult or 0)
                monthly_data[m]['actual_cost'] += float(row.cost or 0)
        
        return {
            'success': True,
            'data': list(monthly_data.values()),
            'year': year,
            'campus': campus,
        }
        
    except Exception as e:
        return {
            'success': False,
            'error': str(e),
            'data': [],
        }


@router.get(
    '/newmedia-monthly-platform-summary',
    summary='获取新媒体月度平台分组数据（按月份和平台分组，用于02看板）',
)
def get_newmedia_monthly_platform_summary(
    year: str = Query(..., description='年份，格式 YYYY'),
    campus: str = Query(..., description='校区名称'),
    db: Session = Depends(get_db),
):
    """
    汇总指定校区、指定年份各月份、各平台的新媒体数据
    用于02市场部新媒体数据看板（按平台分解）
    
    返回字段：
    - month: 月份（1-12）
    - platform: 平台名称（抖音/快手/B站/小红书/微信视频号）
    - actual_income: 实际收入
    - refund_count: 退费数
    - gross_enrollment: 毛报总数
    - net_enrollment: 净报名
    - order_count: 订座数
    - visit_count: 上门人数
    - actual_consult_volume: 实际咨询量
    - actual_cost: 实际消费
    """
    try:
        year_int = int(year)
        
        # 平台列表
        platforms = ['抖音', '快手', 'B站', '小红书', '微信视频号']
        
        # 月度平台汇总数据
        result_data = []
        
        for m in range(1, 13):
            # 抖音数据
            douyin_row = db.query(
                func.sum(市场部抖音日度数据表.抖音实际收入).label('income'),
                func.sum(市场部抖音日度数据表.退费数).label('refund'),
                func.sum(市场部抖音日度数据表.毛报总数).label('gross'),
                func.sum(市场部抖音日度数据表.净报名).label('net'),
                func.sum(市场部抖音日度数据表.订座数).label('order_count'),
                func.sum(市场部抖音日度数据表.上门人数).label('visit'),
                func.sum(市场部抖音日度数据表.抖音咨询量).label('consult'),
                func.sum(市场部抖音日度数据表.抖音花费).label('cost'),
            ).filter(
                市场部抖音日度数据表.校区 == campus,
                func.extract('year', 市场部抖音日度数据表.日期) == year_int,
                func.extract('month', 市场部抖音日度数据表.日期) == m,
            ).first()
            
            result_data.append({
                'month': m,
                'platform': '抖音',
                'actual_income': float(douyin_row.income or 0) if douyin_row else 0,
                'refund_count': int(douyin_row.refund or 0) if douyin_row else 0,
                'gross_enrollment': int(douyin_row.gross or 0) if douyin_row else 0,
                'net_enrollment': int(douyin_row.net or 0) if douyin_row else 0,
                'order_count': int(douyin_row.order_count or 0) if douyin_row else 0,
                'visit_count': int(douyin_row.visit or 0) if douyin_row else 0,
                'actual_consult_volume': int(douyin_row.consult or 0) if douyin_row else 0,
                'actual_cost': float(douyin_row.cost or 0) if douyin_row else 0,
            })
            
            # 快手数据
            kuaishou_row = db.query(
                func.sum(市场部快手日度数据表.快手实际收入).label('income'),
                func.sum(市场部快手日度数据表.退费数).label('refund'),
                func.sum(市场部快手日度数据表.毛报总数).label('gross'),
                func.sum(市场部快手日度数据表.净报名).label('net'),
                func.sum(市场部快手日度数据表.订座数).label('order_count'),
                func.sum(市场部快手日度数据表.上门人数).label('visit'),
                func.sum(市场部快手日度数据表.快手咨询量).label('consult'),
                func.sum(市场部快手日度数据表.快手花费).label('cost'),
            ).filter(
                市场部快手日度数据表.校区 == campus,
                func.extract('year', 市场部快手日度数据表.日期) == year_int,
                func.extract('month', 市场部快手日度数据表.日期) == m,
            ).first()
            
            result_data.append({
                'month': m,
                'platform': '快手',
                'actual_income': float(kuaishou_row.income or 0) if kuaishou_row else 0,
                'refund_count': int(kuaishou_row.refund or 0) if kuaishou_row else 0,
                'gross_enrollment': int(kuaishou_row.gross or 0) if kuaishou_row else 0,
                'net_enrollment': int(kuaishou_row.net or 0) if kuaishou_row else 0,
                'order_count': int(kuaishou_row.order_count or 0) if kuaishou_row else 0,
                'visit_count': int(kuaishou_row.visit or 0) if kuaishou_row else 0,
                'actual_consult_volume': int(kuaishou_row.consult or 0) if kuaishou_row else 0,
                'actual_cost': float(kuaishou_row.cost or 0) if kuaishou_row else 0,
            })
            
            # B站数据
            bilibili_row = db.query(
                func.sum(市场部B站日度数据表.B站实际收入).label('income'),
                func.sum(市场部B站日度数据表.退费数).label('refund'),
                func.sum(市场部B站日度数据表.毛报总数).label('gross'),
                func.sum(市场部B站日度数据表.净报名).label('net'),
                func.sum(市场部B站日度数据表.订座数).label('order_count'),
                func.sum(市场部B站日度数据表.上门人数).label('visit'),
                func.sum(市场部B站日度数据表.B站咨询量).label('consult'),
                func.sum(市场部B站日度数据表.B站花费).label('cost'),
            ).filter(
                市场部B站日度数据表.校区 == campus,
                func.extract('year', 市场部B站日度数据表.日期) == year_int,
                func.extract('month', 市场部B站日度数据表.日期) == m,
            ).first()
            
            result_data.append({
                'month': m,
                'platform': 'B站',
                'actual_income': float(bilibili_row.income or 0) if bilibili_row else 0,
                'refund_count': int(bilibili_row.refund or 0) if bilibili_row else 0,
                'gross_enrollment': int(bilibili_row.gross or 0) if bilibili_row else 0,
                'net_enrollment': int(bilibili_row.net or 0) if bilibili_row else 0,
                'order_count': int(bilibili_row.order_count or 0) if bilibili_row else 0,
                'visit_count': int(bilibili_row.visit or 0) if bilibili_row else 0,
                'actual_consult_volume': int(bilibili_row.consult or 0) if bilibili_row else 0,
                'actual_cost': float(bilibili_row.cost or 0) if bilibili_row else 0,
            })
            
            # 小红书数据
            xiaohongshu_row = db.query(
                func.sum(市场部小红书日度数据表.小红书实际收入).label('income'),
                func.sum(市场部小红书日度数据表.退费数).label('refund'),
                func.sum(市场部小红书日度数据表.毛报总数).label('gross'),
                func.sum(市场部小红书日度数据表.净报名).label('net'),
                func.sum(市场部小红书日度数据表.订座数).label('order_count'),
                func.sum(市场部小红书日度数据表.上门人数).label('visit'),
                func.sum(市场部小红书日度数据表.小红书总量).label('consult'),
                func.sum(市场部小红书日度数据表.小红书消费).label('cost'),
            ).filter(
                市场部小红书日度数据表.校区 == campus,
                func.extract('year', 市场部小红书日度数据表.日期) == year_int,
                func.extract('month', 市场部小红书日度数据表.日期) == m,
            ).first()
            
            result_data.append({
                'month': m,
                'platform': '小红书',
                'actual_income': float(xiaohongshu_row.income or 0) if xiaohongshu_row else 0,
                'refund_count': int(xiaohongshu_row.refund or 0) if xiaohongshu_row else 0,
                'gross_enrollment': int(xiaohongshu_row.gross or 0) if xiaohongshu_row else 0,
                'net_enrollment': int(xiaohongshu_row.net or 0) if xiaohongshu_row else 0,
                'order_count': int(xiaohongshu_row.order_count or 0) if xiaohongshu_row else 0,
                'visit_count': int(xiaohongshu_row.visit or 0) if xiaohongshu_row else 0,
                'actual_consult_volume': int(xiaohongshu_row.consult or 0) if xiaohongshu_row else 0,
                'actual_cost': float(xiaohongshu_row.cost or 0) if xiaohongshu_row else 0,
            })
            
            # 微信视频号数据
            wechat_row = db.query(
                func.sum(市场部微信视频号日度数据表.微信视频号实际收入).label('income'),
                func.sum(市场部微信视频号日度数据表.退费数).label('refund'),
                func.sum(市场部微信视频号日度数据表.毛报总数).label('gross'),
                func.sum(市场部微信视频号日度数据表.净报名).label('net'),
                func.sum(市场部微信视频号日度数据表.订座数).label('order_count'),
                func.sum(市场部微信视频号日度数据表.上门人数).label('visit'),
                func.sum(市场部微信视频号日度数据表.微信视频号总量).label('consult'),
                func.sum(市场部微信视频号日度数据表.微信视频号消费).label('cost'),
            ).filter(
                市场部微信视频号日度数据表.校区 == campus,
                func.extract('year', 市场部微信视频号日度数据表.日期) == year_int,
                func.extract('month', 市场部微信视频号日度数据表.日期) == m,
            ).first()
            
            result_data.append({
                'month': m,
                'platform': '微信视频号',
                'actual_income': float(wechat_row.income or 0) if wechat_row else 0,
                'refund_count': int(wechat_row.refund or 0) if wechat_row else 0,
                'gross_enrollment': int(wechat_row.gross or 0) if wechat_row else 0,
                'net_enrollment': int(wechat_row.net or 0) if wechat_row else 0,
                'order_count': int(wechat_row.order_count or 0) if wechat_row else 0,
                'visit_count': int(wechat_row.visit or 0) if wechat_row else 0,
                'actual_consult_volume': int(wechat_row.consult or 0) if wechat_row else 0,
                'actual_cost': float(wechat_row.cost or 0) if wechat_row else 0,
            })
        
        return {
            'success': True,
            'data': result_data,
            'year': year,
            'campus': campus,
        }
        
    except Exception as e:
        return {
            'success': False,
            'error': str(e),
            'data': [],
        }
