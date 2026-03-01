from fastapi import APIRouter, Depends, Query, Body, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func, extract
from datetime import datetime, timedelta
from decimal import Decimal
import calendar

from app.core.database import get_db
from app.models.market import 市场部SEM百度推广日度数据表, 市场部SEM其他平台日度数据表
from app.models.market.network_plan import MarketNetworkPlan

router = APIRouter()


@router.get(
    '/sem-daily/baidu',
    summary='获取百度推广日度数据列表',
)
def get_baidu_daily_data(
    campus: str = Query(..., description='校区名称'),
    month: str = Query(..., description='月份(YYYY-MM格式)'),
    db: Session = Depends(get_db),
):
    """
    获取指定校区、月份的百度推广日度数据列表
    """
    try:
        # 解析月份
        year, month_num = map(int, month.split('-'))
        start_date = datetime(year, month_num, 1).date()
        
        # 计算月末日期
        last_day = calendar.monthrange(year, month_num)[1]
        end_date = datetime(year, month_num, last_day).date()
        
        # 查询数据
        items = db.query(市场部SEM百度推广日度数据表).filter(
            市场部SEM百度推广日度数据表.校区 == campus,
            市场部SEM百度推广日度数据表.日期 >= start_date,
            市场部SEM百度推广日度数据表.日期 <= end_date
        ).order_by(市场部SEM百度推广日度数据表.日期).all()
        
        return {
            'success': True,
            'items': [item.to_dict() for item in items]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f'查询失败: {str(e)}')


@router.post(
    '/sem-daily/baidu/bulk-save',
    summary='批量保存百度推广日度数据',
)
def bulk_save_baidu_daily_data(
    data: dict = Body(...),
    db: Session = Depends(get_db),
):
    """
    批量保存百度推广日度数据
    
    请求体格式:
    {
        "campus": "校区名称",
        "month": "YYYY-MM",
        "rows": [
            {
                "date": "YYYY-MM-DD",
                "baidu_income": 0,
                "refund_count": 0,
                "net_signup": 0,
                "gross_total": 0,
                "order_count": 0,
                "visit_count": 0,
                "baidu_consult_count": 0,
                "baidu_consumption": 0,
                "baidu_form": 0,
                "center_come_in": 0,
                "baidu_chat_out": 0,
                "total_consult_count": 0,
                "valid_consult_count": 0,
                "baidu_total_dialogue": 0,
                "valid_dialogue": 0,
                "impression_count": 0,
                "click_count": 0,
                "consumption": 0
            }
        ]
    }
    """
    try:
        campus = data.get('campus')
        month = data.get('month')
        rows = data.get('rows', [])
        
        if not campus or not month:
            raise HTTPException(status_code=400, detail='缺少必要参数: campus, month')
        
        saved_count = 0
        saved_items = []
        
        for row in rows:
            date_str = row.get('date')
            if not date_str:
                continue
            
            # 解析日期
            row_date = datetime.strptime(date_str, '%Y-%m-%d').date()
            
            # 查找或创建记录
            existing = db.query(市场部SEM百度推广日度数据表).filter(
                市场部SEM百度推广日度数据表.校区 == campus,
                市场部SEM百度推广日度数据表.日期 == row_date
            ).first()
            
            if existing:
                # 更新现有记录
                existing.百度收入 = Decimal(str(row.get('baidu_income', 0)))
                existing.退费数 = int(row.get('refund_count', 0))
                existing.净报名 = int(row.get('net_signup', 0))
                existing.毛报数 = int(row.get('gross_total', 0))
                existing.订座数 = int(row.get('order_count', 0))
                existing.上门人数 = int(row.get('visit_count', 0))
                existing.百度咨询量 = int(row.get('baidu_consult_count', 0))
                existing.百度消费 = Decimal(str(row.get('baidu_consumption', 0)))
                existing.百度表单 = int(row.get('baidu_form', 0))
                existing.中心来电 = int(row.get('center_come_in', 0))
                existing.百度聊出 = int(row.get('baidu_chat_out', 0))
                existing.总咨询量 = int(row.get('total_consult_count', 0))
                existing.有效咨询量 = int(row.get('valid_consult_count', 0))
                existing.百度总对话 = int(row.get('baidu_total_dialogue', 0))
                existing.有效对话 = int(row.get('valid_dialogue', 0))
                existing.展现 = int(row.get('impression_count', 0))
                existing.点击 = int(row.get('click_count', 0))
                existing.消费 = Decimal(str(row.get('consumption', 0)))
                saved_items.append(existing)
            else:
                # 创建新记录
                new_item = 市场部SEM百度推广日度数据表(
                    校区=campus,
                    日期=row_date,
                    百度收入=Decimal(str(row.get('baidu_income', 0))),
                    退费数=int(row.get('refund_count', 0)),
                    净报名=int(row.get('net_signup', 0)),
                    毛报数=int(row.get('gross_total', 0)),
                    订座数=int(row.get('order_count', 0)),
                    上门人数=int(row.get('visit_count', 0)),
                    百度咨询量=int(row.get('baidu_consult_count', 0)),
                    百度消费=Decimal(str(row.get('baidu_consumption', 0))),
                    百度表单=int(row.get('baidu_form', 0)),
                    中心来电=int(row.get('center_come_in', 0)),
                    百度聊出=int(row.get('baidu_chat_out', 0)),
                    总咨询量=int(row.get('total_consult_count', 0)),
                    有效咨询量=int(row.get('valid_consult_count', 0)),
                    百度总对话=int(row.get('baidu_total_dialogue', 0)),
                    有效对话=int(row.get('valid_dialogue', 0)),
                    展现=int(row.get('impression_count', 0)),
                    点击=int(row.get('click_count', 0)),
                    消费=Decimal(str(row.get('consumption', 0)))
                )
                db.add(new_item)
                saved_items.append(new_item)
            
            saved_count += 1
        
        db.commit()
        
        # 刷新所有保存的项目以获取最新数据
        for item in saved_items:
            db.refresh(item)
        
        return {
            'success': True,
            'saved_count': saved_count,
            'items': [item.to_dict() for item in saved_items]
        }
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f'保存失败: {str(e)}')


