"""
用户与权限体系全面更新脚本
2026-02-09

功能：
1. 删除不需要登录系统的用户（司机、技术支持、宿管、保洁、门卫等）
2. 规范职位名称（讲师→学术部教员，咨询师→分析规划师专员，等）
3. 规范部门和校区名称
4. 插入新入职的员工
5. 更新 RBAC 角色定义（扩展到覆盖所有部门：学术、教质、市场、咨询、渠道、财务、人资等）
6. 更新角色→权限映射
7. 自动分配用户角色
"""

import sys
import os

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_ROOT = os.path.abspath(os.path.join(CURRENT_DIR, ".."))
sys.path.insert(0, BACKEND_ROOT)

from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.user import User
from app.models.role import Role
from app.models.user_role import UserRole
from app.models.permission import Permission
from app.models.role_permission import RolePermission
import bcrypt

DEFAULT_PASSWORD_HASH = bcrypt.hashpw(b"qm123456", bcrypt.gensalt()).decode('utf-8')

# ==================== 校区名称映射（数据库标准值） ====================
CAMPUS_MAP = {
    "管理中心": "管理中心",
    "总部": "管理中心",
    "河北盛邦校区": "河北盛邦校区",
    "河北冀美校区": "河北冀美校区",
    "河北石美校区": "河北石美校区",
    "山西晋美校区": "山西晋美校区",
    "山西原美校区": "山西原美校区",
    "山西太美校区": "山西太美校区",
    "广西桂美校区": "广西桂美校区",
    "贵州黔美校区": "贵州黔美校区",
}

# username 生成函数（拼音）
from pypinyin import pinyin, Style

def name_to_username(name: str) -> str:
    """中文名转拼音用户名，全小写无空格"""
    py = pinyin(name, style=Style.NORMAL)
    return ''.join([item[0] for item in py]).lower()


# ==================== 1. 要删除的用户（职位匹配） ====================
POSITIONS_TO_DELETE = ['司机', '技术支持', '宿管', '保洁', '保洁阿姨', '保洁兼职', '门卫']

# ==================== 2. 职位规范化映射 ====================
POSITION_NORMALIZE = {
    # 学术部
    "讲师": "学术部教员",
    "Java教员": "学术部教员",
    "前端教员": "学术部教员",
    "Python教员": "学术部教员",
    "UI教员": "学术部教员",
    "大数据教员": "学术部教员",
    "云计算教员": "学术部教员",
    "网工讲师": "学术部教员",
    "教员": "学术部教员",
    "学术教员": "学术部教员",
    # 咨询部
    "咨询师": "分析规划师专员",
    "咨询主管": "分析规划师主管",
    "咨询助理": "分析规划师助理",
    "分析规划师": "分析规划师专员",
    "干部": "分析规划师专员",  # 刘培培：干部 -> 分析规划师专员
    # 校长级
    "老板": "董事长",
    "执行副校长": "校区副(代理)校长",
    "代理校长": "校区副(代理)校长",
    "副校长": "后端副校长",  # 默认映射，具体由校区+部门决定
    "校长": "校区校长",
    "副总监": "校区校长",  # 韩俊萍：运营部副总监实际是校区校长
    # 市场部
    "客服主管": "网络咨询师主管",
    "网聊": "网络咨询师",
    "网络客服": "网络咨询师",
    "设计": "平面设计师",
    "新媒体运营": "新媒体剪辑",
    "AI Agent": "AI研发专员",
    # 渠道部
    "渠道老师": "渠道部人资",
    "渠道专员": "渠道部人资",
    "渠道经理": "渠道部经理",
    "新媒体": "渠道部新媒体",
    # 教质部
    "教质经理": "教质部经理",
    "教质副经理": "教质部副经理",
    # 财务
    "财务": "财务部专员",
    "出纳": "财务部专员",
    "外帐会计": "财务部专员",
    "会计": "财务部专员",
    "财务主管": "财务部专员",
    # 运营
    "运营总监": "运营部总监",
    "运营": "运营部专员",
    # 人资
    "人事经理": "人事部专员",
}

# ==================== 部门规范化 ====================
DEPARTMENT_NORMALIZE = {
    "校长": "咨询部",
    "运营部": "运营部",
    "运营": "运营部",
    "财务": "财务部",
    "保洁阿姨": "行政部",
    "人资行政部": "人资行政部",
}

# ==================== 3. 具体用户修正（per-user overrides） ====================
# real_name -> {field: value}
USER_OVERRIDES = {
    # 韩俊萍: 运营部副总监 -> 咨询部校区校长
    "韩俊萍": {"department": "咨询部", "position": "校区校长", "campus": "河北冀美校区"},
    # 张俊峰: 运营 -> 运营部专员
    "张俊峰": {"department": "运营部", "position": "运营部专员"},
    # 冯钰: 运营总监 -> 运营部总监
    "冯钰": {"department": "运营部", "position": "运营部总监"},
    # 刘洁琼: 学术部学术总监 -> 人资行政部人资部主管
    "刘洁琼": {"department": "人资行政部", "position": "人资部主管"},
    # 管璇: 不在现名单里，但todo提到人资总监
    # 薛跃华: SEM竞价 -> 市场部助理
    "薛跃华": {"position": "市场部助理"},
    # 康青: 市场部副主管 -> 市场部副经理
    "康青": {"position": "市场部副经理"},
    # 王红杰: 咨询主管 -> 分析规划师主管, 校区改太美
    "王红杰": {"position": "分析规划师主管", "campus": "山西太美校区"},
    # 张鹏: 渠道经理 山西晋美 -> 渠道部校长 山西太美
    "张鹏": {"department": "渠道部", "position": "渠道部校长", "campus": "山西太美校区"},
    # 陈旭: 运营校长 桂美 -> 咨询部前端校长
    "陈旭": {"department": "咨询部", "position": "前端校长"},
    # 刘积家: 运营后端副校长 -> 教质部后端副校长
    "刘积家": {"department": "教质部"},
    # 黄守胜: 咨询部渠道经理 -> 渠道部渠道部经理
    "黄守胜": {"department": "渠道部", "position": "渠道部经理"},
    # 蔡琛: 咨询部渠道经理 -> 渠道部渠道部经理
    "蔡琛": {"department": "渠道部", "position": "渠道部经理"},
    # 曾庆玲: 咨询部渠道人资 -> 渠道部渠道部人资
    "曾庆玲": {"department": "渠道部", "position": "渠道部人资"},
    # 刘东洋: 咨询部渠道人资 -> 渠道部渠道部人资
    "刘东洋": {"department": "渠道部", "position": "渠道部人资"},
    # 崔含宇: 学术部副校长 -> 渠道部后端副校长
    "崔含宇": {"department": "渠道部", "position": "后端副校长"},
    # 李仙花: 咨询部副校长 -> 渠道部校区副(代理)校长
    "李仙花": {"department": "渠道部", "position": "校区副(代理)校长"},
    # 郭媛: 分析规划师 -> 分析规划师专员
    "郭媛": {"position": "分析规划师专员"},
    # 刘培(刘培培): 干部 -> 分析规划师专员
    "刘培": {"position": "分析规划师专员", "real_name": "刘培培"},
    # 王亚楠: STAFF -> TEACHER
    "王亚楠": {"role": "TEACHER"},
    # 王楠: STAFF -> TEACHER
    "王楠": {"role": "TEACHER"},
    # 张星: STAFF -> TEACHER
    "张星": {"role": "TEACHER"},
    # 李世杰: STAFF -> TEACHER
    "李世杰": {"role": "TEACHER"},
    # 孙也: STAFF -> TEACHER
    "孙也": {"position": "学术部教员", "role": "TEACHER"},
    # 李福耀: STAFF -> TEACHER
    "李福耀": {"position": "学术部教员", "role": "TEACHER"},
    # 李肖猜: STAFF -> MANAGER
    "李肖猜": {"position": "学术部副经理", "role": "MANAGER"},
    # 甘雨: STAFF -> TEACHER
    "甘雨": {"position": "学术部教员", "role": "TEACHER"},
    # 梁政: STAFF -> TEACHER
    "梁政": {"position": "学术部教员", "role": "TEACHER"},
    # 翟亮(亮): real_name更新
    # 刘会会: 班主任 -> 教质部副经理
    "刘会会": {"position": "教质部副经理"},
    # 赵丽红: 出纳 -> 财务部专员
    "赵丽红": {"department": "财务部"},
    # 鲍玲娟: 外帐会计 -> 财务部专员
    "鲍玲娟": {"department": "财务部"},
    # 杜欢: 财务 -> 财务部专员
    "杜欢": {"department": "财务部"},
    # 陈晓丽: 财务 -> 财务部专员
    "陈晓丽": {"department": "财务部"},
    # 郁艳玲: 财务主管 -> 财务部专员
    "郁艳玲": {"department": "财务部"},
    # 顾元群: 会计 -> 财务部专员
    "顾元群": {"department": "财务部"},
    # 石军芳: 人事经理 -> 人事部专员
    "石军芳": {"position": "人事部专员"},
    # 郭丽萍→ 闫娇（已被替换或离职，但不确定，保留不动？）
    # 回华伟: 已存在, 晋美→更正
    "回华伟": {"campus": "山西太美校区"},
    # 窦建茹: 财务总监
    "窦建茹": {"department": "财务部", "position": "财务部总监"},
    # 陈晨: 咨询主管->分析规划师主管
    # 聂丽: 咨询主管->分析规划师主管
    # 尚笑莹: 代理校长->校区副(代理)校长
    "尚笑莹": {"position": "校区副(代理)校长"},
    # 吴倩: 执行副校长->校区副(代理)校长
    # 高月: 咨询助理->分析规划师助理
    # 韩霞: 咨询师->分析规划师专员
    # 赵红娟: 咨询助理->分析规划师助理
    # 高江涛: 渠道老师->渠道部人资
    "高江涛": {"position": "渠道部人资"},
    # 王一帆: 新媒体->渠道部新媒体
    # 吉云格: 渠道专员->渠道部人资
    # 靳俊民: 渠道专员->渠道部人资
    # 李会霞: 渠道副校长->渠道部副校长
    "李会霞": {"position": "渠道部副校长"},
    # 翟亮亮
    "翟亮": {"real_name": "翟亮亮"},
    # 韩亚萍: 校长->后端校长
    "韩亚萍": {"position": "后端校长"},
    # 赵静: 副校长->后端副校长
    "赵静": {"position": "后端副校长"},
    # 管璇: add later as new user if not exists 
    # 任乙芳: old consultant, check if exists → 晋美
    # 吕玉策→网络咨询师主管（已映射）
    # 王晔: 老板→董事长
    "王晔": {"department": "运营部", "position": "董事长"},
}

