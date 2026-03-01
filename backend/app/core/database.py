"""
数据库连接和会话管理
"""

from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from typing import Generator, Optional
import os
import sys
import threading

# 获取运行模式
_app_env = os.environ.get('APP_ENV', '')
_is_test_mode = _app_env == 'test'

# psycopg3 默认使用 UTF-8 编码
print(f"[database] 运行模式: {'test' if _is_test_mode else 'normal'}")
print("[database] 使用 psycopg3 驱动，UTF-8 编码")

from .config import settings, get_campus_config
from ..models import AccountBase, 企业文化宣讲计划表, 企业文化考试计划表, 教员功能分析总表, 教员功能分析子表, 学员满意度汇总表, 教员功能分析上级听课表, 教员功能分析学员违纪表, 口碑报名明细表, 校区口碑招生个人目标与结果汇总表, 校区学术部口碑招生汇总表, 校区学术部口碑招生目标与结果汇总表, 校区后端新生维稳个人按月汇总表, 校区后端新生维稳个人汇总表, 校区后端新生维稳月度汇总表, 班级就业明细表, 校区后端教员就业汇总表, 班级就业总结表, 校区学术部员工功能分析表, 校区学术部培训计划与成绩汇总表, 校区学术部入职离职汇总表, 校区学术部师资配比表, 校区学术部题库编写汇总表, 校区学术部课件编写汇总表, 学术部岗位分析报告汇总表, 企业调研汇总表, 管理中心学术经理功能评价表, 校区学术部教员业绩奖惩表  # 导入模型用于种子数据
from ..models.network_survey_summary import 网络调查汇总表  # 网络调查汇总表模型
from ..models.user import User, UserRole, UserStatus  # 导入用户模型
# 市场/就业模块暂不启用，避免多库和多基类混入
# from ..models.partner import 合作方联系方式表  # 导入合作方模型
from ..core.security import security_manager
from datetime import date, datetime
from decimal import Decimal


def safe_error_str(e: Exception) -> str:
    """安全地将异常转换为字符串"""
    try:
        return str(e)
    except (UnicodeDecodeError, UnicodeEncodeError):
        pass
    
    try:
        if hasattr(e, 'args') and e.args:
            parts = []
            for arg in e.args:
                if isinstance(arg, bytes):
                    parts.append(arg.decode('utf-8', errors='replace'))
                elif isinstance(arg, str):
                    parts.append(arg)
                else:
                    try:
                        parts.append(str(arg))
                    except:
                        parts.append(repr(arg))
            return '; '.join(parts)
    except Exception:
        pass
    
    try:
        return repr(e)
    except Exception:
        pass
    
    return f"<{type(e).__name__}: cannot convert to string>"


# 为 teaching_quality schema 创建独立的基类
# 直接在 database.py 中定义，避免循环导入
TQBase = declarative_base()

# psycopg3 原生支持 UTF-8 编码，所有平台统一使用 UTF-8
# 只需要设置 search_path
_db_connect_args = {
    'options': '-c search_path=market,teaching_quality,academic,public'
}

# 创建数据库引擎（单库 qmjy，表落 academic schema）
engine = create_engine(
    settings.DATABASE_URL,
    pool_size=settings.DB_POOL_SIZE,
    max_overflow=settings.DB_MAX_OVERFLOW,
    pool_recycle=settings.DB_POOL_RECYCLE,
    pool_timeout=getattr(settings, 'DB_POOL_TIMEOUT', 30),  # 获取连接超时
    echo=settings.DEBUG,  # 开发环境下打印SQL语句
    pool_pre_ping=True,  # 连接池预检查
    connect_args=_db_connect_args
)

# 创建会话工厂
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

from app.logs.sqlalchemy import register_audit_listeners

register_audit_listeners()

# 使用模型中的基类
# Base = declarative_base()  # 已在models中定义

# Alembic 迁移已废弃，所有表结构通过 SQLAlchemy create_all 一次性创建


def ensure_market_schema_column_types() -> bool:
    """
    确保 market schema 下的表列类型正确
    
    SQLAlchemy create_all 不会修改已存在列的类型，
    所以需要此函数来同步已存在表的列类型。
    """
    from sqlalchemy import text as sql_text
    
    column_type_updates = [
        # (schema, table, column, target_type, using_clause)
        ('market', '市场部剪辑周度汇报表', 'audience_type_count', 'DOUBLE PRECISION', 'audience_type_count::float'),
    ]
    
    try:
        with engine.begin() as conn:
            for schema, table, column, target_type, using in column_type_updates:
                # 先检查列当前类型
                check_sql = sql_text(f"""
                    SELECT data_type 
                    FROM information_schema.columns 
                    WHERE table_schema = :schema 
                    AND table_name = :table 
                    AND column_name = :column
                """)
                result = conn.execute(check_sql, {'schema': schema, 'table': table, 'column': column})
                row = result.fetchone()
                
                if row:
                    current_type = row[0].upper()
                    # 如果类型不是目标类型，则修改
                    if target_type.upper() not in current_type:
                        alter_sql = sql_text(f"""
                            ALTER TABLE {schema}."{table}" 
                            ALTER COLUMN {column} TYPE {target_type} 
                            USING {using}
                        """)
                        conn.execute(alter_sql)
                        print(f"[成功] {schema}.{table}.{column} 列类型已更新为 {target_type}")
                    else:
                        print(f"[跳过] {schema}.{table}.{column} 列类型已是 {target_type}")
                else:
                    print(f"[跳过] {schema}.{table}.{column} 列不存在，将由 create_all 创建")
        return True
    except Exception as e:
        print(f"[警告] 同步 market schema 列类型失败: {safe_error_str(e)}")
        return False