@router.get(
    '/sem-daily/other',
    summary='获取其他平台日度数据列表',
)
def get_other_daily_data(
    campus: str = Query(..., description='校区名称'),
    month: str = Query(..., description='月份(YYYY-MM格式)'),
    db: Session = Depends(get_db),
):
    """
    获取指定校区、月份的其他平台日度数据列表
    """
    try:
        # 解析月份
        year, month_num = map(int, month.split('-'))
        start_date = datetime(year, month_num, 1).date()
        
        # 计算月末日期
        last_day = calendar.monthrange(year, month_num)[1]
        end_date = datetime(year, month_num, last_day).date()
        
        # 查询数据
        items = db.query(市场部SEM其他平台日度数据表).filter(
            市场部SEM其他平台日度数据表.校区 == campus,
            市场部SEM其他平台日度数据表.日期 >= start_date,
            市场部SEM其他平台日度数据表.日期 <= end_date
        ).order_by(市场部SEM其他平台日度数据表.日期).all()
        
        return {
            'success': True,
            'items': [item.to_dict() for item in items]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f'查询失败: {str(e)}')


@router.post(
    '/sem-daily/other/bulk-save',
    summary='批量保存其他平台日度数据',
)
def bulk_save_other_daily_data(
    data: dict = Body(...),
    db: Session = Depends(get_db),
):
    """
    批量保存其他平台日度数据
    
    请求体格式:
    {
        "campus": "校区名称",
        "month": "YYYY-MM",
        "rows": [
            {
                "date": "YYYY-MM-DD",
                "other_income": 0,
                "refund_count": 0,
                "net_signup": 0,
                "gross_total": 0,
                "order_count": 0,
                "visit_count": 0,
                "other_consult_count": 0,
                "other_consumption": 0,
                "campus_website_visit": 0,
                "geo": 0
            }
        ]
    }
    """
    try:
        campus = data.get('campus')
        month = data.get('month')
        rows = data.get('rows', [])
        
        if not campus or not month:
            raise HTTPException(status_code=400, detail='缺少必要参数: campus, month')
        
        saved_count = 0
        saved_items = []
        
        for row in rows:
            date_str = row.get('date')
            if not date_str:
                continue
            
            # 解析日期
            row_date = datetime.strptime(date_str, '%Y-%m-%d').date()
            
            # 查找或创建记录
            existing = db.query(市场部SEM其他平台日度数据表).filter(
                市场部SEM其他平台日度数据表.校区 == campus,
                市场部SEM其他平台日度数据表.日期 == row_date
            ).first()
            
            if existing:
                # 更新现有记录
                existing.其他收入 = Decimal(str(row.get('other_income', 0)))
                existing.退费数 = int(row.get('refund_count', 0))
                existing.净报名 = int(row.get('net_signup', 0))
                existing.毛报数 = int(row.get('gross_total', 0))
                existing.订座数 = int(row.get('order_count', 0))
                existing.上门人数 = int(row.get('visit_count', 0))
                existing.其他咨询量 = int(row.get('other_consult_count', 0))
                existing.其他消费 = Decimal(str(row.get('other_consumption', 0)))
                existing.校区网站直接访问 = int(row.get('campus_website_visit', 0))
                existing.GEO = int(row.get('geo', 0))
                saved_items.append(existing)
            else:
                # 创建新记录
                new_item = 市场部SEM其他平台日度数据表(
                    校区=campus,
                    日期=row_date,
                    其他收入=Decimal(str(row.get('other_income', 0))),
                    退费数=int(row.get('refund_count', 0)),
                    净报名=int(row.get('net_signup', 0)),
                    毛报数=int(row.get('gross_total', 0)),
                    订座数=int(row.get('order_count', 0)),
                    上门人数=int(row.get('visit_count', 0)),
                    其他咨询量=int(row.get('other_consult_count', 0)),
                    其他消费=Decimal(str(row.get('other_consumption', 0))),
                    校区网站直接访问=int(row.get('campus_website_visit', 0)),
                    GEO=int(row.get('geo', 0))
                )
                db.add(new_item)
                saved_items.append(new_item)
            
            saved_count += 1
        
        db.commit()
        
        # 刷新所有保存的项目以获取最新数据
        for item in saved_items:
            db.refresh(item)
        
        return {
            'success': True,
            'saved_count': saved_count,
            'items': [item.to_dict() for item in saved_items]
        }
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f'保存失败: {str(e)}')