# ==================== 4. 新员工（需要创建） ====================
# (campus, department, position, real_name)
NEW_EMPLOYEES = [
    # 新入职的
    ("河北盛邦校区", "学术部", "学术部教员", "孙良"),
    ("河北盛邦校区", "学术部", "学术部教员", "魏子健"),
    ("河北盛邦校区", "咨询部", "分析规划师专员", "杨阳"),
    ("河北盛邦校区", "咨询部", "分析规划师专员", "王胜杰"),
    ("河北盛邦校区", "咨询部", "分析规划师专员", "倪铁源"),
    ("河北冀美校区", "教质部", "班主任", "易芷汀"),
    ("河北冀美校区", "咨询部", "分析规划师专员", "徐立娜"),
    ("河北冀美校区", "咨询部", "分析规划师专员", "康盼霞"),
    ("河北冀美校区", "咨询部", "分析规划师专员", "卢亚婷"),
    ("山西晋美校区", "咨询部", "分析规划师助理", "段琴琴"),
    ("山西晋美校区", "咨询部", "分析规划师助理", "田鹏宇"),
    ("山西原美校区", "学术部", "学术部教员", "杜耀东"),
    ("山西原美校区", "咨询部", "分析规划师助理", "王易珂"),
    ("山西太美校区", "渠道部", "渠道部校长", "张鹏"),  # 已存在但信息需更新
    ("山西太美校区", "学术部", "学术部教员", "回华伟"),  # 已存在但校区需更正
    ("广西桂美校区", "咨询部", "前端校长", "李海洋"),
    ("广西桂美校区", "咨询部", "分析规划师专员", "莫海"),
    ("广西桂美校区", "咨询部", "分析规划师助理", "梁月雅"),
    # 名单中已有但数据库可能缺失的
    ("河北盛邦校区", "咨询部", "分析规划师专员", "许艳"),
    ("广西桂美校区", "咨询部", "分析规划师专员", "肖冉"),  # 存在但叫肖冉不是肖卉
    ("山西晋美校区", "咨询部", "分析规划师助理", "卫泽璇"),  # 存在
    ("山西原美校区", "咨询部", "分析规划师助理", "闫娇"),  # 闫娇娇→闫娇
    ("管理中心", "人资行政部", "人资部总监", "管璇"),
    ("山西原美校区", "咨询部", "分析规划师专员", "潘舒然"),
    ("广西桂美校区", "咨询部", "分析规划师专员", "肖卉"),
    ("河北盛邦校区", "咨询部", "校区校长", "靳月莲"),  # 可能已存在
]


# ==================== legacy role 映射 ====================
def get_legacy_role(position: str) -> str:
    """根据职位确定 legacy role enum"""
    high_positions = ["董事长", "系统管理员", "运营部总监", "校区校长", "前端校长",
                      "后端校长", "渠道部校长", "渠道部副校长", "校区副(代理)校长",
                      "前端副校长", "后端副校长", "学术部总监", "教质部总监",
                      "财务部总监", "人资部总监", "AI研发专员"]
    manager_positions = ["市场部经理", "市场部副经理", "市场部助理",
                         "学术部经理", "学术部副经理", "教质部经理", "教质部副经理",
                         "渠道部经理", "分析规划师主管", "分析规划师助理",
                         "网络咨询师主管", "运营部专员", "人资部主管", "人事部专员"]
    teacher_positions = ["学术部教员", "班主任"]
    consultant_positions = ["分析规划师专员"]
    
    if position in high_positions:
        return "ADMIN"
    elif position in manager_positions:
        return "MANAGER"
    elif position in teacher_positions:
        return "TEACHER"
    elif position in consultant_positions:
        return "CONSULTANT"
    else:
        return "STAFF"


# ==================== RBAC 角色扩展定义 ====================
ROLES_FULL = [
    # 通用最高层
    ("chairman", "董事长", "最高管理层，拥有全部权限"),
    ("operation_director", "运营总监", "运营部总监，全域管理权限"),
    ("system_admin", "系统管理员", "系统管理员，全域管理权限"),
    
    # 校区管理层
    ("campus_principal", "校区校长", "校区最高管理"),
    ("campus_vice_principal", "校区副校长", "校区副(代理)校长"),
    ("frontend_principal", "前端校长", "前端校长，咨询部最高管理"),
    ("frontend_vice_principal", "前端副校长", "前端副校长"),
    ("backend_principal", "后端校长", "后端校长，教质/学术后端管理"),
    ("backend_vice_principal", "后端副校长", "后端副校长"),
    
    # 学术部
    ("academic_director", "学术总监", "学术部最高管理，全表访问+全校区"),
    ("academic_manager", "学术经理", "学术部门经理"),
    ("academic_deputy_manager", "学术副经理", "学术部门副经理"),
    ("teacher", "学术教员", "一线教员"),
    
    # 教质部
    ("teaching_quality_director", "教质总监", "教质部最高管理"),
    ("teaching_quality_manager", "教质经理", "教质部经理"),
    ("teaching_quality_deputy_manager", "教质副经理", "教质部副经理"),
    ("class_teacher", "班主任", "班主任"),
    
    # 市场部
    ("marketing_manager", "市场部经理", "市场部经理"),
    ("marketing_deputy_manager", "市场部副经理", "市场部副经理"),
    ("marketing_assistant", "市场部助理", "市场部助理"),
    ("sem_specialist", "SEM竞价", "SEM竞价/网推"),
    ("online_consultant_supervisor", "网络咨询师主管", "网络咨询师主管"),
    ("online_consultant", "网络咨询师", "网络咨询师/网聊"),
    ("new_media_editor", "新媒体剪辑", "新媒体剪辑"),
    ("graphic_designer", "平面设计师", "平面设计师"),
    
    # 咨询部
    ("consultant_supervisor", "分析规划师主管", "分析规划师主管/咨询主管"),
    ("consultant_specialist", "分析规划师专员", "分析规划师专员/咨询师"),
    ("consultant_assistant", "分析规划师助理", "分析规划师助理/咨询助理"),
    
    # 渠道部
    ("channel_principal", "渠道部校长", "渠道部校长"),
    ("channel_vice_principal", "渠道部副校长", "渠道部副校长"),
    ("channel_manager", "渠道部经理", "渠道部经理"),
    ("channel_hr", "渠道部人资", "渠道部人资"),
    ("channel_new_media", "渠道部新媒体", "渠道部新媒体"),
    
    # 财务部
    ("finance_director", "财务总监", "财务部总监"),
    ("finance_specialist", "财务部专员", "财务部专员"),
    
    # 人资行政部
    ("hr_director", "人资总监", "人资部总监"),
    ("hr_supervisor", "人资主管", "人资部主管"),
    ("hr_specialist", "人事部专员", "人事部专员"),
    
    # 运营部
    ("operation_specialist", "运营部专员", "运营部专员"),
    
    # AI研发（系统维护）
    ("ai_developer", "AI研发专员", "AI研发专员，系统维护与管理"),
]