def ensure_consult_schema_columns() -> bool:
    """
    确保 consult schema 下的表列完整
    
    SQLAlchemy create_all 不会为已存在的表添加新列，
    所以需要此函数来同步已存在表的新列。
    """
    from sqlalchemy import text as sql_text
    
    # 需要确保存在的列定义: (schema, table, column, column_type, default_value)
    columns_to_ensure = [
        # 咨询量明细表_v2 的新增列
        ('consult', '咨询量明细表_v2', '缴费金额', 'INTEGER', '0'),
        ('consult', '咨询量明细表_v2', '是否退费', 'INTEGER', '0'),
        ('consult', '咨询量明细表_v2', '退费原因', 'VARCHAR(200)', None),
        ('consult', '咨询量明细表_v2', '退费金额', 'INTEGER', '0'),
        ('consult', '咨询量明细表_v2', '是否已交接', 'INTEGER', '0'),
        ('consult', '咨询量明细表_v2', '交接时间', 'TIMESTAMP', None),
        ('consult', '咨询量明细表_v2', '交接人', 'VARCHAR(50)', None),
        ('consult', '咨询量明细表_v2', '分期备注', 'VARCHAR(200)', None),
        ('consult', '咨询量明细表_v2', '来源类别', 'VARCHAR(50)', None),
    ]
    
    try:
        with engine.begin() as conn:
            for schema, table, column, col_type, default_val in columns_to_ensure:
                # 检查表是否存在
                check_table_sql = sql_text("""
                    SELECT table_name 
                    FROM information_schema.tables 
                    WHERE table_schema = :schema 
                    AND table_name = :table
                """)
                table_result = conn.execute(check_table_sql, {'schema': schema, 'table': table})
                if not table_result.fetchone():
                    # 表不存在，跳过（将由 create_all 创建）
                    continue
                
                # 检查列是否存在
                check_col_sql = sql_text("""
                    SELECT column_name 
                    FROM information_schema.columns 
                    WHERE table_schema = :schema 
                    AND table_name = :table 
                    AND column_name = :column
                """)
                result = conn.execute(check_col_sql, {'schema': schema, 'table': table, 'column': column})
                
                if not result.fetchone():
                    # 列不存在，添加
                    if default_val is not None:
                        alter_sql = sql_text(f'''
                            ALTER TABLE {schema}."{table}" 
                            ADD COLUMN "{column}" {col_type} DEFAULT {default_val}
                        ''')
                    else:
                        alter_sql = sql_text(f'''
                            ALTER TABLE {schema}."{table}" 
                            ADD COLUMN "{column}" {col_type}
                        ''')
                    conn.execute(alter_sql)
                    print(f"[成功] 添加列 {schema}.{table}.{column} ({col_type})")
        return True
    except Exception as e:
        print(f"[警告] 同步 consult schema 列失败: {safe_error_str(e)}")
        return False