@router.get(
    '/sem-daily/summary',
    summary='获取汇总数据（从百度推广和其他平台自动汇总）',
)
def get_summary_data(
    campus: str = Query(..., description='校区名称'),
    month: str = Query(..., description='月份(YYYY-MM格式)'),
    db: Session = Depends(get_db),
):
    """
    获取指定校区、月份的汇总数据
    汇总数据从百度推广和其他平台自动计算得出
    """
    try:
        # 解析月份
        year, month_num = map(int, month.split('-'))
        start_date = datetime(year, month_num, 1).date()
        
        # 计算月末日期
        last_day = calendar.monthrange(year, month_num)[1]
        end_date = datetime(year, month_num, last_day).date()
        
        # 查询百度推广数据
        baidu_items = db.query(市场部SEM百度推广日度数据表).filter(
            市场部SEM百度推广日度数据表.校区 == campus,
            市场部SEM百度推广日度数据表.日期 >= start_date,
            市场部SEM百度推广日度数据表.日期 <= end_date
        ).all()
        
        # 查询其他平台数据
        other_items = db.query(市场部SEM其他平台日度数据表).filter(
            市场部SEM其他平台日度数据表.校区 == campus,
            市场部SEM其他平台日度数据表.日期 >= start_date,
            市场部SEM其他平台日度数据表.日期 <= end_date
        ).all()
        
        # 构建日期到数据的映射
        baidu_map = {item.日期: item for item in baidu_items}
        other_map = {item.日期: item for item in other_items}
        
        # 生成汇总数据
        summary_items = []
        current_date = start_date
        while current_date <= end_date:
            baidu_data = baidu_map.get(current_date)
            other_data = other_map.get(current_date)
            
            # 汇总计算
            sem_actual_income = 0
            refund_count = 0
            net_signup = 0
            gross_total = 0
            order_count = 0
            visit_count = 0
            actual_consult_count = 0
            sem_consumption = 0
            
            if baidu_data:
                sem_actual_income += float(baidu_data.百度收入) if baidu_data.百度收入 else 0
                refund_count += baidu_data.退费数
                net_signup += baidu_data.净报名
                gross_total += baidu_data.毛报数
                order_count += baidu_data.订座数
                visit_count += baidu_data.上门人数
                actual_consult_count += baidu_data.百度咨询量
                sem_consumption += float(baidu_data.百度消费) if baidu_data.百度消费 else 0
            
            if other_data:
                sem_actual_income += float(other_data.其他收入) if other_data.其他收入 else 0
                refund_count += other_data.退费数
                net_signup += other_data.净报名
                gross_total += other_data.毛报数
                order_count += other_data.订座数
                visit_count += other_data.上门人数
                actual_consult_count += other_data.其他咨询量
                sem_consumption += float(other_data.其他消费) if other_data.其他消费 else 0
            
            summary_items.append({
                'date': current_date.isoformat(),
                'sem_actual_income': sem_actual_income,
                'refund_count': refund_count,
                'net_signup': net_signup,
                'gross_total': gross_total,
                'order_count': order_count,
                'visit_count': visit_count,
                'actual_consult_count': actual_consult_count,
                'sem_consumption': sem_consumption,
            })
            
            # 移动到下一天
            current_date += timedelta(days=1)
        
        return {
            'success': True,
            'items': summary_items
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f'查询失败: {str(e)}')