# ==================== 职位 → RBAC角色code 映射 ====================
POSITION_TO_ROLE_CODE = {
    "董事长": "chairman",
    "系统管理员": "system_admin",
    "运营部总监": "operation_director",
    "运营部专员": "operation_specialist",
    "校区校长": "campus_principal",
    "校区副(代理)校长": "campus_vice_principal",
    "前端校长": "frontend_principal",
    "前端副校长": "frontend_vice_principal",
    "后端校长": "backend_principal",
    "后端副校长": "backend_vice_principal",
    "学术部总监": "academic_director",
    "学术总监": "academic_director",
    "学术部经理": "academic_manager",
    "学术经理": "academic_manager",
    "学术部副经理": "academic_deputy_manager",
    "学术副经理": "academic_deputy_manager",
    "学术部教员": "teacher",
    "教质部总监": "teaching_quality_director",
    "教质总监": "teaching_quality_director",
    "教质部经理": "teaching_quality_manager",
    "教质经理": "teaching_quality_manager",
    "教质部副经理": "teaching_quality_deputy_manager",
    "教质副经理": "teaching_quality_deputy_manager",
    "班主任": "class_teacher",
    "市场部经理": "marketing_manager",
    "市场部副经理": "marketing_deputy_manager",
    "市场部助理": "marketing_assistant",
    "SEM竞价": "sem_specialist",
    "网络咨询师主管": "online_consultant_supervisor",
    "网络咨询师": "online_consultant",
    "新媒体剪辑": "new_media_editor",
    "平面设计师": "graphic_designer",
    "分析规划师主管": "consultant_supervisor",
    "分析规划师专员": "consultant_specialist",
    "分析规划师助理": "consultant_assistant",
    "渠道部校长": "channel_principal",
    "渠道部副校长": "channel_vice_principal",
    "渠道部经理": "channel_manager",
    "渠道部人资": "channel_hr",
    "渠道部新媒体": "channel_new_media",
    "财务部总监": "finance_director",
    "财务部专员": "finance_specialist",
    "人资部总监": "hr_director",
    "人资部主管": "hr_supervisor",
    "人事部专员": "hr_specialist",
    "AI研发专员": "ai_developer",
}