def init_db():
    """
    初始化数据库（单库 qmjy + 多 schema）
    删库后一次性创建所有表，无需增量同步
    """
    import time
    start_time = time.time()
    
    print("[DB] 开始数据库初始化...")

    # 1. 创建数据库和 schema
    try:
        create_database_if_not_exists()
        ensure_required_schemas()
    except Exception as e:
        print(f"[DB] 创建数据库/schema失败: {safe_error_str(e)}")
        return False

    # 1.1 确保权限相关表存在（避免登录时缺表导致事务中断）
    try:
        ensure_permission_tables()
    except Exception as e:
        print(f"[DB] 创建权限表失败: {safe_error_str(e)}")

    # 2. 创建 users 表并导入管理员
    try:
        AccountBase.metadata.create_all(bind=engine, tables=[User.__table__])
        session = SessionLocal()
        try:
            if session.query(User).filter(User.username == "admin").count() == 0:
                admin_password_hash = security_manager.get_password_hash("admin123")
                session.add(User(
                    username="admin",
                    password_hash=admin_password_hash,
                    real_name="系统管理员",
                    email="admin@example.com",
                    department="管理中心",
                    position="系统管理员",
                    campus="总部",
                    role=UserRole.ADMIN,
                    status=UserStatus.ACTIVE,
                    is_superuser=True,
                    gender="男"
                ))
                session.commit()
            total_users = session.query(User).count()
            if total_users <= 1:
                import_employees_from_json()
        finally:
            session.close()
    except Exception as e:
        print(f"[DB] 创建users表失败: {safe_error_str(e)}")
        return False

    # 3. 创建 academic/config 业务表（一次性创建所有 AccountBase 表）
    try:
        tables_to_create = [t for t in AccountBase.metadata.tables.values() if not t.name.startswith("v_")]
        if tables_to_create:
            AccountBase.metadata.create_all(bind=engine, tables=tables_to_create)
    except Exception as e:
        print(f"[DB] 创建academic/config表失败: {safe_error_str(e)}")
        return False

    # 4. 创建 teaching_quality 表（动态加载模块）
    try:
        import importlib.util
        from pathlib import Path
        
        teaching_quality_dir = Path(__file__).resolve().parents[1] / "teaching_quality"
        TQBase.metadata.clear()
        
        teaching_quality_modules = [
            ("TQactivity_plan_arrangement_db", "init_activity_plan_tables"),
            ("TQadult_exam_registration_roster_db", "init_adult_exam_registration_roster_tables"),
            ("TQadult_exam_to_register_roster_db", "init_adult_exam_to_register_roster_tables"),
            ("TQcampus_refund_detail_db", "init_refund_detail_tables"),
            ("TQcampus_dormitory_rent_payment_info_db", "init_dormitory_rent_payment_tables"),
            ("TQcampus_dormitory_statistics_summary_db", "init_campus_dormitory_statistics_summary_tables"),
            ("TQcampus_enrollment_statistics_db", "init_campus_enrollment_statistics_tables"),
            ("TQcampus_enterprise_contract_goal_db", "init_db_table"),
            ("TQcampus_female_dormitory_detail_db", "init_female_dormitory_detail_tables"),
            ("TQcampus_long_absence_detail_db", "init_long_absence_detail_tables"),
            ("TQcampus_long_leave_detail_db", "init_long_leave_detail_tables"),
            ("TQcampus_male_dormitory_detail_db", "init_male_dormitory_detail_tables"),
            ("TQcampus_manager_analysis_db", "init_campus_manager_analysis_tables"),
            ("TQcampus_monthly_class_promotion_goals_results_db", "init_monthly_class_promotion_tables"),
            ("TQcampus_monthly_new_stu_stability_detail_db", "init_monthly_new_stu_stability_detail_tables"),
            ("TQcampus_monthly_personal_dormitory_mgmt_db", "init_campus_monthly_personal_dorm_tables"),
            ("TQcampus_monthly_personal_new_stu_stability_db", "init_monthly_personal_new_stu_stability_tables"),
            ("TQcampus_monthly_personal_promotion_goals_results_db", "init_monthly_personal_promotion_tables"),
            ("TQcampus_monthly_personal_reputation_enrollment_goals_results_db", "init_monthly_personal_reputation_enrollment_tables"),
            ("TQcampus_monthly_personal_stu_movement_db", "init_monthly_personal_stu_movement_tables"),
            ("TQcampus_new_stu_arrears_detail_db", "init_new_stu_arrears_detail_tables"),
            ("TQcampus_other_situation_detail_db", "init_other_situation_detail_tables"),
            ("TQcampus_personal_dormitory_mgmt_summary_db", "init_personal_dormitory_mgmt_manual_tables"),
            ("TQcampus_personal_enrollment_statistics_db", "init_campus_personal_enrollment_statistics_tables"),
            ("TQcampus_personal_enterprise_contract_goals_results_db", "init_db_table"),
            ("TQcampus_personal_promotion_goals_results_db", "init_personal_promotion_tables"),
            ("TQcampus_personal_reputation_enrollment_goals_results_db", "init_campus_personal_reputation_enrollment_tables"),
            ("TQcampus_personal_stu_movement_db", "init_personal_stu_movement_tables"),
            ("TQcampus_promotion_plan_summary_db", "init_campus_promotion_plan_summary_tables"),
            ("TQcampus_reputation_enrollment_goals_results_db", "init_campus_reputation_enrollment_goals_results_tables"),
            ("TQcampus_stu_movement_summary_db", "init_campus_stu_movement_summary_tables"),
            ("TQcampus_suspension_detail_db", "init_suspension_detail_tables"),
            ("TQcampus_teacher_ratio_db", "init_teacher_ratio_tables"),
            ("TQcampus_training_plan_score_detail_db", "init_training_plan_score_tables"),
            ("TQcampus_training_plan_performance_db", "init_campus_training_plan_performance_tables"),
            ("TQcampus_training_plan_performance_mgnt_db", "init_training_plan_performance_mgnt_tables"),
            ("TQcampus_vacation_students_detail_db", "init_vacation_students_detail_tables"),
            ("TQclass_activity_plan_db", "init_class_activity_plan_tables"),
            ("TQclass_attendance_db", "init_class_attendance_tables"),
            ("TQclass_committee_meeting_status_db", "init_class_committee_meeting_status_tables"),
            ("TQclass_employment_period_plan_supervision_db", "init_class_employment_period_plan_supervision_tables"),
            ("TQclass_file_record_db", "init_class_file_tables"),
            ("TQclass_intensify_plan_supervision_db", "init_class_intensify_plan_supervision_tables"),
            ("TQclass_list_db", "init_class_list_tables"),
            ("TQclass_meeting_status_db", "init_class_meeting_status_tables"),
            ("TQclass_onboarding_plan_supervision_db", "init_class_onboarding_plan_supervision_tables"),
            ("TQclass_pressure_interview_score_db", "init_class_pressure_interview_score_tables"),
            ("TQclass_thousand_score_db", "init_thousand_score_tables"),
            ("TQcot_exam_score_db", "init_cot_exam_score_tables"),
            ("TQculture_exam_plan_db", "init_culture_exam_plan_tables"),
            ("TQculture_presentation_plan_db", "init_culture_presentation_plan_tables"),
            ("TQdaily_new_student_schedule_db", "init_daily_new_student_tables"),
            ("TQdormitory_self_check_monthly_db", "init_dormitory_self_check_tables"),
            ("TQemployee_function_analysis_db", "init_employee_function_tables"),
            ("TQemployee_interview_db", "init_employee_interview_tables"),
            ("TQevening_self_study_attendance_db", "init_evening_attendance_tables"),
            ("TQfee_reminder_db", "init_fee_reminder_tables"),
            ("TQgraduate_interview_record_db", "init_graduate_interview_tables"),
            ("TQhomeroom_daily_work_db", "init_homeroom_daily_work_tables"),
            ("TQhomeroom_enterprise_contract_db", "init_db_table"),
            ("TQhomeroom_teacher_standardization_db", "init_standardization_tables"),
            ("TQhomework_db", "init_homework_tables"),
            ("TQmajor_exam_score_db", "init_major_exam_score_tables"),
            ("TQmanager_kpi_plan_db", "init_manager_kpi_tables"),
            ("TQmeeting_record_db", "init_meeting_tables"),
            ("TQmgnt_employment_goals_results_manual_db", "init_manual_table"),
            ("TQopen_university_registration_roster_db", "init_open_university_registration_roster_tables"),
            ("TQopen_university_to_register_roster_db", "init_open_university_to_register_roster_tables"),
            ("TQother_higher_education_registration_roster_db", "init_other_higher_education_registration_roster_tables"),
            ("TQother_higher_education_to_register_roster_db", "init_other_higher_education_to_register_roster_tables"),
            ("TQother_secondary_registration_roster_db", "init_other_secondary_registration_roster_tables"),
            ("TQother_secondary_to_register_roster_db", "init_other_secondary_to_register_roster_tables"),
            ("TQparent_interview_record_db", "init_parent_interview_tables"),
            ("TQpromotion_interview_db", "init_promotion_interview_tables"),
            ("TQpromotion_plan_db", "init_promotion_plan_tables"),
            ("TQpromotion_virtual_class_db", "init_promotion_tables"),
            ("TQquality_training_db", "init_quality_training_tables"),
            ("TQreputation_keypoint_summary_db", "init_reputation_keypoint_tables"),
            ("TQreputation_keypoint_yearly_db", "init_reputation_keypoint_yearly_tables"),
            ("TQreputation_registration_detail_db", "init_reputation_registration_tables"),
            ("TQreputation_self_check_db", "init_reputation_self_check_tables"),
            ("TQsecondary_1year_registration_roster_db", "init_secondary_1year_registration_roster_tables"),
            ("TQsecondary_1year_to_register_roster_db", "init_secondary_1year_to_register_roster_tables"),
            ("TQsecondary_3year_registration_roster_db", "init_secondary_3year_registration_roster_tables"),
            ("TQsecondary_3year_to_register_roster_db", "init_secondary_3year_to_register_roster_tables"),
            ("TQself_study_signin_db", "init_self_study_signin_tables"),
            ("TQspeech_score_db", "init_speech_score_tables"),
            ("TQstudent_interview_record_db", "init_student_interview_tables"),
            ("TQteacher_kpi_plan_db", "init_teacher_kpi_tables"),
            ("TQgraduate_parent_interview_record_db", "init_graduate_parent_interview_tables"),
            ("TQother_interview_record_db", "init_other_interview_tables"),
            ("TQ_campus_recruitment_plan_summary_db", "init_db_table"),
            ("TQ_class_employment_info_db", "init_qt_class_employment_tables"),
            ("TQ_class_employment_summary_db", "init_qt_class_employment_summary_tables"),
            ("TQ_salary_estimate_db", "init_qt_salary_estimate_tables"),
        ]
        
        for module_name, init_func_name in teaching_quality_modules:
            module_path = teaching_quality_dir / f"{module_name}.py"
            if not module_path.exists():
                continue
            try:
                spec = importlib.util.spec_from_file_location(module_name, module_path)
                if spec and spec.loader:
                    module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(module)
                    init_func = getattr(module, init_func_name, None)
                    if init_func:
                        init_func()
            except Exception:
                pass  # 静默处理，表可能已存在
        
        # 创建 teaching_quality 视图
        for module_name, view_func_name in [
            ("TQcampus_monthly_new_stu_stability_summary_db", "ensure_monthly_new_stu_stability_view"),
            ("TQcampus_personal_new_stu_stability_summary_db", "ensure_personal_new_stu_stability_view"),
        ]:
            module_path = teaching_quality_dir / f"{module_name}.py"
            if module_path.exists():
                try:
                    spec = importlib.util.spec_from_file_location(module_name, module_path)
                    if spec and spec.loader:
                        module = importlib.util.module_from_spec(spec)
                        spec.loader.exec_module(module)
                        view_func = getattr(module, view_func_name, None)
                        if view_func:
                            view_func()
                except Exception:
                    pass
    except Exception as e:
        print(f"[DB] 创建teaching_quality表失败: {safe_error_str(e)}")

    # 5. 创建 market 表
    try:
        from app.models.market import (
            MarketBase,
            MarketAccountSentimentRegister,
            MarketMeetingRecord,
            MarketEmployeeInterviewRecord,
            MarketPartnerContact,
            MarketWeeklyTraining,
            MarketMonthlyTraining,
            MarketSummaryTraining,
            MarketNetworkPlan,
            市场部功能分析员工表,
            市场部中层功能分析表,
            市场部中层功能分析权重表,
            市场部网推功能分析表,
            市场部网聊功能分析表,
            市场部AI研发功能分析表,
            市场部视频制作明细表,
            市场部月拍摄明细表,
            市场部剪辑周度汇报表,
            市场部剪辑月度汇报表,
        )
        from app.models.market.daily_reputation_data import 市场部口碑日度数据表
        from app.models.market.online_partner_daily import 市场部网络合作伙伴日度数据表
        from app.models.market.sem_daily_data import 市场部SEM百度推广日度数据表, 市场部SEM其他平台日度数据表
        from app.models.market.kuaishou_daily_data import 市场部快手日度数据表
        from app.models.market.douyin_daily_data import 市场部抖音日度数据表
        from app.models.market.bilibili_daily_data import 市场部B站日度数据表
        from app.models.market.xiaohongshu_daily_data import 市场部小红书日度数据表
        from app.models.market.wechat_video_daily_data import 市场部微信视频号日度数据表
        from app.models.market.network_consultant_chat_rate import 网络咨询师A组聊出率表, 网络咨询师B组聊出率表
        from app.services.market.baidu_marketing.models import BaiduMarketingApp, BaiduMarketingToken, BaiduMarketingAuthLog
        from app.models.market.monthly_plan_data import (
            市场部网络合作伙伴月度计划表,
            市场部口碑月度计划表,
            市场部免费推广月度计划表,
            市场部新媒体月度计划表,
            市场部SEM月度计划表,
        )
        
        MarketBase.metadata.create_all(bind=engine)
    except Exception as e:
        print(f"[DB] 创建market表失败: {safe_error_str(e)}")

    # 6. 创建 consult 表
    try:
        from app.models.consult import (
            ConsultBase,
            当面标准化检查表,
            当面标准化模板配置,
            电话标准化检查表,
            电话标准化模板配置,
            咨询部入职离职汇总表,
            咨询部入职离职明细表,
            咨询量主表,
            咨询量明细表,
            咨询部培训周度表,
            咨询部培训月度表,
            咨询部职数汇总表,
            咨询师人员明细表,
            渠道人员明细表,
            咨询部会议记录表,
            咨询部访谈记录表,
            员工功能分析评分表,
            咨询部人员基础信息表,
        )
        ConsultBase.metadata.create_all(bind=engine)
        AccountBase.metadata.create_all(bind=engine, tables=[咨询部会议记录表.__table__, 咨询部访谈记录表.__table__])
        # 确保 consult 表的列完整（为已存在的表添加新列）
        ensure_consult_schema_columns()
    except Exception as e:
        print(f"[DB] 创建consult表失败: {safe_error_str(e)}")

    # 7. 创建视图
    try:
        ensure_academic_views()
    except Exception:
        pass

    # 8. 导入基础配置数据
    try:
        import_all_config_data()
    except Exception as e:
        print(f"[DB] 导入配置数据失败: {safe_error_str(e)}")
        return False

    # 9. 初始化班主任列表
    try:
        from app.models.config_master import HomeroomTeacherProfile, TeacherProfile
        session = SessionLocal()
        try:
            if not session.query(HomeroomTeacherProfile.id).first():
                teachers = session.query(TeacherProfile).all()
                for t in teachers:
                    session.add(HomeroomTeacherProfile(
                        name=t.name, campus_name=t.campus_name, teacher_code=t.teacher_code,
                        title=t.title, phone=t.phone, email=t.email, specialty=t.specialty,
                        is_active=t.is_active, participate_kpi=t.participate_kpi, notes=t.notes,
                    ))
                session.commit()
        finally:
            session.close()
    except Exception:
        pass

    # 10. 运行自动迁移（执行 migrations/ 下未运行的脚本）
    try:
        from migrations.auto_migrate import run_pending_migrations
        migration_ok = run_pending_migrations()
        if not migration_ok:
            print("[DB] 自动迁移执行失败")
            return False
    except Exception as e:
        print(f"[DB] 自动迁移执行失败: {safe_error_str(e)}")
        return False

    elapsed = time.time() - start_time
    print(f"[DB] 数据库初始化完成 ({elapsed:.2f}s)")
    return True