@router.get(
    '/sem-daily/monthly-summary',
    summary='获取SEM月度成本汇总（用于咨询量成本计算）',
)
def get_monthly_cost_summary(
    campus: str = Query(..., description='校区名称'),
    year: int = Query(..., description='年份'),
    db: Session = Depends(get_db),
):
    """
    获取指定校区、年份的SEM月度成本汇总
    用于咨询部门计算费用投入 = 咨询量成本 × 咨询总量
    
    返回数据结构:
    {
        "success": true,
        "data": [
            {
                "month": 1,
                "sem_consumption": 10000,  # SEM消费（百度+其他）
                "consult_count": 100,      # SEM咨询量
                "consult_cost": 100        # 咨询量成本 = 消费/咨询量
            }
        ]
    }
    """
    try:
        start_date = datetime(year, 1, 1).date()
        end_date = datetime(year, 12, 31).date()
        
        # 查询百度推广数据
        baidu_items = db.query(市场部SEM百度推广日度数据表).filter(
            市场部SEM百度推广日度数据表.校区 == campus,
            市场部SEM百度推广日度数据表.日期 >= start_date,
            市场部SEM百度推广日度数据表.日期 <= end_date
        ).all()
        
        # 查询其他平台数据
        other_items = db.query(市场部SEM其他平台日度数据表).filter(
            市场部SEM其他平台日度数据表.校区 == campus,
            市场部SEM其他平台日度数据表.日期 >= start_date,
            市场部SEM其他平台日度数据表.日期 <= end_date
        ).all()
        
        # 按月汇总
        monthly_data = {}
        for month in range(1, 13):
            monthly_data[month] = {
                'sem_consumption': 0,
                'consult_count': 0,
            }
        
        # 处理百度推广数据
        for item in baidu_items:
            month = item.日期.month
            monthly_data[month]['sem_consumption'] += float(item.百度消费) if item.百度消费 else 0
            monthly_data[month]['consult_count'] += item.百度咨询量 or 0
        
        # 处理其他平台数据
        for item in other_items:
            month = item.日期.month
            monthly_data[month]['sem_consumption'] += float(item.其他消费) if item.其他消费 else 0
            monthly_data[month]['consult_count'] += item.其他咨询量 or 0
        
        # 计算咨询量成本
        result_data = []
        for month in range(1, 13):
            data = monthly_data[month]
            consult_cost = 0
            if data['consult_count'] > 0:
                consult_cost = round(data['sem_consumption'] / data['consult_count'], 2)
            
            result_data.append({
                'month': month,
                'sem_consumption': round(data['sem_consumption'], 2),
                'consult_count': data['consult_count'],
                'consult_cost': consult_cost,
            })
        
        return {
            'success': True,
            'data': result_data,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f'查询失败: {str(e)}')