# ==================== 权限定义（扩展到所有部门） ====================
PERMISSIONS_FULL = [
    # ============ 学术部权限 ============
    # 企业文化
    ("academic.enterprise_culture.presentation.view", "查看企业文化宣讲计划表", "查看企业文化宣讲计划数据", "academic", "enterprise_culture", "view"),
    ("academic.enterprise_culture.presentation.edit", "编辑企业文化宣讲计划表", "编辑企业文化宣讲计划数据", "academic", "enterprise_culture", "edit"),
    ("academic.enterprise_culture.exam.view", "查看企业文化考试计划表", "查看企业文化考试计划数据", "academic", "enterprise_culture", "view"),
    ("academic.enterprise_culture.exam.edit", "编辑企业文化考试计划表", "编辑企业文化考试计划数据", "academic", "enterprise_culture", "edit"),
    # 核心数据汇总
    ("academic.core_dashboard.view", "查看管理中心学术部核心业务数据汇总", "XS-001", "academic", "core_dashboard", "view"),
    ("academic.core_dashboard.edit", "编辑管理中心学术部核心业务数据汇总", "XS-001", "academic", "core_dashboard", "edit"),
    ("academic.campus_core_dashboard.view", "查看校区学术部核心业务数据汇总", "XS-002", "academic", "campus_core_dashboard", "view"),
    ("academic.campus_core_dashboard.edit", "编辑校区学术部核心业务数据汇总", "XS-002", "academic", "campus_core_dashboard", "edit"),
    # 就业相关
    ("academic.employment.goals.view", "查看就业目标与结果汇总", "XS-003", "academic", "employment", "view"),
    ("academic.employment.goals.edit", "编辑就业目标与结果汇总", "XS-003", "academic", "employment", "edit"),
    ("academic.employment.class_detail.view", "查看班级就业明细", "XS-006", "academic", "employment", "view"),
    ("academic.employment.class_detail.edit", "编辑班级就业明细", "XS-006", "academic", "employment", "edit"),
    # 招生相关
    ("academic.enrollment.reputation.view", "查看口碑招生目标与结果汇总表", "XS-004", "academic", "enrollment", "view"),
    ("academic.enrollment.reputation.edit", "编辑口碑招生目标与结果汇总表", "XS-004", "academic", "enrollment", "edit"),
    ("academic.enrollment.plan.view", "查看口碑招生计划与执行统计表", "XS-019", "academic", "enrollment", "view"),
    ("academic.enrollment.plan.edit", "编辑口碑招生计划与执行统计表", "XS-019", "academic", "enrollment", "edit"),
    ("academic.enrollment.key_results.view", "查看口碑招生关键点结果汇总表", "XS-020", "academic", "enrollment", "view"),
    ("academic.enrollment.key_results.edit", "编辑口碑招生关键点结果汇总表", "XS-020", "academic", "enrollment", "edit"),
    # 新生维稳
    ("academic.stability.view", "查看新生维稳统计", "XS-005", "academic", "stability", "view"),
    ("academic.stability.edit", "编辑新生维稳统计", "XS-005", "academic", "stability", "edit"),
    # 项目计划
    ("academic.project_plan.view", "查看学术部项目计划表", "XS-007", "academic", "project", "view"),
    ("academic.project_plan.edit", "编辑学术部项目计划表", "XS-007", "academic", "project", "edit"),
    # 班级相关
    ("academic.class.salary.view", "查看班薪资预估表", "XS-008", "academic", "class", "view"),
    ("academic.class.salary.edit", "编辑班薪资预估表", "XS-008", "academic", "class", "edit"),
    ("academic.class.schedule.view", "查看排课表", "XS-009", "academic", "class", "view"),
    ("academic.class.schedule.edit", "编辑排课表", "XS-009", "academic", "class", "edit"),
    ("academic.class.homework.view", "查看班作业成绩表", "XS-010", "academic", "class", "view"),
    ("academic.class.homework.edit", "编辑班作业成绩表", "XS-010", "academic", "class", "edit"),
    ("academic.class.exam.view", "查看班考试成绩表", "XS-011", "academic", "class", "view"),
    ("academic.class.exam.edit", "编辑班考试成绩表", "XS-011", "academic", "class", "edit"),
    ("academic.class.project.view", "查看班项目成绩表", "XS-012", "academic", "class", "view"),
    ("academic.class.project.edit", "编辑班项目成绩表", "XS-012", "academic", "class", "edit"),
    ("academic.class.pressure_interview.view", "查看班压力面试成绩表", "XS-013", "academic", "class", "view"),
    ("academic.class.pressure_interview.edit", "编辑班压力面试成绩表", "XS-013", "academic", "class", "edit"),
    # 学员
    ("academic.satisfaction.view", "查看学员满意度成绩表", "XS-015", "academic", "satisfaction", "view"),
    ("academic.satisfaction.edit", "编辑学员满意度成绩表", "XS-015", "academic", "satisfaction", "edit"),
    ("academic.student.interview.view", "查看学员访谈记录表", "XS-022", "academic", "student", "view"),
    ("academic.student.interview.edit", "编辑学员访谈记录表", "XS-022", "academic", "student", "edit"),
    # 听课
    ("academic.audit.score.view", "查看听课成绩表", "XS-017", "academic", "audit", "view"),
    ("academic.audit.score.edit", "编辑听课成绩表", "XS-017", "academic", "audit", "edit"),
    ("academic.audit.grading.view", "查看听课打分表", "XS-018", "academic", "audit", "view"),
    ("academic.audit.grading.edit", "编辑听课打分表", "XS-018", "academic", "audit", "edit"),
    # 教员相关
    ("academic.teacher.hours.view", "查看教员课时统计表", "XS-027", "academic", "teacher", "view"),
    ("academic.teacher.hours.edit", "编辑教员课时统计表", "XS-027", "academic", "teacher", "edit"),
    ("academic.teacher.standardization.view", "查看教员标准化检查表", "XS-029", "academic", "teacher", "view"),
    ("academic.teacher.standardization.edit", "编辑教员标准化检查表", "XS-029", "academic", "teacher", "edit"),
    ("academic.teacher.analysis.view", "查看教员功能分析总表", "XS-032", "academic", "teacher", "view"),
    ("academic.teacher.analysis.edit", "编辑教员功能分析总表", "XS-032", "academic", "teacher", "edit"),
    ("academic.teacher.kpi.view", "查看教员KPI计划表", "XS-024", "academic", "teacher", "view"),
    ("academic.teacher.kpi.edit", "编辑教员KPI计划表", "XS-024", "academic", "teacher", "edit"),
    ("academic.teacher.reward.view", "查看教员业绩奖惩表", "XS-025", "academic", "teacher", "view"),
    ("academic.teacher.reward.edit", "编辑教员业绩奖惩表", "XS-025", "academic", "teacher", "edit"),
    ("academic.teacher.hours_summary.view", "查看教员课时汇总表", "XS-026", "academic", "teacher", "view"),
    ("academic.teacher.hours_summary.edit", "编辑教员课时汇总表", "XS-026", "academic", "teacher", "edit"),
    ("academic.teacher.interview.view", "查看教员访谈记录表", "XS-028", "academic", "teacher", "view"),
    ("academic.teacher.interview.edit", "编辑教员访谈记录表", "XS-028", "academic", "teacher", "edit"),
    ("academic.teacher.daily.view", "查看教员日工单", "XS-030", "academic", "teacher", "view"),
    ("academic.teacher.daily.edit", "编辑教员日工单", "XS-030", "academic", "teacher", "edit"),
    # 会议记录
    ("academic.meeting.view", "查看学术部会议记录表", "XS-031", "academic", "meeting", "view"),
    ("academic.meeting.edit", "编辑学术部会议记录表", "XS-031", "academic", "meeting", "edit"),
    # 后端新生安排
    ("academic.newbie.daily.view", "查看后端每日新生安排表", "XS-023", "academic", "newbie", "view"),
    ("academic.newbie.daily.edit", "编辑后端每日新生安排表", "XS-023", "academic", "newbie", "edit"),
    
    # ============ 教质部权限 ============
    ("tq.core_dashboard.view", "查看管理中心教质部核心业务数据汇总", "JZ-001", "teaching_quality", "core_dashboard", "view"),
    ("tq.core_dashboard.edit", "编辑管理中心教质部核心业务数据汇总", "JZ-001", "teaching_quality", "core_dashboard", "edit"),
    ("tq.campus_core_dashboard.view", "查看校区教质部核心业务数据汇总", "JZ-002", "teaching_quality", "campus_core_dashboard", "view"),
    ("tq.campus_core_dashboard.edit", "编辑校区教质部核心业务数据汇总", "JZ-002", "teaching_quality", "campus_core_dashboard", "edit"),
    ("tq.employment.goals.view", "查看学员就业目标与结果汇总", "JZ-003", "teaching_quality", "employment", "view"),
    ("tq.employment.goals.edit", "编辑学员就业目标与结果汇总", "JZ-003", "teaching_quality", "employment", "edit"),
    ("tq.enrollment.reputation.view", "查看教质部口碑招生目标及结果汇总", "JZ-004", "teaching_quality", "enrollment", "view"),
    ("tq.enrollment.reputation.edit", "编辑教质部口碑招生目标及结果汇总", "JZ-004", "teaching_quality", "enrollment", "edit"),
    ("tq.stability.view", "查看新生维稳统计", "JZ-005", "teaching_quality", "stability", "view"),
    ("tq.stability.edit", "编辑新生维稳统计", "JZ-005", "teaching_quality", "stability", "edit"),
    ("tq.upgrade_plan.view", "查看教质部班升学计划表", "JZ-006/022", "teaching_quality", "upgrade_plan", "view"),
    ("tq.upgrade_plan.edit", "编辑教质部班升学计划表", "JZ-006/022", "teaching_quality", "upgrade_plan", "edit"),
    ("tq.student_transfer.view", "查看学员异动表", "JZ-007", "teaching_quality", "student_transfer", "view"),
    ("tq.student_transfer.edit", "编辑学员异动表", "JZ-007", "teaching_quality", "student_transfer", "edit"),
    ("tq.dormitory.view", "查看宿舍统计表", "JZ-008", "teaching_quality", "dormitory", "view"),
    ("tq.dormitory.edit", "编辑宿舍统计表", "JZ-008", "teaching_quality", "dormitory", "edit"),
    ("tq.student_register.view", "查看学籍管理表", "JZ-009", "teaching_quality", "student_register", "view"),
    ("tq.student_register.edit", "编辑学籍管理表", "JZ-009", "teaching_quality", "student_register", "edit"),
    ("tq.class_employment.view", "查看后端班级就业明细", "JZ-010", "teaching_quality", "class_employment", "view"),
    ("tq.class_employment.edit", "编辑后端班级就业明细", "JZ-010", "teaching_quality", "class_employment", "edit"),
    ("tq.employment_plan.view", "查看就业期计划和监督表", "JZ-011", "teaching_quality", "employment_plan", "view"),
    ("tq.employment_plan.edit", "编辑就业期计划和监督表", "JZ-011", "teaching_quality", "employment_plan", "edit"),
    ("tq.strengthen_plan.view", "查看强化期计划和监督表", "JZ-012", "teaching_quality", "strengthen_plan", "view"),
    ("tq.strengthen_plan.edit", "编辑强化期计划和监督表", "JZ-012", "teaching_quality", "strengthen_plan", "edit"),
    ("tq.class_archive.view", "查看班档案表", "JZ-013", "teaching_quality", "class_archive", "view"),
    ("tq.class_archive.edit", "编辑班档案表", "JZ-013", "teaching_quality", "class_archive", "edit"),
    ("tq.thousand_points.view", "查看班千分制", "JZ-014", "teaching_quality", "thousand_points", "view"),
    ("tq.thousand_points.edit", "编辑班千分制", "JZ-014", "teaching_quality", "thousand_points", "edit"),
    ("tq.class_info.view", "查看班级情况表", "JZ-015", "teaching_quality", "class_info", "view"),
    ("tq.class_info.edit", "编辑班级情况表", "JZ-015", "teaching_quality", "class_info", "edit"),
    ("tq.transfer_application.view", "查看学员异动申请表", "JZ-016", "teaching_quality", "transfer_application", "view"),
    ("tq.transfer_application.edit", "编辑学员异动申请表", "JZ-016", "teaching_quality", "transfer_application", "edit"),
    ("tq.boarding_fee.view", "查看住宿费交款管理统计", "JZ-017", "teaching_quality", "boarding_fee", "view"),
    ("tq.boarding_fee.edit", "编辑住宿费交款管理统计", "JZ-017", "teaching_quality", "boarding_fee", "edit"),
    ("tq.enrollment_plan.view", "查看教质部口碑招生计划与执行统计", "JZ-018", "teaching_quality", "enrollment_plan", "view"),
    ("tq.enrollment_plan.edit", "编辑教质部口碑招生计划与执行统计", "JZ-018", "teaching_quality", "enrollment_plan", "edit"),
    ("tq.enrollment_key_results.view", "查看口碑招生关键点结果汇总", "JZ-019", "teaching_quality", "enrollment_key_results", "view"),
    ("tq.enrollment_key_results.edit", "编辑口碑招生关键点结果汇总", "JZ-019", "teaching_quality", "enrollment_key_results", "edit"),
    ("tq.activity_plan.view", "查看活动计划安排表", "JZ-020", "teaching_quality", "activity_plan", "view"),
    ("tq.activity_plan.edit", "编辑活动计划安排表", "JZ-020", "teaching_quality", "activity_plan", "edit"),
    ("tq.staff_interview.view", "查看教质部访谈记录表", "JZ-021", "teaching_quality", "staff_interview", "view"),
    ("tq.staff_interview.edit", "编辑教质部访谈记录表", "JZ-021", "teaching_quality", "staff_interview", "edit"),
    ("tq.staff_analysis.view", "查看员工功能分析表", "JZ-023", "teaching_quality", "staff_analysis", "view"),
    ("tq.staff_analysis.edit", "编辑员工功能分析表", "JZ-023", "teaching_quality", "staff_analysis", "edit"),
    ("tq.staff_kpi.view", "查看员工KPI计划表", "JZ-024", "teaching_quality", "staff_kpi", "view"),
    ("tq.staff_kpi.edit", "编辑员工KPI计划表", "JZ-024", "teaching_quality", "staff_kpi", "edit"),
    ("tq.staff_visit.view", "查看员工访谈表", "JZ-025", "teaching_quality", "staff_visit", "view"),
    ("tq.staff_visit.edit", "编辑员工访谈表", "JZ-025", "teaching_quality", "staff_visit", "edit"),
    ("tq.meeting.view", "查看教质部会议记录表", "JZ-026", "teaching_quality", "meeting", "view"),
    ("tq.meeting.edit", "编辑教质部会议记录表", "JZ-026", "teaching_quality", "meeting", "edit"),
    ("tq.standardization.view", "查看班主任标准化检查表", "JZ-027", "teaching_quality", "standardization", "view"),
    ("tq.standardization.edit", "编辑班主任标准化检查表", "JZ-027", "teaching_quality", "standardization", "edit"),
    ("tq.daily_work.view", "查看班主任日工单", "JZ-028", "teaching_quality", "daily_work", "view"),
    ("tq.daily_work.edit", "编辑班主任日工单", "JZ-028", "teaching_quality", "daily_work", "edit"),
    ("tq.salary_estimate.view", "查看后端班薪资预估表", "XJ-002", "teaching_quality", "salary_estimate", "view"),
    ("tq.salary_estimate.edit", "编辑后端班薪资预估表", "XJ-002", "teaching_quality", "salary_estimate", "edit"),
    ("tq.pressure_interview.view", "查看后端压力面试成绩表", "XJ-003", "teaching_quality", "pressure_interview", "view"),
    ("tq.pressure_interview.edit", "编辑后端压力面试成绩表", "XJ-003", "teaching_quality", "pressure_interview", "edit"),
    ("tq.pressure_interview_grading.view", "查看后端压力面试打分表", "XJ-004", "teaching_quality", "pressure_interview_grading", "view"),
    ("tq.pressure_interview_grading.edit", "编辑后端压力面试打分表", "XJ-004", "teaching_quality", "pressure_interview_grading", "edit"),
    ("tq.newbie_daily.view", "查看后端每日新生安排表", "XJ-005", "teaching_quality", "newbie_daily", "view"),
    ("tq.newbie_daily.edit", "编辑后端每日新生安排表", "XJ-005", "teaching_quality", "newbie_daily", "edit"),
    
    # ============ 市场部权限 ============
    ("marketing.annual_summary.view", "查看管理中心市场部年度汇总表", "SC-001", "marketing", "annual_summary", "view"),
    ("marketing.annual_summary.edit", "编辑管理中心市场部年度汇总表", "SC-001", "marketing", "annual_summary", "edit"),
    ("marketing.monthly_data.view", "查看市场部月度数据表", "SC-002", "marketing", "monthly_data", "view"),
    ("marketing.monthly_data.edit", "编辑市场部月度数据表", "SC-002", "marketing", "monthly_data", "edit"),
    ("marketing.sem_report.view", "查看市场部网推阶段业务汇报表", "SC-003a", "marketing", "sem_report", "view"),
    ("marketing.sem_report.edit", "编辑市场部网推阶段业务汇报表", "SC-003a", "marketing", "sem_report", "edit"),
    ("marketing.new_media_report.view", "查看市场部新媒体阶段业务汇报表", "SC-003b", "marketing", "new_media_report", "view"),
    ("marketing.new_media_report.edit", "编辑市场部新媒体阶段业务汇报表", "SC-003b", "marketing", "new_media_report", "edit"),
    ("marketing.new_media_daily.view", "查看市场部新媒体日度数据表", "SC-004", "marketing", "new_media_daily", "view"),
    ("marketing.new_media_daily.edit", "编辑市场部新媒体日度数据表", "SC-004", "marketing", "new_media_daily", "edit"),
    ("marketing.sem_daily.view", "查看市场部SEM日度数据表", "SC-005", "marketing", "sem_daily", "view"),
    ("marketing.sem_daily.edit", "编辑市场部SEM日度数据表", "SC-005", "marketing", "sem_daily", "edit"),
    ("marketing.partner_daily.view", "查看市场部网络合作伙伴日度数据表", "SC-006", "marketing", "partner_daily", "view"),
    ("marketing.partner_daily.edit", "编辑市场部网络合作伙伴日度数据表", "SC-006", "marketing", "partner_daily", "edit"),
    ("marketing.reputation_daily.view", "查看市场部口碑日度数据表", "SC-007", "marketing", "reputation_daily", "view"),
    ("marketing.reputation_daily.edit", "编辑市场部口碑日度数据表", "SC-007", "marketing", "reputation_daily", "edit"),
    ("marketing.editor_report.view", "查看市场部新媒体剪辑汇报表", "SC-008", "marketing", "editor_report", "view"),
    ("marketing.editor_report.edit", "编辑市场部新媒体剪辑汇报表", "SC-008", "marketing", "editor_report", "edit"),
    ("marketing.consultant_report.view", "查看市场部网络咨询师汇报表", "SC-009", "marketing", "consultant_report", "view"),
    ("marketing.consultant_report.edit", "编辑市场部网络咨询师汇报表", "SC-009", "marketing", "consultant_report", "edit"),
    ("marketing.business_progress.view", "查看市场部本月业务推进表", "SC-010", "marketing", "business_progress", "view"),
    ("marketing.business_progress.edit", "编辑市场部本月业务推进表", "SC-010", "marketing", "business_progress", "edit"),
    ("marketing.staff_analysis.view", "查看市场部全员功能分析", "SC-011", "marketing", "staff_analysis", "view"),
    ("marketing.staff_analysis.edit", "编辑市场部全员功能分析", "SC-011", "marketing", "staff_analysis", "edit"),
    ("marketing.annual_plan.view", "查看市场部年度网络计划表", "SC-012", "marketing", "annual_plan", "view"),
    ("marketing.annual_plan.edit", "编辑市场部年度网络计划表", "SC-012", "marketing", "annual_plan", "edit"),
    ("marketing.position_ratio.view", "查看市场部岗位配比表", "SC-013", "marketing", "position_ratio", "view"),
    ("marketing.position_ratio.edit", "编辑市场部岗位配比表", "SC-013", "marketing", "position_ratio", "edit"),
    ("marketing.hiring_summary.view", "查看市场部入职离职汇总表", "SC-014", "marketing", "hiring_summary", "view"),
    ("marketing.hiring_summary.edit", "编辑市场部入职离职汇总表", "SC-014", "marketing", "hiring_summary", "edit"),
    ("marketing.training.view", "查看市场部培训汇总表", "SC-015", "marketing", "training", "view"),
    ("marketing.training.edit", "编辑市场部培训汇总表", "SC-015", "marketing", "training", "edit"),
    ("marketing.partner_contacts.view", "查看市场部合作方联系信息", "SC-016", "marketing", "partner_contacts", "view"),
    ("marketing.partner_contacts.edit", "编辑市场部合作方联系信息", "SC-016", "marketing", "partner_contacts", "edit"),
    ("marketing.staff_interview.view", "查看市场部员工访谈记录表", "SC-017", "marketing", "staff_interview", "view"),
    ("marketing.staff_interview.edit", "编辑市场部员工访谈记录表", "SC-017", "marketing", "staff_interview", "edit"),
    ("marketing.meeting.view", "查看市场部会议记录表", "SC-018", "marketing", "meeting", "view"),
    ("marketing.meeting.edit", "编辑市场部会议记录表", "SC-018", "marketing", "meeting", "edit"),
    ("marketing.sentiment.view", "查看市场部新媒体账号舆情登记表", "SC-019", "marketing", "sentiment", "view"),
    ("marketing.sentiment.edit", "编辑市场部新媒体账号舆情登记表", "SC-019", "marketing", "sentiment", "edit"),
    
    # ============ 咨询部权限 ============
    ("consult.core_dashboard.view", "查看管理中心咨询部核心业务汇总", "ZX-001", "consult", "core_dashboard", "view"),
    ("consult.core_dashboard.edit", "编辑管理中心咨询部核心业务汇总", "ZX-001", "consult", "core_dashboard", "edit"),
    ("consult.media_dashboard.view", "查看校区各媒体来源数据看板", "ZX-002", "consult", "media_dashboard", "view"),
    ("consult.media_dashboard.edit", "编辑校区各媒体来源数据看板", "ZX-002", "consult", "media_dashboard", "edit"),
    ("consult.monthly_consultant.view", "查看校区年月表各咨询师", "ZX-003", "consult", "monthly_consultant", "view"),
    ("consult.monthly_consultant.edit", "编辑校区年月表各咨询师", "ZX-003", "consult", "monthly_consultant", "edit"),
    ("consult.conversion_rate.view", "查看网络转化率分析", "ZX-004", "consult", "conversion_rate", "view"),
    ("consult.conversion_rate.edit", "编辑网络转化率分析", "ZX-004", "consult", "conversion_rate", "edit"),
    ("consult.daily_summary.view", "查看当日汇总", "ZX-005", "consult", "daily_summary", "view"),
    ("consult.daily_summary.edit", "编辑当日汇总", "ZX-005", "consult", "daily_summary", "edit"),
    ("consult.daily_register.view", "查看日登记", "ZX-006", "consult", "daily_register", "view"),
    ("consult.daily_register.edit", "编辑日登记", "ZX-006", "consult", "daily_register", "edit"),
    ("consult.finance_income.view", "查看财务收入和退费", "ZX-007", "consult", "finance_income", "view"),
    ("consult.finance_income.edit", "编辑财务收入和退费", "ZX-007", "consult", "finance_income", "edit"),
    ("consult.hr_basic.view", "查看前端人力资源基础表", "ZX-008", "consult", "hr_basic", "view"),
    ("consult.hr_basic.edit", "编辑前端人力资源基础表", "ZX-008", "consult", "hr_basic", "edit"),
    ("consult.staff_analysis.view", "查看员工职数和功能分析", "ZX-009", "consult", "staff_analysis", "view"),
    ("consult.staff_analysis.edit", "编辑员工职数和功能分析", "ZX-009", "consult", "staff_analysis", "edit"),
    ("consult.channel_count.view", "查看咨询和渠道职数", "ZX-010", "consult", "channel_count", "view"),
    ("consult.channel_count.edit", "编辑咨询和渠道职数", "ZX-010", "consult", "channel_count", "edit"),
    ("consult.hiring_summary.view", "查看咨询部入职离职汇总表", "ZX-011", "consult", "hiring_summary", "view"),
    ("consult.hiring_summary.edit", "编辑咨询部入职离职汇总表", "ZX-011", "consult", "hiring_summary", "edit"),
    ("consult.staff_interview.view", "查看咨询部员工访谈记录表", "ZX-012", "consult", "staff_interview", "view"),
    ("consult.staff_interview.edit", "编辑咨询部员工访谈记录表", "ZX-012", "consult", "staff_interview", "edit"),
    ("consult.meeting.view", "查看咨询部会议记录表", "ZX-013", "consult", "meeting", "view"),
    ("consult.meeting.edit", "编辑咨询部会议记录表", "ZX-013", "consult", "meeting", "edit"),
    ("consult.phone_check.view", "查看电话标准化检查", "ZX-014", "consult", "phone_check", "view"),
    ("consult.phone_check.edit", "编辑电话标准化检查", "ZX-014", "consult", "phone_check", "edit"),
    ("consult.face_check.view", "查看当面标准化检查", "ZX-015", "consult", "face_check", "view"),
    ("consult.face_check.edit", "编辑当面标准化检查", "ZX-015", "consult", "face_check", "edit"),
    ("consult.training.view", "查看咨询部培训汇总表", "ZX-016", "consult", "training", "view"),
    ("consult.training.edit", "编辑咨询部培训汇总表", "ZX-016", "consult", "training", "edit"),
    # 导出审批
    ("consult.export.approve", "咨询量导出审批", "导出审批权限", "consult", "export", "approve"),
]