# ========= 教学质量模块 Session（固定 schema：teaching_quality） =========
def get_teaching_quality_db() -> Generator[Session, None, None]:
    """教学质量模块 Session（不做 schema_translate_map）"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_db() -> Generator[Session, None, None]:
    """
    获取数据库会话
    用于FastAPI依赖注入
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_market_db() -> Generator[Session, None, None]:
    """
    获取市场数据库会话
    用于FastAPI依赖注入
    注意：单库模式下，市场模块使用同一个数据库，只是不同的 schema
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_employment_db() -> Generator[Session, None, None]:
    """
    获取就业数据库会话
    用于FastAPI依赖注入
    注意：单库模式下，就业模块使用同一个数据库，只是不同的 schema
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_database_engine(db_name: str = None, campus_code: str = None):
    """
    根据数据库名称或校区代码创建数据库引擎
    
    Args:
        db_name: 数据库名称，如 'account', 'shengbang_db' 等
        campus_code: 校区代码，如 'center', 'shengbang' 等
    
    Returns:
        SQLAlchemy Engine对象
    """
    if campus_code:
        # 通过校区代码获取数据库名称
        campus_config = get_campus_config(campus_code)
        target_db = campus_config["db_name"]
    elif db_name:
        # 直接使用指定的数据库名称
        target_db = db_name
    else:
        # 使用默认数据库
        target_db = settings.DB_NAME
    
    # 构建数据库连接URL
    database_url = settings.get_database_url(target_db)
    
    # 创建引擎 - psycopg3 原生支持 UTF-8，无需特殊编码配置
    engine = create_engine(
        database_url,
        pool_size=settings.DB_POOL_SIZE,
        max_overflow=settings.DB_MAX_OVERFLOW,
        pool_recycle=settings.DB_POOL_RECYCLE,
        echo=settings.DEBUG,
        pool_pre_ping=True,
        connect_args={'options': '-c search_path=market,teaching_quality,academic,public'}
    )
    
    return engine