@router.get(
    '/sem-daily/yearly-summary',
    summary='获取年度SEM汇总数据（按月汇总，用于SEM推广看板）',
)
def get_yearly_summary_data(
    campus: str = Query(..., description='校区名称'),
    year: int = Query(..., description='年份'),
    db: Session = Depends(get_db),
):
    """
    获取指定校区、年份的年度汇总数据（按月汇总）
    用于填充SEM推广数据看板01和02
    
    返回数据结构:
    {
        "items": [
            {
                "month": 1,
                "plan": { ... },  # 计划数据（来自市场部年度网络计划表）
                "total": { ... },  # 总计（百度+校区网站+GEO）
                "baidu": { ... },  # 百度数据
                "campus_website": { ... },  # 校区网站数据
                "geo": { ... }  # GEO数据
            },
            ...
        ]
    }
    """
    try:
        start_date = datetime(year, 1, 1).date()
        end_date = datetime(year, 12, 31).date()
        
        # 查询市场部年度网络计划表数据（获取SEM计划数据）
        plan_items = db.query(MarketNetworkPlan).filter(
            MarketNetworkPlan.year == str(year),
            MarketNetworkPlan.campus == campus
        ).all()
        
        # 构建计划数据映射（按月份）
        plan_data = {}
        for month in range(1, 13):
            plan_data[month] = {
                'plan_income': 0,
                'plan_signup': 0,
                'plan_consult': 0,
                'plan_cost': 0,
            }
        
        for item in plan_items:
            month = item.month
            if month and 1 <= month <= 12:
                plan_data[month]['plan_income'] = float(item.sem_plan_income) if item.sem_plan_income else 0
                plan_data[month]['plan_signup'] = int(item.sem_plan_signup) if item.sem_plan_signup else 0
                plan_data[month]['plan_consult'] = int(item.sem_plan_consult) if item.sem_plan_consult else 0
                plan_data[month]['plan_cost'] = float(item.sem_plan_cost) if item.sem_plan_cost else 0
        
        # 查询百度推广数据
        baidu_items = db.query(市场部SEM百度推广日度数据表).filter(
            市场部SEM百度推广日度数据表.校区 == campus,
            市场部SEM百度推广日度数据表.日期 >= start_date,
            市场部SEM百度推广日度数据表.日期 <= end_date
        ).all()
        
        # 查询其他平台数据
        other_items = db.query(市场部SEM其他平台日度数据表).filter(
            市场部SEM其他平台日度数据表.校区 == campus,
            市场部SEM其他平台日度数据表.日期 >= start_date,
            市场部SEM其他平台日度数据表.日期 <= end_date
        ).all()
        
        # 按月份分组数据
        def empty_source_data():
            return {
                'actual_income': 0,
                'refund_count': 0,
                'net_signup': 0,
                'gross_total': 0,
                'order_count': 0,
                'visit_count': 0,
                'consult_count': 0,
                'consumption': 0,
            }
        
        monthly_data = {}
        for month in range(1, 13):
            monthly_data[month] = {
                'baidu': empty_source_data(),
                'campus_website': empty_source_data(),
                'geo': empty_source_data(),
            }
        
        # 处理百度推广数据
        for item in baidu_items:
            month = item.日期.month
            monthly_data[month]['baidu']['actual_income'] += float(item.百度收入) if item.百度收入 else 0
            monthly_data[month]['baidu']['refund_count'] += item.退费数 or 0
            monthly_data[month]['baidu']['net_signup'] += item.净报名 or 0
            monthly_data[month]['baidu']['gross_total'] += item.毛报数 or 0
            monthly_data[month]['baidu']['order_count'] += item.订座数 or 0
            monthly_data[month]['baidu']['visit_count'] += item.上门人数 or 0
            monthly_data[month]['baidu']['consult_count'] += item.百度咨询量 or 0
            monthly_data[month]['baidu']['consumption'] += float(item.百度消费) if item.百度消费 else 0
        
        # 处理其他平台数据（校区网站和GEO）
        for item in other_items:
            month = item.日期.month
            
            # 校区网站直接访问数据
            campus_website_count = item.校区网站直接访问 or 0
            geo_count = item.GEO or 0
            total_other = item.其他咨询量 or 0
            
            # 按比例分配其他平台的数据到校区网站和GEO（除了消费）
            if campus_website_count + geo_count > 0:
                cw_ratio = campus_website_count / (campus_website_count + geo_count)
                geo_ratio = geo_count / (campus_website_count + geo_count)
            else:
                cw_ratio = 0.5
                geo_ratio = 0.5
            
            # 校区网站（消费始终为0）
            monthly_data[month]['campus_website']['actual_income'] += float(item.其他收入) * cw_ratio if item.其他收入 else 0
            monthly_data[month]['campus_website']['refund_count'] += int((item.退费数 or 0) * cw_ratio)
            monthly_data[month]['campus_website']['net_signup'] += int((item.净报名 or 0) * cw_ratio)
            monthly_data[month]['campus_website']['gross_total'] += int((item.毛报数 or 0) * cw_ratio)
            monthly_data[month]['campus_website']['order_count'] += int((item.订座数 or 0) * cw_ratio)
            monthly_data[month]['campus_website']['visit_count'] += int((item.上门人数 or 0) * cw_ratio)
            monthly_data[month]['campus_website']['consult_count'] += campus_website_count
            # 校区网站消费始终为0
            monthly_data[month]['campus_website']['consumption'] += 0
            
            # GEO（所有其他消费都分配给GEO）
            monthly_data[month]['geo']['actual_income'] += float(item.其他收入) * geo_ratio if item.其他收入 else 0
            monthly_data[month]['geo']['refund_count'] += int((item.退费数 or 0) * geo_ratio)
            monthly_data[month]['geo']['net_signup'] += int((item.净报名 or 0) * geo_ratio)
            monthly_data[month]['geo']['gross_total'] += int((item.毛报数 or 0) * geo_ratio)
            monthly_data[month]['geo']['order_count'] += int((item.订座数 or 0) * geo_ratio)
            monthly_data[month]['geo']['visit_count'] += int((item.上门人数 or 0) * geo_ratio)
            monthly_data[month]['geo']['consult_count'] += geo_count
            # GEO获得所有其他消费
            monthly_data[month]['geo']['consumption'] += float(item.其他消费) if item.其他消费 else 0
        
        # 构建返回结果
        result_items = []
        for month in range(1, 13):
            data = monthly_data[month]
            
            # 计算总计
            total = empty_source_data()
            for source in ['baidu', 'campus_website', 'geo']:
                for key in total.keys():
                    total[key] += data[source][key]
            
            result_items.append({
                'month': month,
                'plan': plan_data[month],  # 计划数据来自市场部年度网络计划表
                'total': total,
                'baidu': data['baidu'],
                'campus_website': data['campus_website'],
                'geo': data['geo'],
            })
        
        return {
            'success': True,
            'items': result_items,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f'查询失败: {str(e)}')