# ==================== 角色→权限映射（按权限划分表） ====================

def _build_academic_all(scope):
    """学术部全部权限"""
    return [(code, scope) for code, *_ in PERMISSIONS_FULL if code.startswith("academic.")]

def _build_tq_all(scope):
    """教质部全部权限"""
    return [(code, scope) for code, *_ in PERMISSIONS_FULL if code.startswith("tq.")]

def _build_marketing_all(scope):
    """市场部全部权限"""
    return [(code, scope) for code, *_ in PERMISSIONS_FULL if code.startswith("marketing.")]

def _build_consult_all(scope):
    """咨询部全部权限"""
    return [(code, scope) for code, *_ in PERMISSIONS_FULL if code.startswith("consult.")]

def _build_all_permissions(scope):
    """全部权限"""
    return [(code, scope) for code, *_ in PERMISSIONS_FULL]


# ---------- 学术部权限矩阵 ----------
# 董事长、学术总监：全部
ACADEMIC_CHAIRMAN = _build_academic_all("all")
ACADEMIC_DIRECTOR_PERMS = _build_academic_all("all")

# 校区校长/副校长：校区内（不含管理中心汇总XS-001）
ACADEMIC_PRINCIPAL = [(c, "campus") for c, *_ in PERMISSIONS_FULL 
                      if c.startswith("academic.") and c != "academic.core_dashboard.view" and c != "academic.core_dashboard.edit"]