def get_database_session(db_name: str = None, campus_code: str = None) -> Session:
    """
    根据数据库名称或校区代码获取数据库会话
    
    Args:
        db_name: 数据库名称，如 'account', 'shengbang_db' 等
        campus_code: 校区代码，如 'center', 'shengbang' 等
    
    Returns:
        SQLAlchemy Session对象
    """
    engine = get_database_engine(db_name, campus_code)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    return SessionLocal()


def create_database_if_not_exists():
    """
    创建数据库（如果不存在）
    根据当前配置的数据库名称创建数据库（PostgreSQL）
    """
    try:
        # 连接到PostgreSQL服务器（连接到默认postgres数据库）
        # 如果密码为空，使用默认密码 "postgres"（仅用于开发环境）
        if not settings.DB_PASSWORD:
            password_part = ":postgres"
        else:
            password_part = f":{settings.DB_PASSWORD}"
        
        # 构建连接URL（用于调试）
        connection_url = f"postgresql+psycopg://{settings.DB_USER}{password_part}@{settings.DB_HOST}:{settings.DB_PORT}/postgres"
        
        # 打印调试信息（不显示完整密码）
        print(f"[调试] 连接信息: postgresql+psycopg://{settings.DB_USER}:***@{settings.DB_HOST}:{settings.DB_PORT}/postgres")
        print(f"[调试] 目标数据库: {settings.DB_NAME}")
        print(f"[调试] 密码是否为空: {not settings.DB_PASSWORD}")
        
        # psycopg3 原生支持 UTF-8，无需特殊编码配置
        server_engine = create_engine(
            connection_url,
            pool_pre_ping=True,  # 连接前预检查
            pool_recycle=3600,   # 连接回收时间
            echo=False,          # 不打印SQL（避免密码泄露）
        )
        
        with server_engine.connect() as conn:
            # PostgreSQL需要手动提交DDL语句
            conn = conn.execution_options(isolation_level="AUTOCOMMIT")
            
            # 先测试连接是否正常
            test_result = conn.execute(text("SELECT current_user, current_database();"))
            test_row = test_result.fetchone()
            print(f"[调试] 连接测试成功 - 用户: {test_row[0]}, 数据库: {test_row[1]}")
            
            # 检查数据库是否存在
            result = conn.execute(
                text("SELECT 1 FROM pg_database WHERE datname = :db_name"),
                {"db_name": settings.DB_NAME}
            )
            if result.fetchone():
                print(f"数据库 '{settings.DB_NAME}' 已存在")
            else:
                # 创建数据库（PostgreSQL语法）
                conn.execute(text(f"CREATE DATABASE {settings.DB_NAME} ENCODING 'UTF8'"))
                print(f"[成功] 成功创建数据库: {settings.DB_NAME}")
                
    except Exception as e:
        error_str = safe_error_str(e)
        print(f"[失败] 创建数据库失败: {error_str}")
        print(f"[调试] 错误类型: {type(e).__name__}")
        print(f"[调试] 当前配置 - 用户: {settings.DB_USER}, 主机: {settings.DB_HOST}, 端口: {settings.DB_PORT}")
        print(f"[调试] 密码长度: {len(settings.DB_PASSWORD) if settings.DB_PASSWORD else 0}")
        raise


