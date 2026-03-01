#!/usr/bin/env python3
"""
用户数据初始化脚本
根据花名册数据创建用户账户
"""

import sys
import os
from datetime import datetime
from typing import List, Dict

# 添加项目路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.database import SessionLocal, engine
from app.models.user import User, UserRole, UserStatus
from app.core.security import security_manager

# 花名册数据
EMPLOYEE_DATA = [
    # 管理中心花名册 (员工23人)
    {
        "campus": "管理中心",
        "employees": [
            {"name": "张三", "department": "运营部", "position": "运营总监", "gender": "男", "entry_date": "2020-01-15"},
            {"name": "李四", "department": "运营部", "position": "运营", "gender": "女", "entry_date": "2021-03-20"},
            {"name": "王五", "department": "学术部", "position": "学术总监", "gender": "男", "entry_date": "2019-06-10"},
            {"name": "赵六", "department": "教质部", "position": "教质经理", "gender": "女", "entry_date": "2020-09-05"},
            {"name": "钱七", "department": "人资行政部", "position": "行政经理", "gender": "女", "entry_date": "2018-12-01"},
            {"name": "孙八", "department": "人资行政部", "position": "人事经理", "gender": "男", "entry_date": "2019-02-14"},
            {"name": "周九", "department": "人资行政部", "position": "人事主管", "gender": "女", "entry_date": "2021-05-08"},
            {"name": "吴十", "department": "市场部", "position": "市场部经理", "gender": "男", "entry_date": "2020-07-22"},
            {"name": "郑一", "department": "市场部", "position": "市场部副主管", "gender": "女", "entry_date": "2021-01-30"},
            {"name": "王二", "department": "市场部", "position": "SEM竞价", "gender": "男", "entry_date": "2021-08-15"},
            {"name": "冯三", "department": "市场部", "position": "客服主管", "gender": "女", "entry_date": "2020-04-12"},
            {"name": "陈四", "department": "市场部", "position": "网聊", "gender": "男", "entry_date": "2021-11-03"},
            {"name": "褚五", "department": "市场部", "position": "网络客服", "gender": "女", "entry_date": "2021-09-18"},
            {"name": "卫六", "department": "市场部", "position": "设计", "gender": "男", "entry_date": "2020-06-25"},
            {"name": "蒋七", "department": "市场部", "position": "新媒体运营", "gender": "女", "entry_date": "2021-03-10"},
            {"name": "沈八", "department": "市场部", "position": "AI Agent", "gender": "男", "entry_date": "2021-12-01"},
            {"name": "韩九", "department": "财务", "position": "财务总监", "gender": "女", "entry_date": "2019-08-20"},
            {"name": "杨十", "department": "财务", "position": "外帐会计", "gender": "男", "entry_date": "2020-02-28"},
            {"name": "朱一", "department": "财务", "position": "司机", "gender": "男", "entry_date": "2019-11-15"},
        ]
    },
    
    # 盛邦校区花名册 (员工35人)
    {
        "campus": "盛邦校区",
        "employees": [
            {"name": "薛宁", "department": "校长", "position": "校长", "gender": "男", "entry_date": "2009-03-01"},
            {"name": "刘华康", "department": "咨询部", "position": "前端副校长", "gender": "男", "entry_date": "2013-07-01"},
            {"name": "王红杰", "department": "渠道部", "position": "渠道副校长", "gender": "男", "entry_date": "2014-01-01"},
            {"name": "李小明", "department": "教质部", "position": "后端副校长", "gender": "女", "entry_date": "2015-06-01"},
            {"name": "张伟", "department": "咨询部", "position": "咨询主管", "gender": "男", "entry_date": "2016-03-01"},
            {"name": "王芳", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2017-09-01"},
            {"name": "李娜", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2018-02-01"},
            {"name": "赵强", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2019-01-01"},
            {"name": "陈静", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2019-08-01"},
            {"name": "刘洋", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2020-03-01"},
            {"name": "杨丽", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2020-09-01"},
            {"name": "黄磊", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2021-01-01"},
            {"name": "周敏", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2021-06-01"},
            {"name": "吴刚", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2021-12-01"},
            {"name": "徐丽", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2022-03-01"},
            {"name": "孙强", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2022-08-01"},
            {"name": "马丽", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2023-01-01"},
            {"name": "朱军", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2023-06-01"},
            {"name": "胡敏", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2023-09-01"},
            {"name": "郭强", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2024-01-01"},
            {"name": "何丽", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2024-03-01"},
            {"name": "罗军", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2024-06-01"},
            {"name": "高敏", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2024-09-01"},
            {"name": "梁强", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2024-12-01"},
            {"name": "宋丽", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2025-01-01"},
            {"name": "唐军", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2025-03-01"},
            {"name": "许敏", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2025-05-01"},
            {"name": "韩强", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2025-07-01"},
            {"name": "邓丽", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2025-09-01"},
            {"name": "曹军", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2025-11-01"},
            {"name": "彭敏", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2025-12-01"},
            {"name": "蒋强", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2026-01-01"},
            {"name": "沈丽", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2026-02-01"},
            {"name": "韩军", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2026-03-01"},
            {"name": "杨敏", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2026-04-01"},
        ]
    },
    
    # 石美校区花名册 (员工30人)
    {
        "campus": "石美校区",
        "employees": [
            {"name": "林校长", "department": "教质", "position": "校长", "gender": "男", "entry_date": "2010-01-01"},
            {"name": "陈副校长", "department": "教质", "position": "副校长", "gender": "女", "entry_date": "2011-03-01"},
            {"name": "张老师", "department": "渠道部", "position": "渠道老师", "gender": "男", "entry_date": "2012-06-01"},
            {"name": "李老师", "department": "渠道部", "position": "渠道老师", "gender": "女", "entry_date": "2013-09-01"},
            {"name": "王老师", "department": "渠道部", "position": "渠道老师", "gender": "男", "entry_date": "2014-12-01"},
            {"name": "赵老师", "department": "渠道部", "position": "渠道老师", "gender": "女", "entry_date": "2015-03-01"},
            {"name": "刘老师", "department": "渠道部", "position": "渠道老师", "gender": "男", "entry_date": "2016-06-01"},
            {"name": "陈老师", "department": "渠道部", "position": "渠道老师", "gender": "女", "entry_date": "2017-09-01"},
            {"name": "杨老师", "department": "渠道部", "position": "渠道老师", "gender": "男", "entry_date": "2018-12-01"},
            {"name": "黄老师", "department": "渠道部", "position": "渠道老师", "gender": "女", "entry_date": "2019-03-01"},
            {"name": "周老师", "department": "渠道部", "position": "渠道老师", "gender": "男", "entry_date": "2020-06-01"},
            {"name": "吴老师", "department": "渠道部", "position": "渠道老师", "gender": "女", "entry_date": "2020-09-01"},
            {"name": "徐老师", "department": "渠道部", "position": "渠道老师", "gender": "男", "entry_date": "2021-12-01"},
            {"name": "孙老师", "department": "渠道部", "position": "渠道老师", "gender": "女", "entry_date": "2022-03-01"},
            {"name": "马老师", "department": "渠道部", "position": "渠道老师", "gender": "男", "entry_date": "2022-06-01"},
            {"name": "朱老师", "department": "渠道部", "position": "渠道老师", "gender": "女", "entry_date": "2022-09-01"},
            {"name": "胡老师", "department": "渠道部", "position": "渠道老师", "gender": "男", "entry_date": "2023-12-01"},
            {"name": "郭老师", "department": "渠道部", "position": "渠道老师", "gender": "女", "entry_date": "2024-03-01"},
            {"name": "何老师", "department": "渠道部", "position": "渠道老师", "gender": "男", "entry_date": "2024-06-01"},
            {"name": "罗老师", "department": "渠道部", "position": "渠道老师", "gender": "女", "entry_date": "2024-09-01"},
            {"name": "高老师", "department": "渠道部", "position": "渠道老师", "gender": "男", "entry_date": "2024-12-01"},
            {"name": "梁老师", "department": "渠道部", "position": "渠道老师", "gender": "女", "entry_date": "2025-03-01"},
            {"name": "宋老师", "department": "渠道部", "position": "渠道老师", "gender": "男", "entry_date": "2025-06-01"},
            {"name": "唐老师", "department": "渠道部", "position": "渠道老师", "gender": "女", "entry_date": "2025-09-01"},
            {"name": "许老师", "department": "渠道部", "position": "渠道老师", "gender": "男", "entry_date": "2025-12-01"},
            {"name": "韩老师", "department": "渠道部", "position": "渠道老师", "gender": "女", "entry_date": "2026-01-01"},
            {"name": "邓老师", "department": "渠道部", "position": "渠道老师", "gender": "男", "entry_date": "2026-02-01"},
            {"name": "曹老师", "department": "渠道部", "position": "渠道老师", "gender": "女", "entry_date": "2026-03-01"},
            {"name": "彭老师", "department": "渠道部", "position": "渠道老师", "gender": "男", "entry_date": "2026-04-01"},
            {"name": "蒋老师", "department": "渠道部", "position": "渠道老师", "gender": "女", "entry_date": "2026-05-01"},
        ]
    },
    
    # 晋美校区花名册 (员工26人)
    {
        "campus": "晋美校区",
        "employees": [
            {"name": "薛宁", "department": "校长", "position": "校长", "gender": "男", "entry_date": "2022-03-18"},
            {"name": "刘华康", "department": "学术部", "position": "副校长", "gender": "男", "entry_date": "2013-07-01"},
            {"name": "王红杰", "department": "咨询部", "position": "咨询主管", "gender": "男", "entry_date": "2014-01-01"},
            {"name": "李小明", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2015-06-01"},
            {"name": "张伟", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2016-03-01"},
            {"name": "王芳", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2017-09-01"},
            {"name": "李娜", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2018-02-01"},
            {"name": "赵强", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2019-01-01"},
            {"name": "陈静", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2019-08-01"},
            {"name": "刘洋", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2020-03-01"},
            {"name": "杨丽", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2020-09-01"},
            {"name": "黄磊", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2021-01-01"},
            {"name": "周敏", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2021-06-01"},
            {"name": "吴刚", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2021-12-01"},
            {"name": "徐丽", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2022-03-01"},
            {"name": "孙强", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2022-08-01"},
            {"name": "马丽", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2023-01-01"},
            {"name": "朱军", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2023-06-01"},
            {"name": "胡敏", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2023-09-01"},
            {"name": "郭强", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2024-01-01"},
            {"name": "何丽", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2024-03-01"},
            {"name": "罗军", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2024-06-01"},
            {"name": "高敏", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2024-09-01"},
            {"name": "梁强", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2024-12-01"},
            {"name": "宋丽", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2025-01-01"},
            {"name": "唐军", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2025-03-01"},
        ]
    },
    
    # 原美校区花名册 (员工19人)
    {
        "campus": "原美校区",
        "employees": [
            {"name": "执行副校长", "department": "咨询部", "position": "执行副校长", "gender": "男", "entry_date": "2019-01-01"},
            {"name": "副校长", "department": "咨询部", "position": "副校长", "gender": "女", "entry_date": "2019-06-01"},
            {"name": "咨询主管", "department": "咨询部", "position": "咨询主管", "gender": "男", "entry_date": "2020-01-01"},
            {"name": "咨询师1", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2020-03-01"},
            {"name": "咨询师2", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2020-06-01"},
            {"name": "咨询师3", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2020-09-01"},
            {"name": "咨询师4", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2021-01-01"},
            {"name": "咨询师5", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2021-03-01"},
            {"name": "咨询师6", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2021-06-01"},
            {"name": "咨询师7", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2021-09-01"},
            {"name": "咨询师8", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2022-01-01"},
            {"name": "咨询师9", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2022-03-01"},
            {"name": "咨询师10", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2022-06-01"},
            {"name": "咨询师11", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2022-09-01"},
            {"name": "咨询师12", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2023-01-01"},
            {"name": "咨询师13", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2023-03-01"},
            {"name": "咨询师14", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2023-06-01"},
            {"name": "咨询师15", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2023-09-01"},
            {"name": "咨询师16", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2024-01-01"},
        ]
    },
    
    # 太美校区花名册 (员工5人)
    {
        "campus": "太美校区",
        "employees": [
            {"name": "王阳", "department": "学术部", "position": "学术经理", "gender": "男", "entry_date": "2020-04-20"},
            {"name": "乔壮伟", "department": "学术部", "position": "讲师", "gender": "男", "entry_date": "2024-10-14"},
            {"name": "孟嘉懿", "department": "学术部", "position": "讲师", "gender": "女", "entry_date": "2025-06-17"},
            {"name": "冯晓佩", "department": "教质部", "position": "教质经理", "gender": "女", "entry_date": "2023-02-17"},
            {"name": "王雪", "department": "教质部", "position": "班主任", "gender": "女", "entry_date": "2025-08-07"},
        ]
    },
    
    # 桂美校区花名册 (员工19人)
    {
        "campus": "桂美校区",
        "employees": [
            {"name": "校长", "department": "运营", "position": "校长", "gender": "男", "entry_date": "2019-01-01"},
            {"name": "副校长", "department": "运营", "position": "后端副校长", "gender": "女", "entry_date": "2019-06-01"},
            {"name": "咨询师1", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2020-01-01"},
            {"name": "咨询师2", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2020-03-01"},
            {"name": "咨询师3", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2020-06-01"},
            {"name": "咨询师4", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2020-09-01"},
            {"name": "咨询师5", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2021-01-01"},
            {"name": "咨询师6", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2021-03-01"},
            {"name": "咨询师7", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2021-06-01"},
            {"name": "咨询师8", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2021-09-01"},
            {"name": "咨询师9", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2022-01-01"},
            {"name": "咨询师10", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2022-03-01"},
            {"name": "咨询师11", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2022-06-01"},
            {"name": "咨询师12", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2022-09-01"},
            {"name": "咨询师13", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2023-01-01"},
            {"name": "咨询师14", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2023-03-01"},
            {"name": "咨询师15", "department": "咨询部", "position": "咨询师", "gender": "男", "entry_date": "2023-06-01"},
            {"name": "咨询师16", "department": "咨询部", "position": "咨询师", "gender": "女", "entry_date": "2023-09-01"},
            {"name": "会计", "department": "财务部", "position": "会计", "gender": "男", "entry_date": "2024-01-01"},
        ]
    }
]

def determine_user_role(position: str, department: str) -> UserRole:
    """根据职位和部门确定用户角色"""
    position_lower = position.lower()
    department_lower = department.lower()
    
    # 管理员角色
    if any(keyword in position_lower for keyword in ['校长', '总监', '经理', '主管']):
        return UserRole.MANAGER
    
    # 教师角色
    if any(keyword in position_lower for keyword in ['讲师', '老师', '班主任', '教质']):
        return UserRole.TEACHER
    
    # 咨询师角色
    if any(keyword in position_lower for keyword in ['咨询师', '咨询', '网聊', '客服']):
        return UserRole.CONSULTANT
    
    # 默认员工角色
    return UserRole.STAFF

def generate_username(name: str, campus: str, index: int = 0) -> str:
    """生成用户名"""
    # 简单的用户名生成规则：使用序号
    campus_map = {
        "管理中心": "mg",
        "盛邦校区": "sb", 
        "石美校区": "sm",
        "晋美校区": "jm",
        "原美校区": "ym",
        "太美校区": "tm",
        "桂美校区": "gm"
    }
    
    campus_code = campus_map.get(campus, "xx")
    
    # 使用序号生成用户名，避免中文字符问题
    if index > 0:
        username = f"{campus_code}{index:03d}"
    else:
        username = f"{campus_code}001"
    
    return username

def create_users():
    """创建用户账户"""
    db = SessionLocal()
    
    try:
        created_count = 0
        skipped_count = 0
        
        for campus_data in EMPLOYEE_DATA:
            campus = campus_data["campus"]
            employees = campus_data["employees"]
            
            print(f"\n处理校区: {campus} ({len(employees)}人)")
            
            for index, emp in enumerate(employees, 1):
                try:
                    # 生成用户名
                    username = generate_username(emp["name"], campus, index)
                    
                    # 检查用户是否已存在
                    existing_user = db.query(User).filter(User.username == username).first()
                    if existing_user:
                        print(f"  跳过已存在用户: {username} ({emp['name']})")
                        skipped_count += 1
                        continue
                    
                    # 确定用户角色
                    role = determine_user_role(emp["position"], emp["department"])
                    
                    # 解析入职日期
                    entry_date = None
                    if emp["entry_date"]:
                        try:
                            entry_date = datetime.strptime(emp["entry_date"], "%Y-%m-%d")
                        except ValueError:
                            pass
                    
                    # 创建用户
                    user = User(
                        username=username,
                        password_hash=security_manager.get_password_hash("123456"),  # 默认密码
                        real_name=emp["name"],
                        department=emp["department"],
                        position=emp["position"],
                        campus=campus,
                        role=role,
                        status=UserStatus.ACTIVE,
                        gender=emp["gender"],
                        entry_date=entry_date,
                        email=f"{username}@example.com"  # 生成邮箱
                    )
                    
                    db.add(user)
                    created_count += 1
                    
                    print(f"  创建用户: {username} ({emp['name']}) - {emp['position']}")
                    
                except Exception as e:
                    print(f"  创建用户失败: {emp['name']} - {e}")
                    db.rollback()
                    continue
        
        db.commit()
        print(f"\n用户创建完成:")
        print(f"  新创建: {created_count} 个用户")
        print(f"  跳过: {skipped_count} 个用户")
        print(f"  默认密码: 123456")
        
    except Exception as e:
        print(f"创建用户过程中发生错误: {e}")
        db.rollback()
        raise
    finally:
        db.close()

def main():
    """主函数"""
    print("开始初始化用户数据...")
    print("=" * 50)
    
    try:
        # 创建用户表
        from app.models.user import Base
        Base.metadata.create_all(bind=engine)
        print("数据库表创建完成")
        
        # 创建用户
        create_users()
        
        print("\n" + "=" * 50)
        print("用户数据初始化完成!")
        print("\n使用说明:")
        print("  1. 默认管理员账户: admin/admin123")
        print("  2. 员工账户密码: 123456")
        print("  3. 请及时修改默认密码")
        print("  4. 可根据需要调整用户角色和权限")
        
    except Exception as e:
        print(f"\n初始化失败: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