# 后端校长/副校长：同校长（在学术部表中有权限）
ACADEMIC_BACKEND = ACADEMIC_PRINCIPAL.copy()

# 学术经理：同校长
ACADEMIC_MANAGER_PERMS = ACADEMIC_PRINCIPAL.copy()

# 学术副经理：同经理（不含 XS-001管理中心汇总、XS-032功能分析、XS-025业绩奖惩、XS-026课时汇总、XS-028访谈记录）
ACADEMIC_DEPUTY_PERMS = ACADEMIC_PRINCIPAL.copy()

# 学术教员：大部分view + 课时/KPI仅看自己 + 不含管理中心、功能分析、业绩奖惩、课时汇总、访谈记录
ACADEMIC_TEACHER_PERMS = []
for code, *_ in PERMISSIONS_FULL:
    if not code.startswith("academic."):
        continue
    # 排除管理中心汇总
    if code in ("academic.core_dashboard.view", "academic.core_dashboard.edit"):
        continue
    # 排除校区核心汇总
    if code in ("academic.campus_core_dashboard.view", "academic.campus_core_dashboard.edit"):
        continue
    # 教员不看功能分析、业绩奖惩、课时汇总、教员访谈
    if code in ("academic.teacher.analysis.view", "academic.teacher.analysis.edit",
                "academic.teacher.reward.view", "academic.teacher.reward.edit",
                "academic.teacher.hours_summary.view", "academic.teacher.hours_summary.edit",
                "academic.teacher.interview.view", "academic.teacher.interview.edit"):
        continue
    # 课时统计和KPI：仅看自己
    if code in ("academic.teacher.hours.view", "academic.teacher.kpi.view"):
        ACADEMIC_TEACHER_PERMS.append((code, "self"))
        continue
    # 日工单：自己
    if code in ("academic.teacher.daily.view", "academic.teacher.daily.edit"):
        ACADEMIC_TEACHER_PERMS.append((code, "self"))
        continue
    # 其余view权限：campus
    if code.endswith(".view"):
        ACADEMIC_TEACHER_PERMS.append((code, "campus"))
    elif code.endswith(".edit"):
        # 教员可以编辑班级数据
        if "class." in code:
            ACADEMIC_TEACHER_PERMS.append((code, "campus"))
        elif code in ("academic.satisfaction.edit", "academic.student.interview.edit"):
            ACADEMIC_TEACHER_PERMS.append((code, "campus"))

# ---------- 教质部权限矩阵 ----------
TQ_CHAIRMAN = _build_tq_all("all")
TQ_DIRECTOR = _build_tq_all("all")

TQ_PRINCIPAL = [(c, "campus") for c, *_ in PERMISSIONS_FULL 
                if c.startswith("tq.") and c != "tq.core_dashboard.view" and c != "tq.core_dashboard.edit"]

TQ_BACKEND = TQ_PRINCIPAL.copy()
TQ_MANAGER = TQ_PRINCIPAL.copy()

TQ_DEPUTY = [(c, s) for c, s in TQ_PRINCIPAL 
             if c not in ("tq.staff_analysis.view", "tq.staff_analysis.edit",
                          "tq.staff_visit.view", "tq.staff_visit.edit")]

TQ_CLASS_TEACHER = []
for code, *_ in PERMISSIONS_FULL:
    if not code.startswith("tq."):
        continue
    if code in ("tq.core_dashboard.view", "tq.core_dashboard.edit",
                "tq.campus_core_dashboard.view", "tq.campus_core_dashboard.edit",
                "tq.staff_analysis.view", "tq.staff_analysis.edit",
                "tq.staff_visit.view", "tq.staff_visit.edit"):
        continue
    if code in ("tq.staff_kpi.view",):
        TQ_CLASS_TEACHER.append((code, "self"))
        continue
    if code.endswith(".view"):
        TQ_CLASS_TEACHER.append((code, "campus"))
    elif code.endswith(".edit"):
        TQ_CLASS_TEACHER.append((code, "campus"))

# ---------- 市场部权限矩阵 ----------
MKT_CHAIRMAN = _build_marketing_all("all")
# 运营总监和市场部经理：全部
MKT_MANAGER = _build_marketing_all("all")
# 市场部副经理：全部
MKT_DEPUTY = _build_marketing_all("all")
# 市场部助理：不含年度汇总(001)、功能分析(011)、岗位配比(013)、入职离职(014)、访谈(017)
MKT_ASSISTANT = [(c, "all") for c, *_ in PERMISSIONS_FULL 
                 if c.startswith("marketing.") and c not in (
                     "marketing.annual_summary.view", "marketing.annual_summary.edit",
                     "marketing.staff_analysis.view", "marketing.staff_analysis.edit",
                     "marketing.position_ratio.view", "marketing.position_ratio.edit",
                     "marketing.hiring_summary.view", "marketing.hiring_summary.edit",
                     "marketing.staff_interview.view", "marketing.staff_interview.edit",
                 )]