def create_all_campus_databases():
    """
    创建所有校区的数据库（PostgreSQL）
    """
    try:
        # 连接到PostgreSQL服务器（连接到默认postgres数据库）
        # 如果密码为空，使用默认密码 "postgres"（仅用于开发环境）
        if not settings.DB_PASSWORD:
            password_part = ":postgres"
        else:
            password_part = f":{settings.DB_PASSWORD}"
        
        # psycopg3 原生支持 UTF-8
        server_engine = create_engine(
            f"postgresql+psycopg://{settings.DB_USER}{password_part}"
            f"@{settings.DB_HOST}:{settings.DB_PORT}/postgres"
        )
        
        with server_engine.connect() as conn:
            print("开始创建所有校区数据库...")
            # PostgreSQL需要手动提交DDL语句
            conn = conn.execution_options(isolation_level="AUTOCOMMIT")
            
            # 获取所有校区配置
            from .config import CAMPUS_CONFIGS
            
            for campus_code, config in CAMPUS_CONFIGS.items():
                db_name = config["db_name"]
                campus_name = config["name"]
                
                try:
                    # 检查数据库是否存在（PostgreSQL语法）
                    result = conn.execute(
                        text("SELECT 1 FROM pg_database WHERE datname = :db_name"),
                        {"db_name": db_name}
                    )
                    if result.fetchone():
                        print(f"数据库 '{db_name}' ({campus_name}) 已存在")
                    else:
                        # 创建数据库（PostgreSQL语法）
                        conn.execute(text(f"CREATE DATABASE {db_name} ENCODING 'UTF8'"))
                        print(f"[成功] 成功创建数据库: {db_name} ({campus_name})")
                        
                except Exception as e:
                    print(f"[失败] 创建数据库失败 {db_name} ({campus_name}): {safe_error_str(e)}")
            
            print("所有校区数据库创建完成!")
                
    except Exception as e:
        print(f"[失败] 创建校区数据库失败: {safe_error_str(e)}")
        raise


def create_all_module_databases():
    """
    创建所有功能模块的数据库（PostgreSQL）
    """
    try:
        # 连接到PostgreSQL服务器（连接到默认postgres数据库）
        # 如果密码为空，使用默认密码 "postgres"（仅用于开发环境）
        if not settings.DB_PASSWORD:
            password_part = ":postgres"
        else:
            password_part = f":{settings.DB_PASSWORD}"
        
        # psycopg3 原生支持 UTF-8
        server_engine = create_engine(
            f"postgresql+psycopg://{settings.DB_USER}{password_part}"
            f"@{settings.DB_HOST}:{settings.DB_PORT}/postgres"
        )
        
        with server_engine.connect() as conn:
            print("开始创建所有功能模块数据库...")
            # PostgreSQL需要手动提交DDL语句
            conn = conn.execution_options(isolation_level="AUTOCOMMIT")
            
            # 获取所有功能模块配置
            from .config import MODULE_CONFIGS
            
            for module_code, config in MODULE_CONFIGS.items():
                db_name = config["db_name"]
                module_name = config["name"]
                
                try:
                    # 检查数据库是否存在（PostgreSQL语法）
                    result = conn.execute(
                        text("SELECT 1 FROM pg_database WHERE datname = :db_name"),
                        {"db_name": db_name}
                    )
                    if result.fetchone():
                        print(f"数据库 '{db_name}' ({module_name}) 已存在")
                    else:
                        # 创建数据库（PostgreSQL语法）
                        conn.execute(text(f"CREATE DATABASE {db_name} ENCODING 'UTF8'"))
                        print(f"[成功] 成功创建数据库: {db_name} ({module_name})")
                        
                except Exception as e:
                    print(f"[失败] 创建数据库失败 {db_name} ({module_name}): {safe_error_str(e)}")
            
            print("所有功能模块数据库创建完成!")
                
    except Exception as e:
        print(f"[失败] 创建功能模块数据库失败: {safe_error_str(e)}")
        raise


def create_all_databases():
    """
    创建业务数据库（单库模式），并确保academic schema存在
    """
    print("开始创建业务数据库...")
    print("=" * 60)
    try:
        create_database_if_not_exists()
        ensure_required_schemas()
        AccountBase.metadata.create_all(bind=engine)
        print(f"[成功] 数据库 {settings.DB_NAME} 及核心 schema 已就绪")
    except Exception as e:
        print(f"[失败] 创建业务数据库或表失败: {safe_error_str(e)}")
        raise
    print("=" * 60)
    print("[完成] 业务数据库创建完成!")


# Schema 缓存和锁（避免并发创建导致的连接池溢出）
_schema_cache = set()
_schema_lock = threading.Lock()

def ensure_schema(schema_name: str):
    """
    确保指定 schema 存在（线程安全，带缓存）
    """
    # 如果已经在缓存中，直接返回（避免重复创建）
    if schema_name in _schema_cache:
        return True
    
    # 使用锁确保线程安全
    with _schema_lock:
        # 双重检查（double-check）
        if schema_name in _schema_cache:
            return True
        
        try:
            # 使用 engine.begin() 而不是 engine.connect()，自动管理事务
            with engine.begin() as conn:
                conn.execute(text(f'CREATE SCHEMA IF NOT EXISTS "{schema_name}"'))
            
            # 创建成功，加入缓存
            _schema_cache.add(schema_name)
            print(f"[成功] {schema_name} schema 已就绪")
            return True
        except Exception as e:
            # 安全地转换错误消息为字符串（处理 Windows GBK 编码问题）
            error_str = safe_error_str(e)
            
            # 检查是否是编码错误，如果是则忽略并继续（schema 可能已存在）
            if "codec" in error_str.lower() or "decode" in error_str.lower() or "encoding" in error_str.lower():
                print(f"[警告] 创建 {schema_name} schema 时遇到编码问题，尝试继续")
                _schema_cache.add(schema_name)  # 假设已存在，加入缓存
                return True
            if "does not exist" in error_str.lower() or "database" in error_str.lower():
                print(f"[警告] 数据库可能不存在，将在后续步骤中创建")
                return False
            # 如果是 schema 已存在的错误，也加入缓存
            if "already exists" in error_str.lower() or "duplicate" in error_str.lower():
                _schema_cache.add(schema_name)
                return True
            print(f"[失败] 创建 {schema_name} schema 失败: {error_str}")
            # 不抛出异常，让程序继续执行
            return False