# SEM/网推、网络咨询师主管、网络咨询师、新媒体剪辑：SC-003到SC-012 + SC-015到SC-019 (排除001,002,011,013,014,017)
MKT_STAFF = [(c, "all") for c, *_ in PERMISSIONS_FULL 
             if c.startswith("marketing.") and c not in (
                 "marketing.annual_summary.view", "marketing.annual_summary.edit",
                 "marketing.monthly_data.view", "marketing.monthly_data.edit",
                 "marketing.staff_analysis.view", "marketing.staff_analysis.edit",
                 "marketing.position_ratio.view", "marketing.position_ratio.edit",
                 "marketing.hiring_summary.view", "marketing.hiring_summary.edit",
                 "marketing.staff_interview.view", "marketing.staff_interview.edit",
             )]
# 平面设计师：SC-009, SC-015, SC-016, SC-017, SC-018, SC-019
MKT_DESIGNER = [(c, "all") for c in [
    "marketing.consultant_report.view",
    "marketing.training.view", "marketing.training.edit",
    "marketing.partner_contacts.view", "marketing.partner_contacts.edit",
    "marketing.meeting.view", "marketing.meeting.edit",
    "marketing.sentiment.view", "marketing.sentiment.edit",
]]

# ---------- 咨询部权限矩阵 ----------
CONSULT_CHAIRMAN = _build_consult_all("all")
# 运营总监、人资全员：ZX-001到003 全域
CONSULT_DIRECTOR = _build_consult_all("all")
# 校区校长/副校长：不含ZX-001,002
CONSULT_PRINCIPAL = [(c, "campus") for c, *_ in PERMISSIONS_FULL 
                     if c.startswith("consult.") and c not in (
                         "consult.core_dashboard.view", "consult.core_dashboard.edit",
                         "consult.media_dashboard.view", "consult.media_dashboard.edit",
                     )]
# 前端校长/副校长：同校区校长
CONSULT_FRONTEND = CONSULT_PRINCIPAL.copy()
# 分析规划师主管/经理：同校区校长但不含ZX-003(年月表各咨询师)、ZX-004(转化率) — 实际权限表显示有权限
CONSULT_SUPERVISOR = CONSULT_PRINCIPAL.copy()
# 分析规划师专员：ZX-005到ZX-016（不含001,002,003,004）
CONSULT_SPECIALIST = [(c, "campus") for c, *_ in PERMISSIONS_FULL 
                      if c.startswith("consult.") and c not in (
                          "consult.core_dashboard.view", "consult.core_dashboard.edit",
                          "consult.media_dashboard.view", "consult.media_dashboard.edit",
                          "consult.monthly_consultant.view", "consult.monthly_consultant.edit",
                          "consult.conversion_rate.view", "consult.conversion_rate.edit",
                      )]
# 分析规划师助理：同主管（ZX-003到ZX-016）
CONSULT_ASSISTANT = CONSULT_PRINCIPAL.copy()


ROLE_PERMISSIONS_FULL = {
    # 最高层 - 全部权限
    "chairman": _build_all_permissions("all"),
    "operation_director": _build_all_permissions("all"),
    "system_admin": _build_all_permissions("all"),
    "ai_developer": _build_all_permissions("all"),
    
    # 校区管理层
    "campus_principal": ACADEMIC_PRINCIPAL + TQ_PRINCIPAL + CONSULT_PRINCIPAL,
    "campus_vice_principal": ACADEMIC_PRINCIPAL + TQ_PRINCIPAL + CONSULT_PRINCIPAL,
    "frontend_principal": ACADEMIC_PRINCIPAL + TQ_PRINCIPAL + CONSULT_PRINCIPAL,
    "frontend_vice_principal": ACADEMIC_PRINCIPAL + TQ_PRINCIPAL + CONSULT_PRINCIPAL,
    "backend_principal": ACADEMIC_BACKEND + TQ_PRINCIPAL + CONSULT_PRINCIPAL,
    "backend_vice_principal": ACADEMIC_BACKEND + TQ_PRINCIPAL + CONSULT_PRINCIPAL,
    
    # 学术部
    "academic_director": ACADEMIC_DIRECTOR_PERMS + TQ_DIRECTOR,
    "academic_manager": ACADEMIC_MANAGER_PERMS,
    "academic_deputy_manager": ACADEMIC_DEPUTY_PERMS,
    "teacher": ACADEMIC_TEACHER_PERMS,
    
    # 教质部
    "teaching_quality_director": TQ_DIRECTOR,
    "teaching_quality_manager": TQ_MANAGER,
    "teaching_quality_deputy_manager": TQ_DEPUTY,
    "class_teacher": TQ_CLASS_TEACHER,
    
    # 市场部
    "marketing_manager": MKT_MANAGER,
    "marketing_deputy_manager": MKT_DEPUTY,
    "marketing_assistant": MKT_ASSISTANT,
    "sem_specialist": MKT_STAFF,
    "online_consultant_supervisor": MKT_STAFF,
    "online_consultant": MKT_STAFF,
    "new_media_editor": MKT_STAFF,
    "graphic_designer": MKT_DESIGNER,
    
    # 咨询部
    "consultant_supervisor": CONSULT_SUPERVISOR,
    "consultant_specialist": CONSULT_SPECIALIST,
    "consultant_assistant": CONSULT_ASSISTANT,
    
    # 渠道部 - 渠道校长/经理：同校区管理许可
    "channel_principal": CONSULT_PRINCIPAL,
    "channel_vice_principal": CONSULT_PRINCIPAL,
    "channel_manager": CONSULT_PRINCIPAL,
    "channel_hr": CONSULT_SPECIALIST,
    "channel_new_media": CONSULT_SPECIALIST,
    
    # 财务部
    "finance_director": CONSULT_DIRECTOR,
    "finance_specialist": CONSULT_SPECIALIST,
    
    # 人资
    "hr_director": CONSULT_DIRECTOR,
    "hr_supervisor": CONSULT_DIRECTOR,
    "hr_specialist": CONSULT_DIRECTOR,
    
    # 运营部专员
    "operation_specialist": CONSULT_DIRECTOR,
}


# ==================== 执行函数 ====================

def step1_delete_unwanted_users(db: Session):
    """删除不需要登录系统的用户"""
    print("\n=== Step 1: 删除不需要登录系统的用户 ===")
    deleted = 0
    for pos in POSITIONS_TO_DELETE:
        users = db.query(User).filter(User.position == pos).all()
        for u in users:
            print(f"  删除: {u.real_name} ({u.position}) - {u.campus}")
            # 先删除 user_roles
            db.query(UserRole).filter(UserRole.user_id == u.user_id).delete()
            db.delete(u)
            deleted += 1
    db.commit()
    print(f"  共删除 {deleted} 个用户")


def step2_normalize_positions(db: Session):
    """规范化职位名称"""
    print("\n=== Step 2: 规范化职位名称 ===")
    updated = 0
    users = db.query(User).all()
    for u in users:
        # 先应用通用映射
        if u.position in POSITION_NORMALIZE:
            old = u.position
            u.position = POSITION_NORMALIZE[u.position]
            print(f"  职位规范: {u.real_name} {old} → {u.position}")
            updated += 1
        
        # 部门规范化
        if u.department in DEPARTMENT_NORMALIZE:
            old_dept = u.department
            u.department = DEPARTMENT_NORMALIZE[u.department]
            if old_dept != u.department:
                print(f"  部门规范: {u.real_name} {old_dept} → {u.department}")
        
        # legacy role 更新
        if u.position:
            new_role = get_legacy_role(u.position)
            if u.role != new_role:
                old_role = u.role
                u.role = new_role
                # 只打印变化的
    
    db.commit()
    print(f"  共更新 {updated} 个职位")


def step3_apply_overrides(db: Session):
    """应用个别用户的覆盖修正"""
    print("\n=== Step 3: 应用个别用户修正 ===")
    applied = 0
    for real_name, overrides in USER_OVERRIDES.items():
        users = db.query(User).filter(User.real_name == real_name).all()
        if not users:
            # 特殊case: 闫娇/闫娇娇
            if real_name == "闫娇":
                users = db.query(User).filter(User.real_name == "闫娇娇").all()
        if not users:
            print(f"  ⚠ 未找到用户: {real_name}")
            continue
        for u in users:
            changes = []
            for field, value in overrides.items():
                if field == "real_name":
                    if u.real_name != value:
                        changes.append(f"姓名 {u.real_name}→{value}")
                        u.real_name = value
                elif field == "department":
                    if u.department != value:
                        changes.append(f"部门 {u.department}→{value}")
                        u.department = value
                elif field == "position":
                    if u.position != value:
                        changes.append(f"职位 {u.position}→{value}")
                        u.position = value
                elif field == "campus":
                    if u.campus != value:
                        changes.append(f"校区 {u.campus}→{value}")
                        u.campus = value
                elif field == "role":
                    if u.role != value:
                        changes.append(f"角色 {u.role}→{value}")
                        u.role = value
            if changes:
                print(f"  更新: {u.real_name} - {', '.join(changes)}")
                applied += 1
    
    db.commit()
    print(f"  共应用 {applied} 个修正")