def ensure_required_schemas():
    """
    创建系统运行依赖的 schema（config/academic/teaching_quality/market/consult）
    """
    for schema_name in ("config", "academic", "teaching_quality", "market", "consult"):
        ensure_schema(schema_name)


def ensure_permission_tables() -> None:
    """Ensure permission tables exist in public schema."""
    try:
        with engine.begin() as conn:
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS public.user_permissions_direct (
                    id SERIAL PRIMARY KEY,
                    user_id INTEGER NOT NULL REFERENCES public.users(user_id) ON DELETE CASCADE,
                    permission_code VARCHAR(200) NOT NULL,
                    granted_by VARCHAR(50),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    CONSTRAINT uix_user_perm_direct UNIQUE (user_id, permission_code)
                )
            """))
            conn.execute(text("""
                CREATE INDEX IF NOT EXISTS idx_upd_user_id
                ON public.user_permissions_direct (user_id)
            """))
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS public.permission_route_map (
                    route_key VARCHAR(200) NOT NULL,
                    permission_code VARCHAR(200) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    PRIMARY KEY (route_key, permission_code)
                )
            """))
        print("[成功] 权限表已就绪")
    except Exception as e:
        print(f"[警告] 权限表创建失败: {safe_error_str(e)}")


def ensure_audit_log_schema() -> bool:
    """
    开发期兜底：确保日志表字段与 users 同步所需字段存在
    """
    try:
        with engine.begin() as conn:
            logs_exists = conn.execute(text("SELECT to_regclass('public.logs')")).scalar()
            if not logs_exists:
                print("[警告] public.logs 不存在，跳过日志字段同步")
                return False
            conn.execute(
                text(
                    "ALTER TABLE IF EXISTS public.logs "
                    "ADD COLUMN IF NOT EXISTS real_name VARCHAR(50)"
                )
            )
            users_exists = conn.execute(text("SELECT to_regclass('public.users')")).scalar()
            if users_exists:
                conn.execute(
                    text(
                        """
                        UPDATE public.logs AS l
                        SET real_name = u.real_name
                        FROM public.users AS u
                        WHERE l.real_name IS NULL AND l.user_id = u.user_id
                        """
                    )
                )
                conn.execute(
                    text(
                        """
                        UPDATE public.logs AS l
                        SET real_name = u.real_name
                        FROM public.users AS u
                        WHERE l.real_name IS NULL AND l.username = u.username
                        """
                    )
                )
        print("[成功] 日志表 real_name 字段已同步")
        return True
    except Exception as e:
        print(f"[警告] 日志表字段同步失败: {safe_error_str(e)}")
        return False


def ensure_teaching_quality_schema():
    """
    确保 teaching_quality schema 存在（用于教学质量模块）
    """
    ensure_schema("teaching_quality")


def ensure_academic_views():
    """
    确保 academic schema 下的视图被正确创建
    """
    try:
        ensure_schema("academic")
        
        # 创建学员满意度平均视图
        view_sql = text("""
        CREATE OR REPLACE VIEW academic.v_student_satisfaction_avg AS
        SELECT
            s.campus_name,
            s.year,
            s.teacher_name,
            AVG(CASE WHEN (elem ->> 'm1') ~ '^-?\\d+(\\.\\d+)?$' THEN (elem ->> 'm1')::NUMERIC ELSE NULL END) AS m1,
            AVG(CASE WHEN (elem ->> 'm2') ~ '^-?\\d+(\\.\\d+)?$' THEN (elem ->> 'm2')::NUMERIC ELSE NULL END) AS m2,
            AVG(CASE WHEN (elem ->> 'm3') ~ '^-?\\d+(\\.\\d+)?$' THEN (elem ->> 'm3')::NUMERIC ELSE NULL END) AS m3,
            AVG(CASE WHEN (elem ->> 'm4') ~ '^-?\\d+(\\.\\d+)?$' THEN (elem ->> 'm4')::NUMERIC ELSE NULL END) AS m4,
            AVG(CASE WHEN (elem ->> 'm5') ~ '^-?\\d+(\\.\\d+)?$' THEN (elem ->> 'm5')::NUMERIC ELSE NULL END) AS m5,
            AVG(CASE WHEN (elem ->> 'm6') ~ '^-?\\d+(\\.\\d+)?$' THEN (elem ->> 'm6')::NUMERIC ELSE NULL END) AS m6,
            AVG(CASE WHEN (elem ->> 'm7') ~ '^-?\\d+(\\.\\d+)?$' THEN (elem ->> 'm7')::NUMERIC ELSE NULL END) AS m7,
            AVG(CASE WHEN (elem ->> 'm8') ~ '^-?\\d+(\\.\\d+)?$' THEN (elem ->> 'm8')::NUMERIC ELSE NULL END) AS m8,
            AVG(CASE WHEN (elem ->> 'm9') ~ '^-?\\d+(\\.\\d+)?$' THEN (elem ->> 'm9')::NUMERIC ELSE NULL END) AS m9,
            AVG(CASE WHEN (elem ->> 'm10') ~ '^-?\\d+(\\.\\d+)?$' THEN (elem ->> 'm10')::NUMERIC ELSE NULL END) AS m10,
            AVG(CASE WHEN (elem ->> 'm11') ~ '^-?\\d+(\\.\\d+)?$' THEN (elem ->> 'm11')::NUMERIC ELSE NULL END) AS m11,
            AVG(CASE WHEN (elem ->> 'm12') ~ '^-?\\d+(\\.\\d+)?$' THEN (elem ->> 'm12')::NUMERIC ELSE NULL END) AS m12
        FROM academic.student_satisfaction_details s,
             LATERAL jsonb_array_elements(s.rows) elem
        GROUP BY s.campus_name, s.year, s.teacher_name;
        """)
        
        with engine.begin() as conn:
            conn.execute(view_sql)
        
        print("[成功] academic.v_student_satisfaction_avg 视图已创建/更新")
        return True
    except Exception as e:
        error_msg = safe_error_str(e)
        print(f"[警告] 创建 academic 视图时出错: {error_msg}")
        import traceback
        traceback.print_exc()
        return False


def import_employees_from_json() -> bool:
    """
    调用 data.json 员工导入脚本（避免包路径问题，直接按文件加载）
    """
    import importlib.util
    from pathlib import Path
    
    try:
        module_path = Path(__file__).resolve().parents[2] / "sql" / "init" / "import_employees_account_data" / "import_employees_account.py"
        if not module_path.exists():
            print(f"[错误] 找不到员工导入脚本: {module_path}")
            return False
        spec = importlib.util.spec_from_file_location("import_employees_account", module_path)
        module = importlib.util.module_from_spec(spec)
        assert spec and spec.loader
        spec.loader.exec_module(module)
        return bool(module.import_from_json())
    except Exception as e:
        print(f"[错误] 调用 import_employees_account 失败: {safe_error_str(e)}")
        return False


def import_campuses_from_json() -> bool:
    """
    调用 campus.json 校区数据导入脚本
    """
    import importlib.util
    from pathlib import Path

    try:
        module_path = (
            Path(__file__).resolve().parents[2]
            / "sql"
            / "init"
            / "import_data_config"
            / "import_data.py"
        )
        if not module_path.exists():
            print(f"[错误] 找不到校区导入脚本: {module_path}")
            return False
        spec = importlib.util.spec_from_file_location(
            "import_data_config", module_path
        )
        module = importlib.util.module_from_spec(spec)
        assert spec and spec.loader
        spec.loader.exec_module(module)
        importer = getattr(module, "import_campuses_from_json", None)
        if not importer:
            print("[错误] import_data.py 缺少 import_campuses_from_json() 函数")
            return False
        return bool(importer())
    except Exception as e:
        print(f"[错误] 调用 import_data_config 失败: {safe_error_str(e)}")
        return False


def import_teachers_from_json() -> bool:
    """
    调用 teachers.json 教员数据导入脚本
    """
    import importlib.util
    from pathlib import Path

    try:
        module_path = (
            Path(__file__).resolve().parents[2]
            / "sql"
            / "init"
            / "import_data_config"
            / "import_data.py"
        )
        if not module_path.exists():
            print(f"[错误] 找不到教员导入脚本: {module_path}")
            return False
        spec = importlib.util.spec_from_file_location(
            "import_data_config", module_path
        )
        module = importlib.util.module_from_spec(spec)
        assert spec and spec.loader
        spec.loader.exec_module(module)
        importer = getattr(module, "import_teachers_from_json", None)
        if not importer:
            print("[错误] import_data.py 缺少 import_teachers_from_json() 函数")
            return False
        return bool(importer())
    except Exception as e:
        print(f"[错误] 调用 import_data_config 导入教员失败: {safe_error_str(e)}")
        return False


def import_all_config_data() -> bool:
    """
    调用 import_data.py 的 import_all_config_data 函数，批量导入配置中心数据
    """
    import importlib.util
    from pathlib import Path

    try:
        module_path = (
            Path(__file__).resolve().parents[2]
            / "sql"
            / "init"
            / "import_data_config"
            / "import_data.py"
        )
        if not module_path.exists():
            print(f"[错误] 找不到配置导入脚本: {module_path}")
            return False
        spec = importlib.util.spec_from_file_location(
            "import_data_config", module_path
        )
        module = importlib.util.module_from_spec(spec)
        assert spec and spec.loader
        spec.loader.exec_module(module)
        importer = getattr(module, "import_all_config_data", None)
        if not importer:
            print("[错误] import_data.py 缺少 import_all_config_data() 函数")
            return False
        return bool(importer())
    except Exception as e:
        print(f"[错误] 调用 import_data_config 导入全量配置失败: {safe_error_str(e)}")
        return False


def import_all_campus_employees():
    """
    导入所有校区员工数据到Account数据库 - 优化版本
    使用批量导入提升性能
    """
    import subprocess
    import sys
    from pathlib import Path
    
    print("开始批量导入所有校区员工数据...")
    
    project_root = Path(__file__).resolve().parents[2]
    module_name = "backend.tools.import_employees_account_data.batch_import_all_employees"
    try:
        print("[开始] 执行批量导入脚本 (模块调用)...")
        start_time = datetime.now()
        result = subprocess.run(
            [sys.executable, "-m", module_name],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore",
            cwd=str(project_root),
        )
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        if result.returncode == 0:
            print(f"[成功] 批量导入完成，耗时: {duration:.2f} 秒")
            if result.stdout:
                print(result.stdout)
            return True
        else:
            print(f"[失败] 批量导入失败 (错误代码: {result.returncode})")
            if result.stdout:
                print(result.stdout)
            if result.stderr:
                print(result.stderr)
            return False
    except Exception as e:
        print(f"[错误] 执行批量导入时发生错误: {safe_error_str(e)}")
        return False

def insert_partner_data():
    """
    插入合作方联系方式表数据（市场模块未启用，跳过）
    """
    print("[步骤X] 合作方联系方式表插入已跳过（市场模块未启用）")
    return True

def drop_db():
    """
    删除所有表（谨慎使用）
    """
    AccountBase.metadata.drop_all(bind=engine)
    print("数据库表已删除")