def step4_insert_new_users(db: Session):
    """插入新员工"""
    print("\n=== Step 4: 插入新员工 ===")
    inserted = 0
    skipped = 0
    
    for campus, department, position, real_name in NEW_EMPLOYEES:
        # 检查是否已存在
        existing = db.query(User).filter(User.real_name == real_name).first()
        if existing:
            # 已存在，确保信息正确
            changed = False
            if existing.campus != campus:
                existing.campus = campus
                changed = True
            if existing.department != department:
                existing.department = department
                changed = True
            if existing.position != position:
                existing.position = position
                changed = True
            if existing.status != "ACTIVE":
                existing.status = "ACTIVE"
                changed = True
            new_role = get_legacy_role(position)
            if existing.role != new_role:
                existing.role = new_role
                changed = True
            if changed:
                print(f"  更新: {real_name} ({campus} {department} {position})")
            else:
                skipped += 1
            continue
        
        # 生成用户名
        username = name_to_username(real_name)
        # 检查用户名重复
        counter = 1
        base_username = username
        while db.query(User).filter(User.username == username).first():
            counter += 1
            username = f"{base_username}{counter}"
        
        legacy_role = get_legacy_role(position)
        is_super = legacy_role == "ADMIN"
        
        new_user = User(
            username=username,
            password_hash=DEFAULT_PASSWORD_HASH,
            real_name=real_name,
            department=department,
            position=position,
            campus=campus,
            role=legacy_role,
            status="ACTIVE",
            is_superuser=is_super,
        )
        db.add(new_user)
        inserted += 1
        print(f"  新增: {real_name} ({username}) - {campus} {department} {position}")
    
    db.commit()
    print(f"  共新增 {inserted} 个用户, 跳过 {skipped} 个已存在")


def step5_init_roles(db: Session):
    """初始化/更新所有角色"""
    print("\n=== Step 5: 初始化角色 ===")
    created = 0
    updated = 0
    
    for code, name, description in ROLES_FULL:
        existing = db.query(Role).filter(Role.code == code).first()
        if existing:
            existing.name = name
            existing.description = description
            existing.is_system = True
            existing.is_active = True
            updated += 1
        else:
            role = Role(
                code=code,
                name=name,
                description=description,
                is_system=True,
                is_active=True,
            )
            db.add(role)
            created += 1
    
    db.commit()
    print(f"  角色: 创建 {created} 个, 更新 {updated} 个")


def step6_init_permissions(db: Session):
    """初始化/更新所有权限"""
    print("\n=== Step 6: 初始化权限 ===")
    created = 0
    updated = 0
    
    for code, name, description, module, resource, action in PERMISSIONS_FULL:
        existing = db.query(Permission).filter(Permission.code == code).first()
        if existing:
            existing.name = name
            existing.description = description
            existing.module = module
            existing.resource = resource
            existing.action = action
            existing.is_system = True
            existing.is_active = True
            updated += 1
        else:
            permission = Permission(
                code=code,
                name=name,
                description=description,
                module=module,
                resource=resource,
                action=action,
                is_system=True,
                is_active=True,
            )
            db.add(permission)
            created += 1
    
    db.commit()
    print(f"  权限: 创建 {created} 个, 更新 {updated} 个")


def step7_init_role_permissions(db: Session):
    """初始化角色-权限关联"""
    print("\n=== Step 7: 初始化角色-权限关联 ===")
    
    # 清除旧数据
    db.query(RolePermission).delete()
    db.commit()
    
    roles = {r.code: r for r in db.query(Role).all()}
    permissions = {p.code: p for p in db.query(Permission).all()}
    
    created = 0
    errors = []
    
    for role_code, perm_list in ROLE_PERMISSIONS_FULL.items():
        role = roles.get(role_code)
        if not role:
            errors.append(f"角色不存在: {role_code}")
            continue
        
        seen = set()  # 去重
        for perm_code, data_scope in perm_list:
            if perm_code in seen:
                continue
            seen.add(perm_code)
            
            permission = permissions.get(perm_code)
            if not permission:
                errors.append(f"权限不存在: {perm_code}")
                continue
            
            rp = RolePermission(
                role_id=role.role_id,
                permission_id=permission.permission_id,
                data_scope=data_scope,
            )
            db.add(rp)
            created += 1
    
    db.commit()
    
    if errors:
        unique_errors = list(set(errors))
        print(f"  ⚠ {len(unique_errors)} 个警告:")
        for e in unique_errors[:10]:
            print(f"    - {e}")
    
    print(f"  角色-权限关联: 创建 {created} 个")


def step8_auto_assign_roles(db: Session):
    """自动分配RBAC角色"""
    print("\n=== Step 8: 自动分配RBAC角色 ===")
    
    # 清除旧的 user_roles
    db.query(UserRole).delete()
    db.commit()
    
    roles = {r.code: r for r in db.query(Role).all()}
    users = db.query(User).filter(User.status == "ACTIVE").all()
    
    assigned = 0
    unmatched = []
    
    for user in users:
        if not user.position:
            unmatched.append(user.real_name)
            continue
        
        role_code = POSITION_TO_ROLE_CODE.get(user.position)
        if not role_code:
            unmatched.append(f"{user.real_name}({user.position})")
            continue
        
        role = roles.get(role_code)
        if not role:
            unmatched.append(f"{user.real_name}({user.position}→{role_code} missing)")
            continue
        
        user_role = UserRole(
            user_id=user.user_id,
            role_id=role.role_id,
        )
        db.add(user_role)
        assigned += 1
    
    db.commit()
    
    if unmatched:
        print(f"  ⚠ {len(unmatched)} 个未匹配:")
        for name in unmatched:
            print(f"    - {name}")
    
    print(f"  自动分配角色: {assigned} 个")


def step9_fix_legacy_roles(db: Session):
    """修复所有用户的 legacy role 字段和 is_superuser"""
    print("\n=== Step 9: 修复legacy角色和超级用户标记 ===")
    updated = 0
    users = db.query(User).all()
    for u in users:
        if not u.position:
            continue
        new_role = get_legacy_role(u.position)
        new_super = new_role == "ADMIN"
        changed = False
        if u.role != new_role:
            u.role = new_role
            changed = True
        if u.is_superuser != new_super:
            u.is_superuser = new_super
            changed = True
        if changed:
            updated += 1
    
    db.commit()
    print(f"  更新 {updated} 个用户的legacy角色/超级用户标记")


def print_summary(db: Session):
    """打印汇总信息"""
    print("\n" + "=" * 60)
    print("=== 系统汇总 ===")
    print("=" * 60)
    
    total_users = db.query(User).filter(User.status == "ACTIVE").count()
    print(f"\n活跃用户总数: {total_users}")
    
    print("\n各校区用户数:")
    from sqlalchemy import func
    campus_stats = db.query(
        User.campus, func.count(User.user_id)
    ).filter(User.status == "ACTIVE").group_by(User.campus).order_by(User.campus).all()
    for campus, count in campus_stats:
        print(f"  {campus}: {count}")
    
    print("\n角色-权限统计:")
    roles = db.query(Role).order_by(Role.role_id).all()
    for role in roles:
        rp_count = db.query(RolePermission).filter(RolePermission.role_id == role.role_id).count()
        ur_count = db.query(UserRole).filter(UserRole.role_id == role.role_id).count()
        if rp_count > 0 or ur_count > 0:
            print(f"  {role.name}({role.code}): {rp_count}个权限, {ur_count}个用户")
    
    perm_count = db.query(Permission).count()
    rp_count = db.query(RolePermission).count()
    print(f"\n权限总数: {perm_count}")
    print(f"角色-权限关联总数: {rp_count}")


def main():
    print("=" * 60)
    print("用户与RBAC权限体系全面更新")
    print("=" * 60)
    
    db = SessionLocal()
    try:
        step1_delete_unwanted_users(db)
        step2_normalize_positions(db)
        step3_apply_overrides(db)
        step4_insert_new_users(db)
        step5_init_roles(db)
        step6_init_permissions(db)
        step7_init_role_permissions(db)
        step8_auto_assign_roles(db)
        step9_fix_legacy_roles(db)
        print_summary(db)
        
        print("\n" + "=" * 60)
        print("✅ 用户与权限体系更新完成！")
        print("=" * 60)
        
    except Exception as e:
        db.rollback()
        print(f"\n❌ 更新失败: {e}")
        import traceback
        traceback.print_exc()
        return 1
    finally:
        db.close()
    
    return 0


if __name__ == "__main__":
    exit(main())
