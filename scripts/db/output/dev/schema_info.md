# 数据库Schema信息文档

**数据库**: qmjy

**导出时间**: 2026-02-07T18:20:20.972552

**数据库版本**: PostgreSQL 17.7 on x86_64-windows, compiled by msvc-19.44.35221, 64-bit

**编码**: UTF8


## 目录

- [public](#public)
  - [campus_info](#public-campus_info)
  - [log_resources](#public-log_resources)
  - [logs](#public-logs)
  - [permissions](#public-permissions)
  - [role_permissions](#public-role_permissions)
  - [roles](#public-roles)
  - [user_roles](#public-user_roles)
  - [user_sessions](#public-user_sessions)
  - [users](#public-users)
- [academic](#academic)
  - [academic_position_analysis_summary](#academic-academic_position_analysis_summary)
  - [campus_academic_courseware_writing_summary_v2](#academic-campus_academic_courseware_writing_summary_v2)
  - [campus_academic_enterprise_survey_summary_v2](#academic-campus_academic_enterprise_survey_summary_v2)
  - [campus_academic_network_survey_summary_v2](#academic-campus_academic_network_survey_summary_v2)
  - [campus_academic_onboarding_offboarding_summary](#academic-campus_academic_onboarding_offboarding_summary)
  - [campus_academic_questionbank_writing_summary_v2](#academic-campus_academic_questionbank_writing_summary_v2)
  - [campus_academic_staff_performance_reward](#academic-campus_academic_staff_performance_reward)
  - [campus_academic_teacher_staffing_ratio](#academic-campus_academic_teacher_staffing_ratio)
  - [campus_academic_training_plan_summary](#academic-campus_academic_training_plan_summary)
  - [campus_project_plans](#academic-campus_project_plans)
  - [campus_staff_function_analysis](#academic-campus_staff_function_analysis)
  - [class_assignment_grades](#academic-class_assignment_grades)
  - [class_exam_scores](#academic-class_exam_scores)
  - [manager_function_evaluation](#academic-manager_function_evaluation)
  - [new_student_arrangements](#academic-new_student_arrangements)
  - [new_student_loss_detail](#academic-new_student_loss_detail)
  - [press_interview_header_configs](#academic-press_interview_header_configs)
  - [press_interview_scores](#academic-press_interview_scores)
  - [project_grade_registers](#academic-project_grade_registers)
  - [reputation_key_point_details](#academic-reputation_key_point_details)
  - [reputation_self_checks](#academic-reputation_self_checks)
  - [salary_predictions](#academic-salary_predictions)
  - [student_interview_records](#academic-student_interview_records)
  - [student_satisfaction_details](#academic-student_satisfaction_details)
  - [teacher_hour_monthly_stats](#academic-teacher_hour_monthly_stats)
  - [teacher_kpi_assessments](#academic-teacher_kpi_assessments)
  - [teacher_kpi_results](#academic-teacher_kpi_results)
  - [teacher_lecture_score_sheets](#academic-teacher_lecture_score_sheets)
  - [teacher_yearly_lecture_score_summaries](#academic-teacher_yearly_lecture_score_summaries)
  - [teacher_yearly_lecture_scores](#academic-teacher_yearly_lecture_scores)
  - [企业文化宣讲计划表](#academic-企业文化宣讲计划表)
  - [企业文化考试计划表](#academic-企业文化考试计划表)
  - [口碑报名明细表](#academic-口碑报名明细表)
  - [口碑招生月度个人目标与结果汇总表](#academic-口碑招生月度个人目标与结果汇总表)
  - [学员满意度汇总表](#academic-学员满意度汇总表)
  - [学术部日工作总结表](#academic-学术部日工作总结表)
  - [学术部标准化检查表](#academic-学术部标准化检查表)
  - [学术部访谈记录表](#academic-学术部访谈记录表)
  - [教员功能分析上级听课表](#academic-教员功能分析上级听课表)
  - [教员功能分析子表](#academic-教员功能分析子表)
  - [教员功能分析学员违纪表](#academic-教员功能分析学员违纪表)
  - [教员功能分析总表](#academic-教员功能分析总表)
  - [教员功能分析教员考试合格率表](#academic-教员功能分析教员考试合格率表)
  - [教员功能分析班级考试合格率表](#academic-教员功能分析班级考试合格率表)
  - [教员功能分析项目合格率表](#academic-教员功能分析项目合格率表)
  - [教员功能分析项目提交率表](#academic-教员功能分析项目提交率表)
  - [校区口碑招生个人目标与结果汇总表](#academic-校区口碑招生个人目标与结果汇总表)
  - [校区后端就业明星汇总表](#academic-校区后端就业明星汇总表)
  - [校区后端教员就业汇总表](#academic-校区后端教员就业汇总表)
  - [校区后端新生维稳个人按月汇总表](#academic-校区后端新生维稳个人按月汇总表)
  - [校区后端新生维稳个人汇总表](#academic-校区后端新生维稳个人汇总表)
  - [校区后端新生维稳月度汇总表](#academic-校区后端新生维稳月度汇总表)
  - [校区学术管理数据会议记录表](#academic-校区学术管理数据会议记录表)
  - [校区学术部口碑招生汇总表](#academic-校区学术部口碑招生汇总表)
  - [校区学术部口碑招生目标与结果汇总表](#academic-校区学术部口碑招生目标与结果汇总表)
  - [校区学术部员工业绩逐月统计表](#academic-校区学术部员工业绩逐月统计表)
  - [校区核心数据汇总表](#academic-校区核心数据汇总表)
  - [班排课表](#academic-班排课表)
  - [班级就业总结表](#academic-班级就业总结表)
  - [班级就业明细表](#academic-班级就业明细表)
- [teaching_quality](#teaching_quality)
  - [QT班就业信息表](#teaching_quality-QT班就业信息表)
  - [QT班级就业信息汇总表](#teaching_quality-QT班级就业信息汇总表)
  - [QT班级薪资预估表](#teaching_quality-QT班级薪资预估表)
  - [QT班级薪资预估配置](#teaching_quality-QT班级薪资预估配置)
  - [tq_promotion_virtual_class](#teaching_quality-tq_promotion_virtual_class)
  - [tq_promotion_virtual_class_student](#teaching_quality-tq_promotion_virtual_class_student)
  - [专业考试成绩登记表](#teaching_quality-专业考试成绩登记表)
  - [个人宿舍管理手填表](#teaching_quality-个人宿舍管理手填表)
  - [中专1年制学籍注册花名册](#teaching_quality-中专1年制学籍注册花名册)
  - [中专1年制需注册花名册](#teaching_quality-中专1年制需注册花名册)
  - [中专3年学籍注册花名册](#teaching_quality-中专3年学籍注册花名册)
  - [中专3年学籍需注册花名册](#teaching_quality-中专3年学籍需注册花名册)
  - [企业文化宣讲计划表](#teaching_quality-企业文化宣讲计划表)
  - [企业文化考试计划表](#teaching_quality-企业文化考试计划表)
  - [休学明细表](#teaching_quality-休学明细表)
  - [会议记录表](#teaching_quality-会议记录表)
  - [作业登记表](#teaching_quality-作业登记表)
  - [入职计划监督表](#teaching_quality-入职计划监督表)
  - [其他中等教育学籍注册花名册](#teaching_quality-其他中等教育学籍注册花名册)
  - [其他中等教育需注册花名册](#teaching_quality-其他中等教育需注册花名册)
  - [其他情况明细表](#teaching_quality-其他情况明细表)
  - [其他访谈记录表](#teaching_quality-其他访谈记录表)
  - [其他高等教育学籍注册花名册](#teaching_quality-其他高等教育学籍注册花名册)
  - [其他高等教育学籍需注册花名册](#teaching_quality-其他高等教育学籍需注册花名册)
  - [升学计划表](#teaching_quality-升学计划表)
  - [升学访谈表](#teaching_quality-升学访谈表)
  - [口碑工作自查表](#teaching_quality-口碑工作自查表)
  - [口碑报名登记明细表](#teaching_quality-口碑报名登记明细表)
  - [口碑招生个人目标与结果汇总表](#teaching_quality-口碑招生个人目标与结果汇总表)
  - [口碑招生关键点年度明细表](#teaching_quality-口碑招生关键点年度明细表)
  - [口碑招生关键点结果汇总表](#teaching_quality-口碑招生关键点结果汇总表)
  - [口碑招生每月个人目标与结果表](#teaching_quality-口碑招生每月个人目标与结果表)
  - [口碑招生目标与结果汇总表](#teaching_quality-口碑招生目标与结果汇总表)
  - [员工访谈表](#teaching_quality-员工访谈表)
  - [国开学籍注册花名册](#teaching_quality-国开学籍注册花名册)
  - [国开学籍需注册花名册](#teaching_quality-国开学籍需注册花名册)
  - [女宿住宿明细表](#teaching_quality-女宿住宿明细表)
  - [学员压力面试成绩登记表](#teaching_quality-学员压力面试成绩登记表)
  - [学员访谈记录表](#teaching_quality-学员访谈记录表)
  - [家长访谈记录表](#teaching_quality-家长访谈记录表)
  - [宿舍租赁及缴费信息表](#teaching_quality-宿舍租赁及缴费信息表)
  - [宿舍管理月度自查统计表](#teaching_quality-宿舍管理月度自查统计表)
  - [宿舍统计月汇总表](#teaching_quality-宿舍统计月汇总表)
  - [寒暑假学生明细表](#teaching_quality-寒暑假学生明细表)
  - [就业期计划监督表](#teaching_quality-就业期计划监督表)
  - [当月新生维稳明细表](#teaching_quality-当月新生维稳明细表)
  - [成考学籍注册花名册](#teaching_quality-成考学籍注册花名册)
  - [成考需注册花名册](#teaching_quality-成考需注册花名册)
  - [教质副经理功能分析月表](#teaching_quality-教质副经理功能分析月表)
  - [教质经理KPI计划表](#teaching_quality-教质经理KPI计划表)
  - [教质经理功能分析月表](#teaching_quality-教质经理功能分析月表)
  - [教质部培训成绩明细](#teaching_quality-教质部培训成绩明细)
  - [教质部培训计划](#teaching_quality-教质部培训计划)
  - [教质部培训计划与成绩月度表](#teaching_quality-教质部培训计划与成绩月度表)
  - [教质部培训计划与成绩汇总表](#teaching_quality-教质部培训计划与成绩汇总表)
  - [教质部师资配比月度表](#teaching_quality-教质部师资配比月度表)
  - [新生仍欠费明细表](#teaching_quality-新生仍欠费明细表)
  - [新生班催费记录表](#teaching_quality-新生班催费记录表)
  - [晚自习出勤表](#teaching_quality-晚自习出勤表)
  - [校区个人负责学籍统计表](#teaching_quality-校区个人负责学籍统计表)
  - [校区升学计划汇总表](#teaching_quality-校区升学计划汇总表)
  - [校区学员异动月统计表](#teaching_quality-校区学员异动月统计表)
  - [校区教质部个人企业签约目标与结果汇总表](#teaching_quality-校区教质部个人企业签约目标与结果汇总表)
  - [校区教质部企业签约目标手填表](#teaching_quality-校区教质部企业签约目标手填表)
  - [校区教质部学籍统计表](#teaching_quality-校区教质部学籍统计表)
  - [校区教质部招聘计划与总结汇总表](#teaching_quality-校区教质部招聘计划与总结汇总表)
  - [校区教质部班主任企业签约目标与结果汇总表](#teaching_quality-校区教质部班主任企业签约目标与结果汇总表)
  - [校区活动计划安排表](#teaching_quality-校区活动计划安排表)
  - [每日新生安排表](#teaching_quality-每日新生安排表)
  - [每月个人升学目标与结果表](#teaching_quality-每月个人升学目标与结果表)
  - [每月个人学员异动统计表](#teaching_quality-每月个人学员异动统计表)
  - [每月个人宿舍管理统计表](#teaching_quality-每月个人宿舍管理统计表)
  - [每月个人新生维稳统计表](#teaching_quality-每月个人新生维稳统计表)
  - [每月班级升学目标与结果表](#teaching_quality-每月班级升学目标与结果表)
  - [毕业生家长访谈记录表](#teaching_quality-毕业生家长访谈记录表)
  - [毕业生访谈记录表](#teaching_quality-毕业生访谈记录表)
  - [班主任KPI计划表](#teaching_quality-班主任KPI计划表)
  - [班主任业务功能分析](#teaching_quality-班主任业务功能分析)
  - [班主任功能分析](#teaching_quality-班主任功能分析)
  - [班主任日工单备注表](#teaching_quality-班主任日工单备注表)
  - [班主任日工单明细表](#teaching_quality-班主任日工单明细表)
  - [班主任日工单组表](#teaching_quality-班主任日工单组表)
  - [班主任标准化检查表](#teaching_quality-班主任标准化检查表)
  - [班会情况表](#teaching_quality-班会情况表)
  - [班委会情况表](#teaching_quality-班委会情况表)
  - [班学员千分制月累计表](#teaching_quality-班学员千分制月累计表)
  - [班级出勤表](#teaching_quality-班级出勤表)
  - [班级列表](#teaching_quality-班级列表)
  - [班级升学计划明细表](#teaching_quality-班级升学计划明细表)
  - [班级强化期计划监督表](#teaching_quality-班级强化期计划监督表)
  - [班级档案表](#teaching_quality-班级档案表)
  - [班级活动计划安排表](#teaching_quality-班级活动计划安排表)
  - [班级演讲评分表](#teaching_quality-班级演讲评分表)
  - [男宿住宿明细表](#teaching_quality-男宿住宿明细表)
  - [管理中心就业目标结果手工表](#teaching_quality-管理中心就业目标结果手工表)
  - [素质训练登记表](#teaching_quality-素质训练登记表)
  - [素质课考试成绩登记表](#teaching_quality-素质课考试成绩登记表)
  - [经理功能分析月表](#teaching_quality-经理功能分析月表)
  - [自习签到表](#teaching_quality-自习签到表)
  - [退费明细表](#teaching_quality-退费明细表)
  - [长期不上课明细表](#teaching_quality-长期不上课明细表)
  - [长期请假明细表](#teaching_quality-长期请假明细表)
- [consult](#consult)
  - [员工功能分析评分表](#consult-员工功能分析评分表)
  - [咨询师人员明细表](#consult-咨询师人员明细表)
  - [咨询师月度归属记录](#consult-咨询师月度归属记录)
  - [咨询师月度计划数据](#consult-咨询师月度计划数据)
  - [咨询沟通记录表](#consult-咨询沟通记录表)
  - [咨询缴费明细表](#consult-咨询缴费明细表)
  - [咨询缴费记录表](#consult-咨询缴费记录表)
  - [咨询部人员基础信息表](#consult-咨询部人员基础信息表)
  - [咨询部会议记录表](#consult-咨询部会议记录表)
  - [咨询部入职离职明细表](#consult-咨询部入职离职明细表)
  - [咨询部入职离职汇总表](#consult-咨询部入职离职汇总表)
  - [咨询部培训周度表](#consult-咨询部培训周度表)
  - [咨询部培训月度表](#consult-咨询部培训月度表)
  - [咨询部职数汇总表](#consult-咨询部职数汇总表)
  - [咨询部访谈记录表](#consult-咨询部访谈记录表)
  - [咨询量主表](#consult-咨询量主表)
  - [咨询量交接记录](#consult-咨询量交接记录)
  - [咨询量导出审批人](#consult-咨询量导出审批人)
  - [咨询量导出申请](#consult-咨询量导出申请)
  - [咨询量明细表_v2](#consult-咨询量明细表_v2)
  - [当面标准化检查表](#consult-当面标准化检查表)
  - [当面标准化模板配置](#consult-当面标准化模板配置)
  - [校区月度财务数据](#consult-校区月度财务数据)
  - [渠道人员明细表](#consult-渠道人员明细表)
  - [渠道代理数据](#consult-渠道代理数据)
  - [电话标准化检查表](#consult-电话标准化检查表)
  - [电话标准化模板配置](#consult-电话标准化模板配置)
  - [管理中心核心数据汇总](#consult-管理中心核心数据汇总)
  - [缴费汇总表](#consult-缴费汇总表)
  - [缴费记录表](#consult-缴费记录表)
- [market](#market)
  - [baidu_marketing_app](#market-baidu_marketing_app)
  - [baidu_marketing_auth_log](#market-baidu_marketing_auth_log)
  - [baidu_marketing_token](#market-baidu_marketing_token)
  - [冀美投放明细表](#market-冀美投放明细表)
  - [原美投放明细表](#market-原美投放明细表)
  - [太美投放明细表](#market-太美投放明细表)
  - [市场部AI研发功能分析表](#market-市场部AI研发功能分析表)
  - [市场部B站日度数据表](#market-市场部B站日度数据表)
  - [市场部SEM其他平台日度数据表](#market-市场部SEM其他平台日度数据表)
  - [市场部SEM月度计划表](#market-市场部SEM月度计划表)
  - [市场部SEM百度推广日度数据表](#market-市场部SEM百度推广日度数据表)
  - [市场部中层功能分析权重表](#market-市场部中层功能分析权重表)
  - [市场部中层功能分析表](#market-市场部中层功能分析表)
  - [市场部会议记录表](#market-市场部会议记录表)
  - [市场部免费推广分类信息日度数据表](#market-市场部免费推广分类信息日度数据表)
  - [市场部免费推广分类信息明细登记表](#market-市场部免费推广分类信息明细登记表)
  - [市场部免费推广地图日度数据表](#market-市场部免费推广地图日度数据表)
  - [市场部免费推广微信平台日度数据表](#market-市场部免费推广微信平台日度数据表)
  - [市场部免费推广微信平台明细登记表](#market-市场部免费推广微信平台明细登记表)
  - [市场部免费推广月度计划表](#market-市场部免费推广月度计划表)
  - [市场部免费推广社交新媒体日度数据表](#market-市场部免费推广社交新媒体日度数据表)
  - [市场部免费推广社交新媒体明细登记表](#market-市场部免费推广社交新媒体明细登记表)
  - [市场部免费推广视频日度数据表](#market-市场部免费推广视频日度数据表)
  - [市场部免费推广视频明细登记表](#market-市场部免费推广视频明细登记表)
  - [市场部免费推广问答日度数据表](#market-市场部免费推广问答日度数据表)
  - [市场部免费推广问答明细登记表](#market-市场部免费推广问答明细登记表)
  - [市场部剪辑周度汇报表](#market-市场部剪辑周度汇报表)
  - [市场部剪辑月度汇报表](#market-市场部剪辑月度汇报表)
  - [市场部功能分析员工表](#market-市场部功能分析员工表)
  - [市场部口碑日度数据表](#market-市场部口碑日度数据表)
  - [市场部口碑月度计划表](#market-市场部口碑月度计划表)
  - [市场部各校新媒体账号舆情登记表](#market-市场部各校新媒体账号舆情登记表)
  - [市场部合作方联系信息](#market-市场部合作方联系信息)
  - [市场部员工访谈记录表](#market-市场部员工访谈记录表)
  - [市场部培训周度表](#market-市场部培训周度表)
  - [市场部培训月度表](#market-市场部培训月度表)
  - [市场部培训汇总表](#market-市场部培训汇总表)
  - [市场部小红书日度数据表](#market-市场部小红书日度数据表)
  - [市场部微信视频号日度数据表](#market-市场部微信视频号日度数据表)
  - [市场部快手日度数据表](#market-市场部快手日度数据表)
  - [市场部抖音日度数据表](#market-市场部抖音日度数据表)
  - [市场部新媒体月度计划表](#market-市场部新媒体月度计划表)
  - [市场部月度SEM推广分解表](#market-市场部月度SEM推广分解表)
  - [市场部月拍摄明细表](#market-市场部月拍摄明细表)
  - [市场部网推功能分析表](#market-市场部网推功能分析表)
  - [市场部网络合作伙伴日度数据表](#market-市场部网络合作伙伴日度数据表)
  - [市场部网络合作伙伴月度计划表](#market-市场部网络合作伙伴月度计划表)
  - [市场部网络计划表](#market-市场部网络计划表)
  - [市场部网聊功能分析表](#market-市场部网聊功能分析表)
  - [市场部视频制作明细表](#market-市场部视频制作明细表)
  - [投放明细表](#market-投放明细表)
  - [新媒体平台计划表](#market-新媒体平台计划表)
  - [晋美投放明细表](#market-晋美投放明细表)
  - [校区核心年度数据表](#market-校区核心年度数据表)
  - [桂美投放明细表](#market-桂美投放明细表)
  - [盛邦投放明细表](#market-盛邦投放明细表)
  - [石美投放明细表](#market-石美投放明细表)
  - [网络咨询师A组聊出率表](#market-网络咨询师A组聊出率表)
  - [网络咨询师B组聊出率表](#market-网络咨询师B组聊出率表)
  - [网络咨询师组别人员配置表](#market-网络咨询师组别人员配置表)
- [config](#config)
  - [campuses](#config-campuses)
  - [classes](#config-classes)
  - [courses](#config-courses)
  - [employees](#config-employees)
  - [homeroom_teachers](#config-homeroom_teachers)
  - [majors](#config-majors)
  - [media_categories](#config-media_categories)
  - [media_details](#config-media_details)
  - [media_sources](#config-media_sources)
  - [teacher_class_assignments](#config-teacher_class_assignments)
  - [teacher_kpi_templates](#config-teacher_kpi_templates)
  - [teacher_profiles](#config-teacher_profiles)

---

## public

**表数量**: 9


### campus_info {#public-campus_info}

**字段数**: 14 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('campus_info_id_seq... | 校区ID |
| 2 | name | varchar(50) | ✗ | - | 校区名称 |
| 3 | code | varchar(20) | ✓ | - | 校区代码 |
| 4 | website | varchar(200) | ✓ | - | PC端网站地址 |
| 5 | mobile_website | varchar(200) | ✓ | - | 移动端网站地址 |
| 6 | status | varchar(20) | ✓ | - | 状态：active/inactive/maintenance |
| 7 | color | varchar(20) | ✓ | - | 校区主题色 |
| 8 | description | text | ✓ | - | 校区描述 |
| 9 | address | varchar(200) | ✓ | - | 校区地址 |
| 10 | phone | varchar(50) | ✓ | - | 联系电话 |
| 11 | email | varchar(100) | ✓ | - | 联系邮箱 |
| 12 | sort_order | int4(32,0) | ✓ | - | 排序序号 |
| 13 | created_at | timestamp | ✓ | - | 创建时间 |
| 14 | updated_at | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- campus_info_name_key: ({, n, a, m, e, })

#### 索引

- campus_info_name_key [唯一]: (name) [btree]
- idx_campus_info_name : (name) [btree]
- idx_campus_info_sort_order : (sort_order) [btree]
- idx_campus_info_status : (status) [btree]

### log_resources {#public-log_resources}

**字段数**: 13 | **估计行数**: 140,327

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int8(64,0) | ✗ | nextval('log_resources_id_s... | - |
| 2 | log_id | int8(64,0) | ✗ | - | - |
| 3 | schema_name | varchar(50) | ✗ | - | - |
| 4 | table_name | varchar(100) | ✗ | - | - |
| 5 | record_id | varchar(128) | ✓ | - | - |
| 6 | record_pk | jsonb | ✓ | - | - |
| 7 | biz_key | varchar(200) | ✓ | - | - |
| 8 | op | varchar(16) | ✗ | - | - |
| 9 | before | jsonb | ✓ | - | - |
| 10 | after | jsonb | ✓ | - | - |
| 11 | diff | jsonb | ✓ | - | - |
| 12 | sensitivity_level | int4(32,0) | ✗ | - | - |
| 13 | created_at | timestamptz | ✗ | now() | - |

#### 外键关系

- `log_id` → `public.logs.id`

#### 索引

- ix_log_resources_log_id : (log_id) [btree]
- ix_log_resources_table_record : (schema_name, table_name, record_id) [btree]

### logs {#public-logs}

**字段数**: 20 | **估计行数**: 213,025

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int8(64,0) | ✗ | nextval('logs_id_seq'::regc... | - |
| 2 | ts | timestamptz | ✗ | now() | - |
| 3 | user_id | int4(32,0) | ✓ | - | - |
| 4 | username | varchar(50) | ✓ | - | - |
| 5 | real_name | varchar(50) | ✓ | - | - |
| 6 | action | varchar(200) | ✗ | - | - |
| 7 | action_display | varchar(200) | ✓ | - | - |
| 8 | action_category | varchar(50) | ✓ | - | - |
| 9 | module | varchar(100) | ✓ | - | - |
| 10 | endpoint | varchar(200) | ✓ | - | - |
| 11 | method | varchar(10) | ✓ | - | - |
| 12 | status_code | int4(32,0) | ✓ | - | - |
| 13 | latency_ms | int4(32,0) | ✓ | - | - |
| 14 | ip | varchar(45) | ✓ | - | - |
| 15 | user_agent | varchar(300) | ✓ | - | - |
| 16 | request_id | varchar(64) | ✓ | - | - |
| 17 | success | bool | ✗ | - | - |
| 18 | error_message | text | ✓ | - | - |
| 19 | resource_summary | jsonb | ✓ | - | - |
| 20 | extra | jsonb | ✓ | - | - |

#### 索引

- ix_logs_action_ts : (action, ts) [btree]
- ix_logs_user_id_ts : (user_id, ts) [btree]
- ix_logs_username_ts : (username, ts) [btree]

### permissions {#public-permissions}

**字段数**: 11 | **估计行数**: 62

**主键**: permission_id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | permission_id | int4(32,0) | ✗ | nextval('permissions_permis... | 权限ID |
| 2 | code | varchar(100) | ✗ | - | 权限代码，如：academic.enterprise_culture.presentation.view |
| 3 | name | varchar(100) | ✗ | - | 权限名称 |
| 4 | description | text | ✓ | - | 权限描述 |
| 5 | module | varchar(50) | ✗ | - | 所属模块，如：academic, management, teaching_quality |
| 6 | resource | varchar(50) | ✗ | - | 资源类型，如：enterprise_culture, meeting_record |
| 7 | action | varchar(50) | ✗ | - | 操作类型，如：view, edit, delete, export |
| 8 | is_system | bool | ✓ | - | 是否系统内置权限（不可删除） |
| 9 | is_active | bool | ✓ | - | 是否启用 |
| 10 | created_at | timestamp | ✓ | - | 创建时间 |
| 11 | updated_at | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- permissions_code_key: ({, c, o, d, e, })

#### 索引

- permissions_code_key [唯一]: (code) [btree]

### role_permissions {#public-role_permissions}

**字段数**: 5 | **估计行数**: 304

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('role_permissions_i... | ID |
| 2 | role_id | int4(32,0) | ✗ | - | 角色ID |
| 3 | permission_id | int4(32,0) | ✗ | - | 权限ID |
| 4 | data_scope | varchar(20) | ✗ | - | 数据范围: all/campus/self |
| 5 | created_at | timestamp | ✓ | - | 创建时间 |

#### 外键关系

- `permission_id` → `public.permissions.permission_id`
- `role_id` → `public.roles.role_id`

#### 唯一约束

- uix_role_permission: ({, r, o, l, e, _, i, d, ,, p, e, r, m, i, s, s, i, o, n, _, i, d, })

#### 索引

- uix_role_permission [唯一]: (role_id, permission_id) [btree]

### roles {#public-roles}

**字段数**: 8 | **估计行数**: 0

**主键**: role_id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | role_id | int4(32,0) | ✗ | nextval('roles_role_id_seq'... | 角色ID |
| 2 | code | varchar(50) | ✗ | - | 角色代码，如：chairman, academic_director |
| 3 | name | varchar(100) | ✗ | - | 角色名称，如：董事长、学术总监 |
| 4 | description | text | ✓ | - | 角色描述 |
| 5 | is_system | bool | ✓ | - | 是否系统内置角色（不可删除） |
| 6 | is_active | bool | ✓ | - | 是否启用 |
| 7 | created_at | timestamp | ✓ | - | 创建时间 |
| 8 | updated_at | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- roles_code_key: ({, c, o, d, e, })

#### 索引

- roles_code_key [唯一]: (code) [btree]

### user_roles {#public-user_roles}

**字段数**: 4 | **估计行数**: 97

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('user_roles_id_seq'... | ID |
| 2 | user_id | int4(32,0) | ✗ | - | 用户ID |
| 3 | role_id | int4(32,0) | ✗ | - | 角色ID |
| 4 | created_at | timestamp | ✓ | - | 创建时间 |

#### 外键关系

- `role_id` → `public.roles.role_id`
- `user_id` → `public.users.user_id`

#### 唯一约束

- uix_user_role: ({, u, s, e, r, _, i, d, ,, r, o, l, e, _, i, d, })

#### 索引

- uix_user_role [唯一]: (user_id, role_id) [btree]

### user_sessions {#public-user_sessions}

**字段数**: 6 | **估计行数**: 0

**主键**: session_id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | session_id | varchar(255) | ✗ | - | 会话ID |
| 2 | user_id | int4(32,0) | ✗ | - | 用户ID |
| 3 | token | varchar(500) | ✗ | - | JWT Token |
| 4 | expires_at | timestamp | ✗ | - | 过期时间 |
| 5 | created_at | timestamp | ✓ | - | 创建时间 |
| 6 | is_active | bool | ✓ | - | 是否活跃 |

#### 索引

- ix_user_sessions_expires_at : (expires_at) [btree]
- ix_user_sessions_is_active : (is_active) [btree]
- ix_user_sessions_user_id : (user_id) [btree]

### users {#public-users}

**字段数**: 18 | **估计行数**: 202

**主键**: user_id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | user_id | int4(32,0) | ✗ | nextval('users_user_id_seq'... | 用户ID |
| 2 | username | varchar(50) | ✗ | - | 用户名 |
| 3 | password_hash | varchar(255) | ✗ | - | 密码哈希 |
| 4 | real_name | varchar(50) | ✗ | - | 真实姓名 |
| 5 | email | varchar(100) | ✓ | - | 邮箱 |
| 6 | phone | varchar(20) | ✓ | - | 手机号 |
| 7 | department | varchar(50) | ✓ | - | 部门 |
| 8 | position | varchar(50) | ✓ | - | 岗位 |
| 9 | campus | varchar(50) | ✓ | - | 校区 |
| 10 | role | userrole | ✓ | - | 用户角色 |
| 11 | status | userstatus | ✓ | - | 用户状态 |
| 12 | is_superuser | bool | ✓ | - | 是否超级用户 |
| 13 | created_at | timestamp | ✓ | - | 创建时间 |
| 14 | updated_at | timestamp | ✓ | - | 更新时间 |
| 15 | last_login | timestamp | ✓ | - | 最后登录时间 |
| 16 | gender | varchar(10) | ✓ | - | 性别 |
| 17 | entry_date | timestamp | ✓ | - | 入职时间 |
| 18 | notes | text | ✓ | - | 备注 |

#### 唯一约束

- users_email_key: ({, e, m, a, i, l, })
- users_username_key: ({, u, s, e, r, n, a, m, e, })

#### 索引

- ix_users_campus : (campus) [btree]
- ix_users_department : (department) [btree]
- ix_users_status : (status) [btree]
- users_email_key [唯一]: (email) [btree]
- users_username_key [唯一]: (username) [btree]

---

## academic

**表数量**: 60


### academic_position_analysis_summary {#academic-academic_position_analysis_summary}

**字段数**: 6 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.academic_... | - |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | columns | jsonb | ✗ | - | 列配置（JSONB数组） |
| 4 | rows | jsonb | ✗ | - | 各校区数据（JSONB数组） |
| 5 | 创建时间 | timestamp | ✗ | now() | - |
| 6 | 更新时间 | timestamp | ✗ | now() | - |

### campus_academic_courseware_writing_summary_v2 {#academic-campus_academic_courseware_writing_summary_v2}

**字段数**: 6 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.campus_ac... | - |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | columns | jsonb | ✗ | - | 列配置（JSONB数组） |
| 4 | rows | jsonb | ✗ | - | 各校区数据（JSONB数组） |
| 5 | 创建时间 | timestamp | ✗ | now() | - |
| 6 | 更新时间 | timestamp | ✗ | now() | - |

### campus_academic_enterprise_survey_summary_v2 {#academic-campus_academic_enterprise_survey_summary_v2}

**字段数**: 6 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.campus_ac... | 主键ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | columns | jsonb | ✗ | - | 列配置 |
| 4 | rows | jsonb | ✗ | - | 行数据 |
| 5 | 创建时间 | timestamp | ✗ | now() | - |
| 6 | 更新时间 | timestamp | ✗ | now() | - |

#### 索引

- ix_academic_campus_academic_enterprise_survey_summary_v2_年份 : (年份) [btree]

### campus_academic_network_survey_summary_v2 {#academic-campus_academic_network_survey_summary_v2}

**字段数**: 7 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.campus_ac... | 主键ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | platforms | jsonb | ✗ | - | 平台配置 |
| 4 | cities | jsonb | ✗ | - | 城市配置 |
| 5 | rows | jsonb | ✗ | - | 行数据 |
| 6 | 创建时间 | timestamp | ✗ | now() | - |
| 7 | 更新时间 | timestamp | ✗ | now() | - |

#### 索引

- ix_academic_campus_academic_network_survey_summary_v2_年份 : (年份) [btree]

### campus_academic_onboarding_offboarding_summary {#academic-campus_academic_onboarding_offboarding_summary}

**字段数**: 6 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.campus_ac... | - |
| 2 | 校区 | varchar(100) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 数据 | jsonb | ✗ | - | 表格数据（JSONB格式，包含各月份数据） |
| 5 | 创建时间 | timestamp | ✗ | now() | - |
| 6 | 更新时间 | timestamp | ✗ | now() | - |

### campus_academic_questionbank_writing_summary_v2 {#academic-campus_academic_questionbank_writing_summary_v2}

**字段数**: 6 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.campus_ac... | - |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | columns | jsonb | ✗ | - | 列配置（JSONB数组） |
| 4 | rows | jsonb | ✗ | - | 各校区数据（JSONB数组） |
| 5 | 创建时间 | timestamp | ✗ | now() | - |
| 6 | 更新时间 | timestamp | ✗ | now() | - |

### campus_academic_staff_performance_reward {#academic-campus_academic_staff_performance_reward}

**字段数**: 8 | **估计行数**: 31

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.campus_ac... | - |
| 2 | 校区 | varchar(100) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 月份 | int4(32,0) | ✗ | - | 月份(1-12) |
| 5 | tab | int4(32,0) | ✗ | - | Tab序号(1-8) |
| 6 | 数据 | jsonb | ✗ | - | 表格数据（JSONB格式，存储行数组） |
| 7 | 创建时间 | timestamp | ✗ | now() | - |
| 8 | 更新时间 | timestamp | ✗ | now() | - |

#### 唯一约束

- uq_staff_performance_reward_campus_year_month_tab: ({, 校, 区, ,, 年, 份, ,, 月, 份, ,, t, a, b, })

#### 索引

- uq_staff_performance_reward_campus_year_month_tab [唯一]: (校区, 年份, 月份, tab) [btree]

### campus_academic_teacher_staffing_ratio {#academic-campus_academic_teacher_staffing_ratio}

**字段数**: 6 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.campus_ac... | - |
| 2 | 校区 | varchar(100) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 数据 | jsonb | ✗ | - | 表格数据（JSONB格式，包含各月份数据） |
| 5 | 创建时间 | timestamp | ✗ | now() | - |
| 6 | 更新时间 | timestamp | ✗ | now() | - |

### campus_academic_training_plan_summary {#academic-campus_academic_training_plan_summary}

**字段数**: 14 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.campus_ac... | - |
| 2 | 校区名称 | varchar(100) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 月份 | varchar(10) | ✗ | - | 月份，格式 YYYY-MM |
| 5 | 培训目标 | text | ✓ | - | 培训目标 |
| 6 | 主要内容 | text | ✓ | - | 主要内容 |
| 7 | 培训方式 | varchar(50) | ✓ | - | 培训方式 |
| 8 | 负责人 | varchar(50) | ✓ | - | 负责人 |
| 9 | 培训人数 | int4(32,0) | ✓ | - | 培训人数 |
| 10 | 合格人数 | int4(32,0) | ✓ | - | 合格人数 |
| 11 | 考试合格率 | float8(53) | ✓ | - | 考试合格率(%) |
| 12 | 平均成绩 | float8(53) | ✓ | - | 平均成绩 |
| 13 | 创建时间 | timestamp | ✗ | now() | - |
| 14 | 更新时间 | timestamp | ✗ | now() | - |

### campus_project_plans {#academic-campus_project_plans}

**字段数**: 13 | **估计行数**: 48

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.campus_pr... | - |
| 2 | campus_name | varchar(100) | ✗ | - | 校区名称 |
| 3 | class_id | varchar(100) | ✗ | - | 班级ID |
| 4 | class_name | varchar(200) | ✗ | - | 班级名称 |
| 5 | class_advisor | varchar(100) | ✓ | - | 班主任 |
| 6 | reinforcement_instructor | varchar(100) | ✓ | - | 强化教员 |
| 7 | project_number | varchar(50) | ✗ | - | 项目序号 |
| 8 | project_name | varchar(200) | ✗ | - | 项目名称 |
| 9 | start_date | date | ✓ | - | 项目开始日期 |
| 10 | end_date | date | ✓ | - | 项目结束日期 |
| 11 | tasks | jsonb | ✗ | - | 任务明细(JSON) |
| 12 | created_at | timestamp | ✗ | now() | - |
| 13 | updated_at | timestamp | ✗ | now() | - |

#### 唯一约束

- uq_campus_project_plan: ({, c, a, m, p, u, s, _, n, a, m, e, ,, c, l, a, s, s, _, i, d, ,, p, r, o, j, e, c, t, _, n, u, m, b, e, r, })

#### 索引

- uq_campus_project_plan [唯一]: (campus_name, class_id, project_number) [btree]

### campus_staff_function_analysis {#academic-campus_staff_function_analysis}

**字段数**: 6 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.campus_st... | - |
| 2 | 校区 | varchar(100) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 数据 | jsonb | ✗ | - | - |
| 5 | 创建时间 | timestamp | ✗ | now() | - |
| 6 | 更新时间 | timestamp | ✗ | now() | - |

### class_assignment_grades {#academic-class_assignment_grades}

**字段数**: 19 | **估计行数**: 27

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.class_ass... | - |
| 2 | campus_name | varchar(100) | ✗ | - | - |
| 3 | major_name | varchar(100) | ✗ | - | - |
| 4 | class_name | varchar(100) | ✗ | - | - |
| 5 | course_name | varchar(100) | ✗ | - | - |
| 6 | teacher_name | varchar(100) | ✗ | - | - |
| 7 | class_size | int4(32,0) | ✗ | - | - |
| 8 | assignment_count | int4(32,0) | ✗ | - | - |
| 9 | expected_submit | int4(32,0) | ✗ | - | - |
| 10 | actual_submit | int4(32,0) | ✗ | - | - |
| 11 | unsubmitted_count | int4(32,0) | ✗ | - | - |
| 12 | pass_count | int4(32,0) | ✗ | - | - |
| 13 | submit_rate | numeric(6,2) | ✗ | - | - |
| 14 | pass_rate | numeric(6,2) | ✗ | - | - |
| 15 | start_date | date | ✓ | - | - |
| 16 | end_date | date | ✓ | - | - |
| 17 | records | jsonb | ✗ | - | - |
| 18 | created_at | timestamp | ✗ | now() | - |
| 19 | updated_at | timestamp | ✗ | now() | - |

### class_exam_scores {#academic-class_exam_scores}

**字段数**: 15 | **估计行数**: 33

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.class_exa... | - |
| 2 | campus_name | varchar(100) | ✗ | - | - |
| 3 | major_name | varchar(100) | ✗ | - | - |
| 4 | class_name | varchar(100) | ✗ | - | - |
| 5 | course_name | varchar(100) | ✗ | - | - |
| 6 | instructor_name | varchar(100) | ✗ | - | - |
| 7 | first_exam_date | date | ✓ | - | - |
| 8 | makeup_exam_date | date | ✓ | - | - |
| 9 | class_size | int4(32,0) | ✗ | - | - |
| 10 | pass_count | int4(32,0) | ✗ | - | - |
| 11 | scores_first | jsonb | ✗ | - | - |
| 12 | scores_makeup | jsonb | ✗ | - | - |
| 13 | scores_final | jsonb | ✗ | - | - |
| 14 | created_at | timestamp | ✗ | now() | - |
| 15 | updated_at | timestamp | ✗ | now() | - |

### manager_function_evaluation {#academic-manager_function_evaluation}

**字段数**: 7 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.manager_f... | - |
| 2 | 校区 | varchar(100) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | varchar(7) | ✗ | - | - |
| 5 | 数据 | jsonb | ✗ | - | - |
| 6 | 创建时间 | timestamp | ✗ | now() | - |
| 7 | 更新时间 | timestamp | ✗ | now() | - |

### new_student_arrangements {#academic-new_student_arrangements}

**字段数**: 25 | **估计行数**: 31

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.new_stude... | - |
| 2 | student_name | varchar(100) | ✗ | - | - |
| 3 | age | int4(32,0) | ✗ | - | - |
| 4 | gender | varchar(10) | ✗ | - | - |
| 5 | major | varchar(100) | ✗ | - | - |
| 6 | duration | varchar(50) | ✗ | - | - |
| 7 | concerns | text | ✓ | - | - |
| 8 | receivable_amount | numeric(12,2) | ✗ | - | - |
| 9 | received_amount | numeric(12,2) | ✗ | - | - |
| 10 | owed_amount | numeric(12,2) | ✗ | - | - |
| 11 | expected_payment_date | date | ✓ | - | - |
| 12 | teaching_content | text | ✓ | - | - |
| 13 | teaching_location | varchar(200) | ✓ | - | - |
| 14 | enrollment_date | date | ✗ | - | - |
| 15 | class_days | int4(32,0) | ✗ | - | - |
| 16 | planner | varchar(100) | ✓ | - | - |
| 17 | homeroom_teacher | varchar(100) | ✓ | - | - |
| 18 | instructor | varchar(100) | ✓ | - | - |
| 19 | notes | text | ✓ | - | - |
| 20 | recorder | varchar(100) | ✓ | - | - |
| 21 | record_time | timestamp | ✗ | now() | - |
| 22 | arrangement_date | date | ✗ | - | - |
| 23 | campus | varchar(100) | ✗ | - | - |
| 24 | created_at | timestamp | ✗ | now() | - |
| 25 | updated_at | timestamp | ✗ | now() | - |

#### 索引

- ix_academic_new_student_arrangements_campus : (campus) [btree]

### new_student_loss_detail {#academic-new_student_loss_detail}

**字段数**: 8 | **估计行数**: 22

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.new_stude... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 月份 | int4(32,0) | ✗ | - | 月份 |
| 5 | 教员姓名 | varchar(50) | ✗ | - | 教员姓名 |
| 6 | 学生列表 | jsonb | ✗ | - | 学生列表（JSONB数组） |
| 7 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 8 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_new_student_loss_teacher: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 教, 员, 姓, 名, })

#### 索引

- idx_new_student_loss_campus : (校区名称) [btree]
- idx_new_student_loss_teacher : (教员姓名) [btree]
- idx_new_student_loss_year_month : (年份, 月份) [btree]
- uq_new_student_loss_teacher [唯一]: (校区名称, 年份, 月份, 教员姓名) [btree]

### press_interview_header_configs {#academic-press_interview_header_configs}

**字段数**: 7 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.press_int... | - |
| 2 | campus_name | varchar(100) | ✗ | - | - |
| 3 | class_name | varchar(100) | ✗ | - | - |
| 4 | project_number | int4(32,0) | ✗ | - | - |
| 5 | header_config | jsonb | ✗ | - | - |
| 6 | created_at | timestamp | ✗ | now() | - |
| 7 | updated_at | timestamp | ✗ | now() | - |

#### 唯一约束

- uq_header_config: ({, c, a, m, p, u, s, _, n, a, m, e, ,, c, l, a, s, s, _, n, a, m, e, ,, p, r, o, j, e, c, t, _, n, u, m, b, e, r, })

#### 索引

- uq_header_config [唯一]: (campus_name, class_name, project_number) [btree]

### press_interview_scores {#academic-press_interview_scores}

**字段数**: 14 | **估计行数**: 168

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.press_int... | - |
| 2 | campus_name | varchar(100) | ✗ | - | - |
| 3 | major_name | varchar(100) | ✗ | - | - |
| 4 | class_name | varchar(100) | ✗ | - | - |
| 5 | course_name | varchar(100) | ✗ | - | - |
| 6 | instructor_name | varchar(100) | ✗ | - | - |
| 7 | student_id | varchar(100) | ✗ | - | - |
| 8 | student_name | varchar(100) | ✗ | - | - |
| 9 | project_scores | jsonb | ✗ | - | - |
| 10 | header_config | jsonb | ✓ | - | - |
| 11 | year | int4(32,0) | ✗ | - | - |
| 12 | month | int4(32,0) | ✗ | - | - |
| 13 | created_at | timestamp | ✗ | now() | - |
| 14 | updated_at | timestamp | ✗ | now() | - |

### project_grade_registers {#academic-project_grade_registers}

**字段数**: 16 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.project_g... | - |
| 2 | campus_name | varchar(100) | ✗ | - | - |
| 3 | major_name | varchar(100) | ✗ | - | - |
| 4 | class_name | varchar(100) | ✗ | - | - |
| 5 | course_name | varchar(100) | ✗ | - | - |
| 6 | teacher_name | varchar(100) | ✗ | - | - |
| 7 | project_count | int4(32,0) | ✗ | - | - |
| 8 | class_size | int4(32,0) | ✗ | - | - |
| 9 | actual_submissions | int4(32,0) | ✗ | - | - |
| 10 | pass_count | int4(32,0) | ✗ | - | - |
| 11 | project_names | jsonb | ✗ | - | - |
| 12 | project_attempt_dates | jsonb | ✗ | - | - |
| 13 | rater_names | jsonb | ✗ | - | - |
| 14 | students | jsonb | ✗ | - | - |
| 15 | created_at | timestamp | ✗ | now() | - |
| 16 | updated_at | timestamp | ✗ | now() | - |

### reputation_key_point_details {#academic-reputation_key_point_details}

**字段数**: 13 | **估计行数**: 182

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.reputatio... | - |
| 2 | campus_name | varchar(100) | ✗ | - | 校区名称 |
| 3 | year | int4(32,0) | ✗ | - | 年份 |
| 4 | month | int4(32,0) | ✗ | - | 月份 |
| 5 | teacher_name | varchar(100) | ✗ | - | 教员姓名 |
| 6 | wechat_moments_count | int4(32,0) | ✗ | - | 朋友圈数量 |
| 7 | douyin_count | int4(32,0) | ✗ | - | 抖音数量 |
| 8 | kuaishou_count | int4(32,0) | ✗ | - | 快手数量 |
| 9 | xiaohongshu_count | int4(32,0) | ✗ | - | 小红书数量 |
| 10 | current_student_interview_count | int4(32,0) | ✗ | - | 在校生访谈 |
| 11 | graduate_interview_count | int4(32,0) | ✗ | - | 毕业生访谈 |
| 12 | created_at | timestamp | ✗ | now() | - |
| 13 | updated_at | timestamp | ✗ | now() | - |

### reputation_self_checks {#academic-reputation_self_checks}

**字段数**: 8 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.reputatio... | - |
| 2 | campus_name | varchar(100) | ✗ | - | - |
| 3 | teacher_name | varchar(100) | ✗ | - | - |
| 4 | year | int4(32,0) | ✗ | - | - |
| 5 | month | int4(32,0) | ✗ | - | - |
| 6 | daily_data | jsonb | ✗ | - | - |
| 7 | created_at | timestamp | ✗ | now() | - |
| 8 | updated_at | timestamp | ✗ | now() | - |

#### 唯一约束

- uq_reputation_self_check: ({, c, a, m, p, u, s, _, n, a, m, e, ,, t, e, a, c, h, e, r, _, n, a, m, e, ,, y, e, a, r, ,, m, o, n, t, h, })

#### 索引

- uq_reputation_self_check [唯一]: (campus_name, teacher_name, year, month) [btree]

### salary_predictions {#academic-salary_predictions}

**字段数**: 11 | **估计行数**: 13

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.salary_pr... | - |
| 2 | campus_name | varchar(100) | ✗ | - | - |
| 3 | major_name | varchar(100) | ✗ | - | - |
| 4 | class_name | varchar(100) | ✗ | - | - |
| 5 | class_teacher_name | varchar(100) | ✓ | - | - |
| 6 | reinforcement_teacher_name | varchar(100) | ✓ | - | - |
| 7 | records | jsonb | ✗ | - | - |
| 8 | exam_headers | jsonb | ✗ | - | - |
| 9 | project_pairs | jsonb | ✗ | - | - |
| 10 | created_at | timestamp | ✗ | now() | - |
| 11 | updated_at | timestamp | ✗ | now() | - |

### student_interview_records {#academic-student_interview_records}

**字段数**: 14 | **估计行数**: 956

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.student_i... | - |
| 2 | campus_name | varchar(100) | ✗ | - | 校区名称 |
| 3 | class_code | varchar(50) | ✗ | - | 班级编码 |
| 4 | class_name | varchar(100) | ✓ | - | 班级名称 |
| 5 | student_name | varchar(100) | ✗ | - | 学员姓名 |
| 6 | student_id | varchar(100) | ✓ | - | 学员编号 |
| 7 | interviewer | varchar(100) | ✗ | - | 访谈人 |
| 8 | month | int4(32,0) | ✗ | - | 访谈月份 |
| 9 | year | int4(32,0) | ✗ | - | 访谈年份 |
| 10 | content | text | ✗ | - | 访谈内容 |
| 11 | interview_date | date | ✗ | - | 访谈日期 |
| 12 | major_name | varchar(100) | ✓ | - | 专业名称 |
| 13 | created_at | timestamp | ✗ | now() | - |
| 14 | updated_at | timestamp | ✗ | now() | - |

### student_satisfaction_details {#academic-student_satisfaction_details}

**字段数**: 8 | **估计行数**: 116

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | class_name | varchar(100) | ✗ | - | - |
| 2 | id | int4(32,0) | ✗ | nextval('academic.student_s... | - |
| 3 | campus_name | varchar(100) | ✗ | - | - |
| 4 | year | int4(32,0) | ✗ | - | - |
| 5 | teacher_name | varchar(100) | ✗ | - | - |
| 6 | rows | jsonb | ✗ | - | - |
| 7 | created_at | timestamp | ✗ | now() | - |
| 8 | updated_at | timestamp | ✗ | now() | - |

#### 唯一约束

- uq_student_satisfaction_details_campus_year_teacher_class: ({, c, a, m, p, u, s, _, n, a, m, e, ,, y, e, a, r, ,, t, e, a, c, h, e, r, _, n, a, m, e, ,, c, l, a, s, s, _, n, a, m, e, })

#### 索引

- uq_student_satisfaction_details_campus_year_teacher_class [唯一]: (campus_name, year, teacher_name, class_name) [btree]

### teacher_hour_monthly_stats {#academic-teacher_hour_monthly_stats}

**字段数**: 9 | **估计行数**: 15

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.teacher_h... | - |
| 2 | campus_name | varchar(100) | ✗ | - | 校区名称 |
| 3 | year | int4(32,0) | ✗ | - | 年份 |
| 4 | month | int4(32,0) | ✗ | - | 月份 |
| 5 | teacher_name | varchar(100) | ✗ | - | 教员姓名 |
| 6 | schedule_data | jsonb | ✗ | - | 课时统计表内容(JSON) |
| 7 | teacher_names | jsonb | ✓ | - | 当月涉及教员姓名列表 |
| 8 | created_at | timestamp | ✗ | now() | - |
| 9 | updated_at | timestamp | ✗ | now() | - |

#### 唯一约束

- uq_teacher_hour_monthly_stat: ({, c, a, m, p, u, s, _, n, a, m, e, ,, y, e, a, r, ,, m, o, n, t, h, ,, t, e, a, c, h, e, r, _, n, a, m, e, })

#### 索引

- uq_teacher_hour_monthly_stat [唯一]: (campus_name, year, month, teacher_name) [btree]

### teacher_kpi_assessments {#academic-teacher_kpi_assessments}

**字段数**: 23 | **估计行数**: 90

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.teacher_k... | - |
| 2 | campus_name | varchar(100) | ✗ | - | 校区名称 |
| 3 | year | int4(32,0) | ✗ | - | 年份 |
| 4 | month | int4(32,0) | ✗ | - | 月份 |
| 5 | teacher_name | varchar(100) | ✗ | - | 教员姓名 |
| 6 | department_performance | numeric(10,2) | ✓ | - | 部门业绩 |
| 7 | assignment_submit_rate | numeric(6,2) | ✓ | - | 作业/项目提交率 |
| 8 | assignment_pass_rate | numeric(6,2) | ✓ | - | 作业/项目合格率 |
| 9 | exam_pass_rate | numeric(6,2) | ✓ | - | 考试合格率 |
| 10 | employment_count | int4(32,0) | ✓ | - | 学员就业人数 |
| 11 | employment_salary | numeric(10,2) | ✓ | - | 平均就业薪资 |
| 12 | attendance_rate | numeric(6,2) | ✓ | - | 全勤率 |
| 13 | old_student_loss | numeric(6,2) | ✓ | - | 老生流失 |
| 14 | new_student_loss | numeric(6,2) | ✓ | - | 新生流失 |
| 15 | satisfaction | numeric(6,2) | ✓ | - | 学员满意度 |
| 16 | recruitment_completion | numeric(6,2) | ✓ | - | 招聘/工作完成率 |
| 17 | wechat_moments | int4(32,0) | ✓ | - | 朋友圈转发 |
| 18 | kuaishou_shares | int4(32,0) | ✓ | - | 快手转发 |
| 19 | douyin_shares | int4(32,0) | ✓ | - | 抖音转发 |
| 20 | new_media_total | int4(32,0) | ✓ | - | 新媒体转发合计 |
| 21 | leader_review | numeric(6,2) | ✓ | - | 领导评价 |
| 22 | created_at | timestamp | ✓ | now() | 创建时间 |
| 23 | updated_at | timestamp | ✓ | now() | 更新时间 |

#### 索引

- idx_kpi_assessment_unique [唯一]: (campus_name, year, month, teacher_name) [btree]

### teacher_kpi_results {#academic-teacher_kpi_results}

**字段数**: 17 | **估计行数**: 832

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.teacher_k... | - |
| 2 | campus_name | varchar(100) | ✗ | - | 校区名称 |
| 3 | year | int4(32,0) | ✗ | - | 年份 |
| 4 | month | int4(32,0) | ✗ | - | 月份 |
| 5 | teacher_id | int4(32,0) | ✓ | - | 教员ID |
| 6 | teacher_name | varchar(100) | ✗ | - | 教员姓名 |
| 7 | role | varchar(50) | ✓ | - | 岗位/角色 |
| 8 | template_id | int4(32,0) | ✓ | - | 关联模板ID |
| 9 | indicator | varchar(200) | ✗ | - | KPI指标 |
| 10 | formula | varchar(500) | ✓ | - | 计算细则 |
| 11 | data_source | varchar(100) | ✓ | - | 数据来源/考核人 |
| 12 | weight | numeric(6,2) | ✓ | - | 权重(%) |
| 13 | score | numeric(6,2) | ✓ | - | 得分 |
| 14 | kpi_value | numeric(6,2) | ✓ | - | KPI值 |
| 15 | order_index | int4(32,0) | ✗ | - | 排序 |
| 16 | created_at | timestamp | ✓ | now() | 创建时间 |
| 17 | updated_at | timestamp | ✓ | now() | 更新时间 |

#### 索引

- idx_kpi_result_unique : (campus_name, year, month, teacher_id, indicator) [btree]

### teacher_lecture_score_sheets {#academic-teacher_lecture_score_sheets}

**字段数**: 7 | **估计行数**: 85

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.teacher_l... | - |
| 2 | campus_name | varchar(100) | ✗ | - | 校区 |
| 3 | teacher_name | varchar(100) | ✗ | - | 教员姓名 |
| 4 | year | int4(32,0) | ✗ | - | 年份 |
| 5 | rows | jsonb | ✗ | - | 评分明细行（包含1-12月与平均分） |
| 6 | created_at | timestamp | ✗ | now() | - |
| 7 | updated_at | timestamp | ✗ | now() | - |

### teacher_yearly_lecture_score_summaries {#academic-teacher_yearly_lecture_score_summaries}

**字段数**: 6 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.teacher_y... | - |
| 2 | campus_name | varchar(50) | ✓ | - | 校区名称 |
| 3 | year | int4(32,0) | ✗ | - | 年份 |
| 4 | summary_data | jsonb | ✗ | - | 汇总数据，JSONB格式，包含教员每月的分数 |
| 5 | created_at | timestamp | ✗ | now() | - |
| 6 | updated_at | timestamp | ✗ | now() | - |

### teacher_yearly_lecture_scores {#academic-teacher_yearly_lecture_scores}

**字段数**: 10 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('academic.teacher_y... | - |
| 2 | date | date | ✗ | - | 听课日期 |
| 3 | class_name | varchar(100) | ✗ | - | 班级名称 |
| 4 | course_content | varchar(200) | ✗ | - | 授课内容 |
| 5 | teacher_name | varchar(100) | ✗ | - | 授课教员 |
| 6 | total_score | int4(32,0) | ✗ | - | 总分 |
| 7 | suggestions | text | ✓ | - | 意见和建议 |
| 8 | scores | jsonb | ✗ | - | 评分明细，JSONB格式 |
| 9 | created_at | timestamp | ✗ | now() | - |
| 10 | updated_at | timestamp | ✗ | now() | - |

### 企业文化宣讲计划表 {#academic-企业文化宣讲计划表}

**字段数**: 16 | **估计行数**: 0

**主键**: 计划ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 计划ID | int4(32,0) | ✗ | nextval('academic."企业文化宣讲计划... | 计划ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 月份 | int4(32,0) | ✗ | - | 月份 |
| 5 | 序号 | int4(32,0) | ✗ | - | 序号 |
| 6 | 宣讲时间 | date | ✓ | - | 宣讲时间 |
| 7 | 宣讲地点 | varchar(200) | ✓ | - | 宣讲地点 |
| 8 | 宣讲方式 | varchar(100) | ✓ | - | 宣讲方式 |
| 9 | 宣讲主题 | varchar(200) | ✓ | - | 宣讲主题 |
| 10 | 宣讲内容概述 | text | ✓ | - | 宣讲内容概述 |
| 11 | 宣讲对象 | varchar(200) | ✓ | - | 宣讲对象 |
| 12 | 主讲人 | varchar(100) | ✓ | - | 主讲人 |
| 13 | 需准备资料 | text | ✓ | - | 需准备资料 |
| 14 | 备注 | text | ✓ | - | 备注 |
| 15 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 16 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_年份月份 : (年份, 月份) [btree]
- idx_校区名称 : (校区名称) [btree]
- idx_校区年份月份 : (校区名称, 年份, 月份) [btree]

### 企业文化考试计划表 {#academic-企业文化考试计划表}

**字段数**: 17 | **估计行数**: 0

**主键**: 计划ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 计划ID | int4(32,0) | ✗ | nextval('academic."企业文化考试计划... | 计划ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 月份 | int4(32,0) | ✗ | - | 月份 |
| 5 | 序号 | int4(32,0) | ✗ | - | 序号 |
| 6 | 考试时间 | date | ✓ | - | 考试时间 |
| 7 | 考试地点 | varchar(200) | ✓ | - | 考试地点 |
| 8 | 考试方式 | varchar(100) | ✓ | - | 考试方式 |
| 9 | 考试主题 | varchar(200) | ✓ | - | 考试主题 |
| 10 | 考试内容概述 | text | ✓ | - | 考试内容概述 |
| 11 | 考试对象 | varchar(200) | ✓ | - | 考试对象 |
| 12 | 监考人 | varchar(100) | ✓ | - | 监考人 |
| 13 | 考场布置 | varchar(200) | ✓ | - | 考场布置 |
| 14 | 需准备资料 | text | ✓ | - | 需准备资料 |
| 15 | 备注 | text | ✓ | - | 备注 |
| 16 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 17 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_考试计划_年份月份 : (年份, 月份) [btree]
- idx_考试计划_校区名称 : (校区名称) [btree]
- idx_考试计划_校区年份月份 : (校区名称, 年份, 月份) [btree]

### 口碑报名明细表 {#academic-口碑报名明细表}

**字段数**: 19 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."口碑报名明细表_... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 月份 | int4(32,0) | ✗ | - | 月份 (1-12) |
| 5 | 教员姓名 | varchar(50) | ✗ | - | 教员姓名 |
| 6 | 报名者姓名 | varchar(50) | ✗ | - | 报名者姓名 |
| 7 | 报名时间 | date | ✗ | - | 报名时间 |
| 8 | 报名专业 | varchar(100) | ✓ | - | 报名专业 |
| 9 | 报名学制 | varchar(50) | ✓ | - | 报名学制 |
| 10 | 应收学费 | numeric(12,2) | ✓ | - | 应收学费 |
| 11 | 实交学费 | numeric(12,2) | ✓ | - | 实交学费 |
| 12 | 是否过课时 | varchar(10) | ✓ | - | 是否过课时 |
| 13 | 是否稳定 | varchar(10) | ✓ | - | 是否稳定 |
| 14 | 咨询师 | varchar(50) | ✓ | - | 咨询师 |
| 15 | 介绍人姓名 | varchar(50) | ✓ | - | 介绍人姓名 |
| 16 | 口碑介绍关系 | varchar(50) | ✓ | - | 口碑介绍关系 |
| 17 | 口碑来源 | varchar(50) | ✓ | - | 口碑来源 |
| 18 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 19 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_口碑报名_教员 : (校区名称, 年份, 月份, 教员姓名) [btree]
- idx_口碑报名_校区年月 : (校区名称, 年份, 月份) [btree]

### 口碑招生月度个人目标与结果汇总表 {#academic-口碑招生月度个人目标与结果汇总表}

**字段数**: 15 | **估计行数**: 108

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."口碑招生月度个人... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 月份 | int4(32,0) | ✗ | - | 月份 (1-12) |
| 5 | 姓名 | varchar(50) | ✗ | - | 姓名 |
| 6 | 目标口碑量 | int4(32,0) | ✓ | - | 目标口碑量 |
| 7 | 实际口碑量 | int4(32,0) | ✓ | - | 实际口碑量 |
| 8 | 目标上门量 | int4(32,0) | ✓ | - | 目标上门量 |
| 9 | 实际上门量 | int4(32,0) | ✓ | - | 实际上门量 |
| 10 | 目标招生人数 | int4(32,0) | ✓ | - | 目标招生人数 |
| 11 | 实际招生人数 | int4(32,0) | ✓ | - | 实际招生人数 |
| 12 | 目标口碑收入 | numeric(12,2) | ✓ | - | 目标口碑收入 |
| 13 | 实际口碑收入 | numeric(12,2) | ✓ | - | 实际口碑收入 |
| 14 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 15 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_口碑月度个人_校区年月姓名: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 姓, 名, })

#### 索引

- idx_口碑月度个人_校区年月 : (校区名称, 年份, 月份) [btree]
- uq_口碑月度个人_校区年月姓名 [唯一]: (校区名称, 年份, 月份, 姓名) [btree]

### 学员满意度汇总表 {#academic-学员满意度汇总表}

**字段数**: 19 | **估计行数**: 33

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."学员满意度汇总表... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 序号 | int4(32,0) | ✗ | - | 教员序号 |
| 5 | 姓名 | varchar(100) | ✓ | - | 教员姓名 |
| 6 | m1 | float8(53) | ✓ | - | 1月 |
| 7 | m2 | float8(53) | ✓ | - | 2月 |
| 8 | m3 | float8(53) | ✓ | - | 3月 |
| 9 | m4 | float8(53) | ✓ | - | 4月 |
| 10 | m5 | float8(53) | ✓ | - | 5月 |
| 11 | m6 | float8(53) | ✓ | - | 6月 |
| 12 | m7 | float8(53) | ✓ | - | 7月 |
| 13 | m8 | float8(53) | ✓ | - | 8月 |
| 14 | m9 | float8(53) | ✓ | - | 9月 |
| 15 | m10 | float8(53) | ✓ | - | 10月 |
| 16 | m11 | float8(53) | ✓ | - | 11月 |
| 17 | m12 | float8(53) | ✓ | - | 12月 |
| 18 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 19 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_满意度_校区年份序号 [唯一]: (校区名称, 年份, 序号) [btree]

### 学术部日工作总结表 {#academic-学术部日工作总结表}

**字段数**: 17 | **估计行数**: 56

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."学术部日工作总结... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 日期 | date | ✗ | - | 日期 |
| 4 | 星期 | varchar(20) | ✓ | - | 星期 |
| 5 | 执行人 | varchar(50) | ✓ | - | 执行人 |
| 6 | 班级 | varchar(50) | ✓ | - | 班级 |
| 7 | 序号 | int4(32,0) | ✗ | - | 任务序号 |
| 8 | 任务名称 | varchar(200) | ✓ | - | 任务名称 |
| 9 | 任务描述 | varchar(500) | ✓ | - | 任务描述 |
| 10 | 任务目标 | varchar(500) | ✓ | - | 任务目标 |
| 11 | 执行时间 | varchar(100) | ✓ | - | 执行时间 |
| 12 | 最后完成期限 | varchar(100) | ✓ | - | 最后完成期限 |
| 13 | 权重 | varchar(50) | ✓ | - | 权重 |
| 14 | 结果 | varchar(200) | ✓ | - | 结果 |
| 15 | 备注 | varchar(2000) | ✓ | - | 备注（问题/说明） |
| 16 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 17 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_日工作总结_校区日期执行人班级 : (校区名称, 日期, 执行人, 班级) [btree]
- idx_日工作总结_校区日期执行人班级序号 [唯一]: (校区名称, 日期, 执行人, 班级, 序号) [btree]

### 学术部标准化检查表 {#academic-学术部标准化检查表}

**字段数**: 40 | **估计行数**: 134

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."学术部标准化检查... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 日期 | date | ✗ | - | 日期 |
| 4 | 序号 | int4(32,0) | ✗ | - | 项目序号 |
| 5 | 项目名称 | varchar(100) | ✗ | - | 检查项目 |
| 6 | 需要日期JSON | text | ✓ | - | 该项目哪些日期需要检查（JSON，默认全需要） |
| 7 | 问题JSON | text | ✓ | - | 每日问题/备注（JSON，例如：{"day3":"迟到"}；为空表示无问题） |
| 8 | day1 | bool | ✓ | - | 1日 |
| 9 | day2 | bool | ✓ | - | 2日 |
| 10 | day3 | bool | ✓ | - | 3日 |
| 11 | day4 | bool | ✓ | - | 4日 |
| 12 | day5 | bool | ✓ | - | 5日 |
| 13 | day6 | bool | ✓ | - | 6日 |
| 14 | day7 | bool | ✓ | - | 7日 |
| 15 | day8 | bool | ✓ | - | 8日 |
| 16 | day9 | bool | ✓ | - | 9日 |
| 17 | day10 | bool | ✓ | - | 10日 |
| 18 | day11 | bool | ✓ | - | 11日 |
| 19 | day12 | bool | ✓ | - | 12日 |
| 20 | day13 | bool | ✓ | - | 13日 |
| 21 | day14 | bool | ✓ | - | 14日 |
| 22 | day15 | bool | ✓ | - | 15日 |
| 23 | day16 | bool | ✓ | - | 16日 |
| 24 | day17 | bool | ✓ | - | 17日 |
| 25 | day18 | bool | ✓ | - | 18日 |
| 26 | day19 | bool | ✓ | - | 19日 |
| 27 | day20 | bool | ✓ | - | 20日 |
| 28 | day21 | bool | ✓ | - | 21日 |
| 29 | day22 | bool | ✓ | - | 22日 |
| 30 | day23 | bool | ✓ | - | 23日 |
| 31 | day24 | bool | ✓ | - | 24日 |
| 32 | day25 | bool | ✓ | - | 25日 |
| 33 | day26 | bool | ✓ | - | 26日 |
| 34 | day27 | bool | ✓ | - | 27日 |
| 35 | day28 | bool | ✓ | - | 28日 |
| 36 | day29 | bool | ✓ | - | 29日 |
| 37 | day30 | bool | ✓ | - | 30日 |
| 38 | day31 | bool | ✓ | - | 31日 |
| 39 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 40 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_标准化检查_校区日期序号 [唯一]: (校区名称, 日期, 序号) [btree]

### 学术部访谈记录表 {#academic-学术部访谈记录表}

**字段数**: 7 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."学术部访谈记录表... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 月份 | int4(32,0) | ✗ | - | 月份 |
| 5 | 表格数据 | json | ✗ | - | 访谈表格 JSON |
| 6 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 7 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_访谈记录_校区年月 [唯一]: (校区名称, 年份, 月份) [btree]

### 教员功能分析上级听课表 {#academic-教员功能分析上级听课表}

**字段数**: 19 | **估计行数**: 31

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."教员功能分析上级... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 序号 | int4(32,0) | ✗ | - | 序号（1-12，对应月份） |
| 5 | 姓名 | varchar(100) | ✓ | - | 姓名/预留 |
| 6 | m1 | float8(53) | ✓ | - | 教员1 |
| 7 | m2 | float8(53) | ✓ | - | 教员2 |
| 8 | m3 | float8(53) | ✓ | - | 教员3 |
| 9 | m4 | float8(53) | ✓ | - | 教员4 |
| 10 | m5 | float8(53) | ✓ | - | 教员5 |
| 11 | m6 | float8(53) | ✓ | - | 教员6 |
| 12 | m7 | float8(53) | ✓ | - | 教员7 |
| 13 | m8 | float8(53) | ✓ | - | 教员8 |
| 14 | m9 | float8(53) | ✓ | - | 教员9 |
| 15 | m10 | float8(53) | ✓ | - | 教员10 |
| 16 | m11 | float8(53) | ✓ | - | 教员11 |
| 17 | m12 | float8(53) | ✓ | - | 教员12 |
| 18 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 19 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_上级听课_校区年份序号 [唯一]: (校区名称, 年份, 序号) [btree]

### 教员功能分析子表 {#academic-教员功能分析子表}

**字段数**: 20 | **估计行数**: 32

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."教员功能分析子表... | 记录ID |
| 2 | 表类型 | varchar(100) | ✗ | - | 表类型标识，如 homework_submission/teacher_exam_pass |
| 3 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 4 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 5 | 序号 | int4(32,0) | ✗ | - | 序号 |
| 6 | 姓名 | varchar(100) | ✓ | - | 姓名或班级 |
| 7 | m1 | float8(53) | ✓ | - | 1月 |
| 8 | m2 | float8(53) | ✓ | - | 2月 |
| 9 | m3 | float8(53) | ✓ | - | 3月 |
| 10 | m4 | float8(53) | ✓ | - | 4月 |
| 11 | m5 | float8(53) | ✓ | - | 5月 |
| 12 | m6 | float8(53) | ✓ | - | 6月 |
| 13 | m7 | float8(53) | ✓ | - | 7月 |
| 14 | m8 | float8(53) | ✓ | - | 8月 |
| 15 | m9 | float8(53) | ✓ | - | 9月 |
| 16 | m10 | float8(53) | ✓ | - | 10月 |
| 17 | m11 | float8(53) | ✓ | - | 11月 |
| 18 | m12 | float8(53) | ✓ | - | 12月 |
| 19 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 20 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_教员功能子表_表校区年 : (表类型, 校区名称, 年份) [btree]

### 教员功能分析学员违纪表 {#academic-教员功能分析学员违纪表}

**字段数**: 19 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."教员功能分析学员... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 序号 | int4(32,0) | ✗ | - | 序号（教员序号） |
| 5 | 姓名 | varchar(100) | ✓ | - | 教员姓名 |
| 6 | m1 | float8(53) | ✓ | - | 1月 |
| 7 | m2 | float8(53) | ✓ | - | 2月 |
| 8 | m3 | float8(53) | ✓ | - | 3月 |
| 9 | m4 | float8(53) | ✓ | - | 4月 |
| 10 | m5 | float8(53) | ✓ | - | 5月 |
| 11 | m6 | float8(53) | ✓ | - | 6月 |
| 12 | m7 | float8(53) | ✓ | - | 7月 |
| 13 | m8 | float8(53) | ✓ | - | 8月 |
| 14 | m9 | float8(53) | ✓ | - | 9月 |
| 15 | m10 | float8(53) | ✓ | - | 10月 |
| 16 | m11 | float8(53) | ✓ | - | 11月 |
| 17 | m12 | float8(53) | ✓ | - | 12月 |
| 18 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 19 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_违纪_校区年份序号 [唯一]: (校区名称, 年份, 序号) [btree]

### 教员功能分析总表 {#academic-教员功能分析总表}

**字段数**: 23 | **估计行数**: 42

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."教员功能分析总表... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 月份 | int4(32,0) | ✗ | - | 月份 |
| 5 | 序号 | int4(32,0) | ✗ | - | 序号 |
| 6 | 姓名 | varchar(100) | ✓ | - | 教师姓名 |
| 7 | 就业率 | float8(53) | ✓ | - | 就业率 |
| 8 | 就业薪资 | float8(53) | ✓ | - | 就业薪资 |
| 9 | 口碑人数 | float8(53) | ✓ | - | 口碑人数 |
| 10 | 口碑收入 | float8(53) | ✓ | - | 口碑收入 |
| 11 | 带新生人数 | float8(53) | ✓ | - | 带新生人数 |
| 12 | 新生流失人数 | float8(53) | ✓ | - | 新生流失人数 |
| 13 | 作业提交率 | float8(53) | ✓ | - | 作业提交率 |
| 14 | 作业合格率 | float8(53) | ✓ | - | 作业合格率 |
| 15 | 考试合格率 | float8(53) | ✓ | - | 考试合格率 |
| 16 | 项目提交率 | float8(53) | ✓ | - | 项目提交率 |
| 17 | 项目合格率 | float8(53) | ✓ | - | 项目合格率 |
| 18 | 学员满意度 | float8(53) | ✓ | - | 学员满意度 |
| 19 | 学员违纪 | float8(53) | ✓ | - | 学员违纪 |
| 20 | 上级听课 | float8(53) | ✓ | - | 上级听课 |
| 21 | 教员平均 | float8(53) | ✓ | - | 教员平均 |
| 22 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 23 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_教员功能分析_校区 : (校区名称) [btree]
- idx_教员功能分析_校区年月 : (校区名称, 年份, 月份) [btree]

### 教员功能分析教员考试合格率表 {#academic-教员功能分析教员考试合格率表}

**字段数**: 19 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."教员功能分析教员... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 序号 | int4(32,0) | ✗ | - | 教员序号 |
| 5 | 姓名 | varchar(100) | ✓ | - | 教员姓名 |
| 6 | m1 | float8(53) | ✓ | - | 1月 |
| 7 | m2 | float8(53) | ✓ | - | 2月 |
| 8 | m3 | float8(53) | ✓ | - | 3月 |
| 9 | m4 | float8(53) | ✓ | - | 4月 |
| 10 | m5 | float8(53) | ✓ | - | 5月 |
| 11 | m6 | float8(53) | ✓ | - | 6月 |
| 12 | m7 | float8(53) | ✓ | - | 7月 |
| 13 | m8 | float8(53) | ✓ | - | 8月 |
| 14 | m9 | float8(53) | ✓ | - | 9月 |
| 15 | m10 | float8(53) | ✓ | - | 10月 |
| 16 | m11 | float8(53) | ✓ | - | 11月 |
| 17 | m12 | float8(53) | ✓ | - | 12月 |
| 18 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 19 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_教员考试合格率_校区年份序号 [唯一]: (校区名称, 年份, 序号) [btree]

### 教员功能分析班级考试合格率表 {#academic-教员功能分析班级考试合格率表}

**字段数**: 19 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."教员功能分析班级... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 序号 | int4(32,0) | ✗ | - | 班级序号 |
| 5 | 班级名称 | varchar(100) | ✓ | - | 班级名称 |
| 6 | m1 | float8(53) | ✓ | - | 1月 |
| 7 | m2 | float8(53) | ✓ | - | 2月 |
| 8 | m3 | float8(53) | ✓ | - | 3月 |
| 9 | m4 | float8(53) | ✓ | - | 4月 |
| 10 | m5 | float8(53) | ✓ | - | 5月 |
| 11 | m6 | float8(53) | ✓ | - | 6月 |
| 12 | m7 | float8(53) | ✓ | - | 7月 |
| 13 | m8 | float8(53) | ✓ | - | 8月 |
| 14 | m9 | float8(53) | ✓ | - | 9月 |
| 15 | m10 | float8(53) | ✓ | - | 10月 |
| 16 | m11 | float8(53) | ✓ | - | 11月 |
| 17 | m12 | float8(53) | ✓ | - | 12月 |
| 18 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 19 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_班级考试合格率_校区年份序号 [唯一]: (校区名称, 年份, 序号) [btree]

### 教员功能分析项目合格率表 {#academic-教员功能分析项目合格率表}

**字段数**: 19 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."教员功能分析项目... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 序号 | int4(32,0) | ✗ | - | 教员序号 |
| 5 | 姓名 | varchar(100) | ✓ | - | 教员姓名 |
| 6 | m1 | float8(53) | ✓ | - | 1月 |
| 7 | m2 | float8(53) | ✓ | - | 2月 |
| 8 | m3 | float8(53) | ✓ | - | 3月 |
| 9 | m4 | float8(53) | ✓ | - | 4月 |
| 10 | m5 | float8(53) | ✓ | - | 5月 |
| 11 | m6 | float8(53) | ✓ | - | 6月 |
| 12 | m7 | float8(53) | ✓ | - | 7月 |
| 13 | m8 | float8(53) | ✓ | - | 8月 |
| 14 | m9 | float8(53) | ✓ | - | 9月 |
| 15 | m10 | float8(53) | ✓ | - | 10月 |
| 16 | m11 | float8(53) | ✓ | - | 11月 |
| 17 | m12 | float8(53) | ✓ | - | 12月 |
| 18 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 19 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_项目合格率_校区年份序号 [唯一]: (校区名称, 年份, 序号) [btree]

### 教员功能分析项目提交率表 {#academic-教员功能分析项目提交率表}

**字段数**: 19 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."教员功能分析项目... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 序号 | int4(32,0) | ✗ | - | 教员序号 |
| 5 | 姓名 | varchar(100) | ✓ | - | 教员姓名 |
| 6 | m1 | float8(53) | ✓ | - | 1月 |
| 7 | m2 | float8(53) | ✓ | - | 2月 |
| 8 | m3 | float8(53) | ✓ | - | 3月 |
| 9 | m4 | float8(53) | ✓ | - | 4月 |
| 10 | m5 | float8(53) | ✓ | - | 5月 |
| 11 | m6 | float8(53) | ✓ | - | 6月 |
| 12 | m7 | float8(53) | ✓ | - | 7月 |
| 13 | m8 | float8(53) | ✓ | - | 8月 |
| 14 | m9 | float8(53) | ✓ | - | 9月 |
| 15 | m10 | float8(53) | ✓ | - | 10月 |
| 16 | m11 | float8(53) | ✓ | - | 11月 |
| 17 | m12 | float8(53) | ✓ | - | 12月 |
| 18 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 19 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_项目提交率_校区年份序号 [唯一]: (校区名称, 年份, 序号) [btree]

### 校区口碑招生个人目标与结果汇总表 {#academic-校区口碑招生个人目标与结果汇总表}

**字段数**: 14 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."校区口碑招生个人... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 姓名 | varchar(50) | ✗ | - | 姓名 |
| 5 | 目标口碑量 | int4(32,0) | ✓ | - | 目标口碑量（全年合计） |
| 6 | 实际口碑量 | int4(32,0) | ✓ | - | 实际口碑量（全年合计） |
| 7 | 目标上门量 | int4(32,0) | ✓ | - | 目标上门量（全年合计） |
| 8 | 实际上门量 | int4(32,0) | ✓ | - | 实际上门量（全年合计） |
| 9 | 目标招生人数 | int4(32,0) | ✓ | - | 目标招生人数（全年合计） |
| 10 | 实际招生人数 | int4(32,0) | ✓ | - | 实际招生人数（全年合计） |
| 11 | 目标口碑收入 | numeric(12,2) | ✓ | - | 目标口碑收入（全年合计） |
| 12 | 实际口碑收入 | numeric(12,2) | ✓ | - | 实际口碑收入（全年合计） |
| 13 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 14 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_口碑个人_校区年姓名: ({, 校, 区, 名, 称, ,, 年, 份, ,, 姓, 名, })

#### 索引

- idx_口碑个人_校区年 : (校区名称, 年份) [btree]
- uq_口碑个人_校区年姓名 [唯一]: (校区名称, 年份, 姓名) [btree]

### 校区后端就业明星汇总表 {#academic-校区后端就业明星汇总表}

**字段数**: 16 | **估计行数**: 0

**主键**: 明星ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 明星ID | int4(32,0) | ✗ | nextval('academic."校区后端就业明星... | 明星记录ID |
| 2 | 校区 | varchar(50) | ✗ | - | 所属校区 |
| 3 | 学员姓名 | varchar(50) | ✗ | - | 学员姓名 |
| 4 | 性别 | varchar(10) | ✓ | - | 性别 |
| 5 | 毕业年龄 | int4(32,0) | ✓ | - | 毕业年龄 |
| 6 | 最高学历 | varchar(50) | ✓ | - | 最高学历 |
| 7 | 专业 | varchar(100) | ✓ | - | 专业 |
| 8 | 学制 | varchar(20) | ✓ | - | 学制 |
| 9 | 班级名称 | varchar(100) | ✓ | - | 班级名称 |
| 10 | 入职时间 | date | ✓ | - | 入职时间 |
| 11 | 就业地区 | varchar(50) | ✓ | - | 就业地区 |
| 12 | 就业单位 | varchar(200) | ✓ | - | 就业单位 |
| 13 | 就业岗位 | varchar(100) | ✓ | - | 就业岗位 |
| 14 | 就业薪资 | numeric(10,2) | ✓ | - | 就业薪资(元) |
| 15 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 16 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_employment_star_学员姓名 : (学员姓名) [btree]
- idx_employment_star_校区 : (校区) [btree]
- idx_employment_star_班级名称 : (班级名称) [btree]

### 校区后端教员就业汇总表 {#academic-校区后端教员就业汇总表}

**字段数**: 16 | **估计行数**: 0

**主键**: 汇总ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 汇总ID | int4(32,0) | ✗ | nextval('academic."校区后端教员就业... | 汇总ID |
| 2 | 校区 | varchar(50) | ✗ | - | 所属校区 |
| 3 | 教员姓名 | varchar(50) | ✗ | - | 教员姓名 |
| 4 | 专业 | varchar(50) | ✗ | - | 专业 |
| 5 | 学制 | varchar(20) | ✗ | - | 学制 |
| 6 | 班级名称 | varchar(100) | ✗ | - | 班级名称 |
| 7 | 毕业时间 | varchar(20) | ✓ | - | 毕业时间（YYYY-MM格式） |
| 8 | 目标平均就业薪资 | numeric(10,2) | ✓ | - | 目标平均就业薪资(元) |
| 9 | 实际平均就业薪资 | numeric(10,2) | ✓ | - | 实际平均就业薪资(元) |
| 10 | 达标率 | numeric(5,2) | ✓ | - | 达标率(%) |
| 11 | 目标就业人数 | int4(32,0) | ✓ | - | 目标就业人数 |
| 12 | 实际就业人数 | int4(32,0) | ✓ | - | 实际就业人数 |
| 13 | 就业率 | numeric(5,2) | ✓ | - | 就业率(%) |
| 14 | 薪资过万人数 | int4(32,0) | ✓ | - | 薪资过万人数 |
| 15 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 16 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uniq_teacher_employment_summary: ({, 校, 区, ,, 教, 员, 姓, 名, ,, 专, 业, ,, 学, 制, ,, 班, 级, 名, 称, })

#### 索引

- idx_teacher_employment_summary_教员姓名 : (教员姓名) [btree]
- idx_teacher_employment_summary_校区 : (校区) [btree]
- idx_teacher_employment_summary_班级名称 : (班级名称) [btree]
- uniq_teacher_employment_summary [唯一]: (校区, 教员姓名, 专业, 学制, 班级名称) [btree]

### 校区后端新生维稳个人按月汇总表 {#academic-校区后端新生维稳个人按月汇总表}

**字段数**: 11 | **估计行数**: 193

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."校区后端新生维稳... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 月份 | int4(32,0) | ✗ | - | 月份 (1-12) |
| 5 | 教员序号 | int4(32,0) | ✗ | - | 教员序号 (1-2) |
| 6 | 教员姓名 | varchar(50) | ✗ | - | 教员姓名 |
| 7 | 交接人数 | int4(32,0) | ✓ | - | 交接人数 |
| 8 | 入学人数 | int4(32,0) | ✓ | - | 入学人数 |
| 9 | 退费人数 | int4(32,0) | ✓ | - | 退费人数 |
| 10 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 11 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_新生维稳个人按月_校区年月序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 教, 员, 序, 号, })

#### 索引

- idx_新生维稳个人按月_校区年月 : (校区名称, 年份, 月份) [btree]
- uq_新生维稳个人按月_校区年月序号 [唯一]: (校区名称, 年份, 月份, 教员序号) [btree]

### 校区后端新生维稳个人汇总表 {#academic-校区后端新生维稳个人汇总表}

**字段数**: 10 | **估计行数**: 33

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."校区后端新生维稳... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 教员序号 | int4(32,0) | ✗ | - | 教员序号 (>=1) |
| 5 | 教员姓名 | varchar(50) | ✗ | - | 教员姓名 |
| 6 | 交接人数 | int4(32,0) | ✓ | - | 交接人数 |
| 7 | 入学人数 | int4(32,0) | ✓ | - | 入学人数 |
| 8 | 退费人数 | int4(32,0) | ✓ | - | 退费人数 |
| 9 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 10 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_新生维稳个人汇总_校区年份序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 教, 员, 序, 号, })

#### 索引

- idx_新生维稳个人汇总_校区年份 : (校区名称, 年份) [btree]
- uq_新生维稳个人汇总_校区年份序号 [唯一]: (校区名称, 年份, 教员序号) [btree]

### 校区后端新生维稳月度汇总表 {#academic-校区后端新生维稳月度汇总表}

**字段数**: 9 | **估计行数**: 136

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."校区后端新生维稳... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 月份 | int4(32,0) | ✗ | - | 月份 (1-12) |
| 5 | 交接人数 | int4(32,0) | ✓ | - | 交接人数 |
| 6 | 入学人数 | int4(32,0) | ✓ | - | 入学人数 |
| 7 | 退费人数 | int4(32,0) | ✓ | - | 退费人数 |
| 8 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 9 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_新生维稳月度汇总_校区年份月份: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, })

#### 索引

- idx_新生维稳月度汇总_校区年份 : (校区名称, 年份) [btree]
- uq_新生维稳月度汇总_校区年份月份 [唯一]: (校区名称, 年份, 月份) [btree]

### 校区学术管理数据会议记录表 {#academic-校区学术管理数据会议记录表}

**字段数**: 13 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."校区学术管理数据... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 序号 | int4(32,0) | ✗ | - | 序号 |
| 5 | 时间 | date | ✓ | - | 会议日期 |
| 6 | 地点 | varchar(100) | ✓ | - | 地点 |
| 7 | 主持 | varchar(100) | ✓ | - | 主持 |
| 8 | 参与人 | varchar(255) | ✓ | - | 参与人 |
| 9 | 议题 | varchar(500) | ✓ | - | 议题 |
| 10 | 问题解决 | varchar(500) | ✓ | - | 问题解决 |
| 11 | 问题待解决 | varchar(500) | ✓ | - | 问题待解决 |
| 12 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 13 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_会议记录_校区年份序号 [唯一]: (校区名称, 年份, 序号) [btree]

### 校区学术部口碑招生汇总表 {#academic-校区学术部口碑招生汇总表}

**字段数**: 14 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."校区学术部口碑招... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 月份 | int4(32,0) | ✗ | - | 月份 (1-12) |
| 5 | 目标口碑量 | int4(32,0) | ✓ | - | 目标口碑量（当月合计） |
| 6 | 实际口碑量 | int4(32,0) | ✓ | - | 实际口碑量（当月合计） |
| 7 | 目标上门量 | int4(32,0) | ✓ | - | 目标上门量（当月合计） |
| 8 | 实际上门量 | int4(32,0) | ✓ | - | 实际上门量（当月合计） |
| 9 | 目标招生人数 | int4(32,0) | ✓ | - | 目标招生人数（当月合计） |
| 10 | 实际招生人数 | int4(32,0) | ✓ | - | 实际招生人数（当月合计） |
| 11 | 目标口碑收入 | numeric(12,2) | ✓ | - | 目标口碑收入（当月合计） |
| 12 | 实际口碑收入 | numeric(12,2) | ✓ | - | 实际口碑收入（当月合计） |
| 13 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 14 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_口碑校区汇总_校区年月: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, })

#### 索引

- idx_口碑校区汇总_校区年 : (校区名称, 年份) [btree]
- uq_口碑校区汇总_校区年月 [唯一]: (校区名称, 年份, 月份) [btree]

### 校区学术部口碑招生目标与结果汇总表 {#academic-校区学术部口碑招生目标与结果汇总表}

**字段数**: 13 | **估计行数**: 13

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."校区学术部口碑招... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 目标口碑量 | int4(32,0) | ✓ | - | 目标口碑量（全年合计） |
| 5 | 实际口碑量 | int4(32,0) | ✓ | - | 实际口碑量（全年合计） |
| 6 | 目标上门量 | int4(32,0) | ✓ | - | 目标上门量（全年合计） |
| 7 | 实际上门量 | int4(32,0) | ✓ | - | 实际上门量（全年合计） |
| 8 | 目标招生人数 | int4(32,0) | ✓ | - | 目标招生人数（全年合计） |
| 9 | 实际招生人数 | int4(32,0) | ✓ | - | 实际招生人数（全年合计） |
| 10 | 目标口碑收入 | numeric(12,2) | ✓ | - | 目标口碑收入（全年合计） |
| 11 | 实际口碑收入 | numeric(12,2) | ✓ | - | 实际口碑收入（全年合计） |
| 12 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 13 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_口碑校区目标结果_校区年: ({, 校, 区, 名, 称, ,, 年, 份, })

#### 索引

- idx_口碑校区目标结果_校区 : (校区名称) [btree]
- uq_口碑校区目标结果_校区年 [唯一]: (校区名称, 年份) [btree]

### 校区学术部员工业绩逐月统计表 {#academic-校区学术部员工业绩逐月统计表}

**字段数**: 19 | **估计行数**: 132

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."校区学术部员工业... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 月份 | int4(32,0) | ✗ | - | 月份 (1-12) |
| 5 | 教员姓名 | varchar(50) | ✗ | - | 教员姓名 |
| 6 | 作业提交率 | numeric(5,2) | ✓ | - | 作业提交率 (%) |
| 7 | 作业合格率 | numeric(5,2) | ✓ | - | 作业合格率 (%) |
| 8 | 考试合格率 | numeric(5,2) | ✓ | - | 考试合格率 (%) |
| 9 | 项目合格率 | numeric(5,2) | ✓ | - | 项目合格率 (%) |
| 10 | 学员满意度 | numeric(5,2) | ✓ | - | 学员满意度 (%) |
| 11 | 学员违纪 | int4(32,0) | ✓ | - | 学员违纪次数 |
| 12 | 就业率 | numeric(5,2) | ✓ | - | 就业率 (%) |
| 13 | 就业薪资 | numeric(10,2) | ✓ | - | 就业薪资 (元) |
| 14 | 口碑报名 | int4(32,0) | ✓ | - | 口碑报名人数 |
| 15 | 口碑收入 | numeric(12,2) | ✓ | - | 口碑收入 (元) |
| 16 | 带新生人数 | int4(32,0) | ✓ | - | 带新生人数 |
| 17 | 退费人数 | int4(32,0) | ✓ | - | 退费人数 |
| 18 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 19 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_员工业绩逐月_校区年月教员: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 教, 员, 姓, 名, })

#### 索引

- idx_员工业绩逐月_教员 : (教员姓名) [btree]
- idx_员工业绩逐月_校区年月 : (校区名称, 年份, 月份) [btree]
- uq_员工业绩逐月_校区年月教员 [唯一]: (校区名称, 年份, 月份, 教员姓名) [btree]

### 校区核心数据汇总表 {#academic-校区核心数据汇总表}

**字段数**: 19 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('academic."校区核心数据汇总... | 记录ID |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 在校生人数 | int4(32,0) | ✓ | - | 在校生人数（班档案-退费） |
| 5 | 班级数量 | int4(32,0) | ✓ | - | 班级数量 |
| 6 | 就业班级数量 | int4(32,0) | ✓ | - | 就业班级数量 |
| 7 | 毕业生人数 | int4(32,0) | ✓ | - | 毕业生人数 |
| 8 | 就业率 | float8(53) | ✓ | - | 就业率(%) |
| 9 | 就业薪资 | float8(53) | ✓ | - | 平均就业薪资(元) |
| 10 | 薪资过万人数 | int4(32,0) | ✓ | - | 薪资过万人数 |
| 11 | 口碑招生人数 | int4(32,0) | ✓ | - | 口碑招生人数 |
| 12 | 口碑招生收入 | float8(53) | ✓ | - | 口碑招生收入(元) |
| 13 | 新生入学人数 | int4(32,0) | ✓ | - | 新生入学人数（班档案人数） |
| 14 | 新生流失人数 | int4(32,0) | ✓ | - | 新生流失人数（退费人数） |
| 15 | 学术部人数 | int4(32,0) | ✓ | - | 学术部人数（手填） |
| 16 | 干部人数 | int4(32,0) | ✓ | - | 干部人数（手填） |
| 17 | 员工人数 | int4(32,0) | ✓ | - | 员工人数（手填） |
| 18 | 创建时间 | timestamptz | ✓ | now() | 创建时间 |
| 19 | 更新时间 | timestamptz | ✓ | now() | 更新时间 |

#### 唯一约束

- uq_校区核心数据_校区年份: ({, 校, 区, ,, 年, 份, })

#### 索引

- idx_校区核心数据_校区年份 : (校区, 年份) [btree]
- uq_校区核心数据_校区年份 [唯一]: (校区, 年份) [btree]

### 班排课表 {#academic-班排课表}

**字段数**: 12 | **估计行数**: 69

**主键**: 课程ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 课程ID | int4(32,0) | ✗ | nextval('academic."班排课表_课程I... | 课程ID |
| 2 | 校区 | varchar(50) | ✗ | - | 所属校区 |
| 3 | 班级代码 | varchar(50) | ✗ | - | 班级代码 |
| 4 | 日期 | date | ✗ | - | 课程日期 |
| 5 | 课程名称 | varchar(200) | ✗ | - | 课程名称 |
| 6 | 课程编号 | int4(32,0) | ✗ | - | 课程编号 |
| 7 | 授课教师 | varchar(50) | ✓ | - | 授课教师 |
| 8 | 颜色 | varchar(20) | ✗ | - | 显示颜色 |
| 9 | 类型 | varchar(20) | ✗ | - | 课程类型：course/exam/holiday/interview/graduation/relocation/leave/review |
| 10 | 备注 | text | ✓ | - | 备注 |
| 11 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 12 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_class_course_schedule: ({, 校, 区, ,, 班, 级, 代, 码, ,, 日, 期, ,, 课, 程, 编, 号, })

#### 索引

- idx_ccs_campus_class : (校区, 班级代码) [btree]
- idx_ccs_class_date : (班级代码, 日期) [btree]
- idx_ccs_date : (日期) [btree]
- uq_class_course_schedule [唯一]: (校区, 班级代码, 日期, 课程编号) [btree]

### 班级就业总结表 {#academic-班级就业总结表}

**字段数**: 18 | **估计行数**: 92

**主键**: 总结ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 总结ID | int4(32,0) | ✗ | nextval('academic."班级就业总结表_... | 总结ID |
| 2 | 校区 | varchar(50) | ✗ | - | 所属校区 |
| 3 | 班级名称 | varchar(100) | ✗ | - | 班级名称 |
| 4 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 5 | 月份 | int4(32,0) | ✗ | - | 月份 |
| 6 | 档案人数 | int4(32,0) | ✗ | - | 档案人数 |
| 7 | 需就业人数 | int4(32,0) | ✗ | - | 需就业人数 |
| 8 | 目标就业人数 | int4(32,0) | ✗ | - | 目标就业人数 |
| 9 | 实际就业人数 | int4(32,0) | ✗ | - | 实际就业人数 |
| 10 | 目标就业率 | numeric(5,2) | ✗ | - | 目标就业率(%) |
| 11 | 实际就业率 | numeric(5,2) | ✗ | - | 实际就业率(%) |
| 12 | 目标需就业率 | numeric(5,2) | ✗ | - | 目标需就业率(%) |
| 13 | 实际需就业率 | numeric(5,2) | ✗ | - | 实际需就业率(%) |
| 14 | 目标平均薪资 | numeric(10,2) | ✗ | - | 目标平均薪资(元) |
| 15 | 实际平均薪资 | numeric(10,2) | ✗ | - | 实际平均薪资(元) |
| 16 | 备注 | text | ✓ | - | 备注 |
| 17 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 18 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_class_employment_summary: ({, 校, 区, ,, 班, 级, 名, 称, ,, 年, 份, ,, 月, 份, })

#### 索引

- idx_ces_campus_class : (校区, 班级名称) [btree]
- idx_ces_year_month : (年份, 月份) [btree]
- uq_class_employment_summary [唯一]: (校区, 班级名称, 年份, 月份) [btree]

### 班级就业明细表 {#academic-班级就业明细表}

**字段数**: 26 | **估计行数**: 76

**主键**: 明细ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 明细ID | int4(32,0) | ✗ | nextval('academic."班级就业明细表_... | 明细ID |
| 2 | 序号 | int4(32,0) | ✗ | - | 序号 |
| 3 | 姓名 | varchar(50) | ✗ | - | 姓名 |
| 4 | 性别 | varchar(10) | ✗ | - | 性别 |
| 5 | 年龄 | int4(32,0) | ✗ | - | 年龄 |
| 6 | 所报专业 | varchar(50) | ✗ | - | 所报专业 |
| 7 | 学历 | varchar(20) | ✗ | - | 学历 |
| 8 | 专业 | varchar(100) | ✓ | - | 专业 |
| 9 | 毕业学校 | varchar(200) | ✓ | - | 毕业学校 |
| 10 | 目前所获最高学历证书及性质 | varchar(200) | ✓ | - | 目前所获最高学历证书及性质 |
| 11 | 联系电话 | varchar(20) | ✗ | - | 联系电话 |
| 12 | 通信地址 | varchar(500) | ✓ | - | 通信地址 |
| 13 | 入职时间 | date | ✗ | - | 入职时间 |
| 14 | 校区 | varchar(50) | ✗ | - | 所属校区 |
| 15 | 班级名称 | varchar(100) | ✓ | - | 班级名称 |
| 16 | 就业地区 | varchar(50) | ✗ | - | 就业地区 |
| 17 | 就业单位 | varchar(200) | ✗ | - | 就业单位 |
| 18 | 就业岗位 | varchar(100) | ✗ | - | 就业岗位 |
| 19 | 试用期薪资 | numeric(10,2) | ✓ | - | 试用期薪资(元) |
| 20 | 转正薪资 | text | ✓ | - | 转正薪资详情 |
| 21 | 转正金额 | numeric(10,2) | ✓ | - | 转正金额(元) |
| 22 | 回访情况 | text | ✓ | - | 回访情况 |
| 23 | 回访入职公司 | varchar(200) | ✓ | - | 回访入职公司 |
| 24 | 回访转正金额 | numeric(10,2) | ✓ | - | 回访转正金额(元) |
| 25 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 26 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_入职时间 : (入职时间) [btree]
- idx_姓名 : (姓名) [btree]
- idx_就业地区 : (就业地区) [btree]
- idx_所报专业 : (所报专业) [btree]
- idx_校区 : (校区) [btree]
- idx_班级名称 : (班级名称) [btree]

---

## teaching_quality

**表数量**: 102


### QT班就业信息表 {#teaching_quality-QT班就业信息表}

**字段数**: 27 | **估计行数**: 865

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 班级名称 | varchar(100) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 姓名 | varchar(100) | ✓ | - | - |
| 7 | 性别 | varchar(20) | ✓ | - | - |
| 8 | 年龄 | int4(32,0) | ✓ | - | - |
| 9 | 所报专业 | varchar(200) | ✓ | - | - |
| 10 | 学历 | varchar(100) | ✓ | - | - |
| 11 | 专业 | varchar(200) | ✓ | - | - |
| 12 | 毕业学校 | varchar(200) | ✓ | - | - |
| 13 | 最高学历证书及性质 | varchar(200) | ✓ | - | - |
| 14 | 身份证号 | varchar(50) | ✓ | - | - |
| 15 | 联系电话 | varchar(50) | ✓ | - | - |
| 16 | 通信地址 | varchar(300) | ✓ | - | - |
| 17 | 毕业时间 | varchar(50) | ✓ | - | - |
| 18 | 入职时间 | varchar(50) | ✓ | - | - |
| 19 | 就业地区 | varchar(200) | ✓ | - | - |
| 20 | 就业单位 | varchar(300) | ✓ | - | - |
| 21 | 就业岗位 | varchar(200) | ✓ | - | - |
| 22 | 回访情况 | varchar(200) | ✓ | - | - |
| 23 | 试用期薪资 | int4(32,0) | ✓ | - | - |
| 24 | 转正薪资 | int4(32,0) | ✓ | - | - |
| 25 | 回访考核薪资 | int4(32,0) | ✓ | - | - |
| 26 | 创建时间 | timestamp | ✓ | - | - |
| 27 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_QT班就业信息_班级唯一序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 班, 级, 名, 称, ,, 序, 号, })

#### 索引

- idx_QT班就业信息_校区年份班级 : (校区名称, 年份, 班级名称) [btree]
- uq_QT班就业信息_班级唯一序号 [唯一]: (校区名称, 年份, 班级名称, 序号) [btree]

### QT班级就业信息汇总表 {#teaching_quality-QT班级就业信息汇总表}

**字段数**: 17 | **估计行数**: 17

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 班级名称 | varchar(100) | ✗ | - | - |
| 5 | 结案人数 | int4(32,0) | ✓ | - | - |
| 6 | 需就业人数 | int4(32,0) | ✓ | - | - |
| 7 | 实际就业人数 | int4(32,0) | ✓ | - | - |
| 8 | 实际就业率 | float8(53) | ✓ | - | - |
| 9 | 实际需就业率 | float8(53) | ✓ | - | - |
| 10 | 目标平均薪资 | int4(32,0) | ✓ | - | - |
| 11 | 实际平均薪资 | int4(32,0) | ✓ | - | - |
| 12 | 就业达标率 | float8(53) | ✓ | - | - |
| 13 | 教员 | varchar(100) | ✓ | - | - |
| 14 | 班主任 | varchar(100) | ✓ | - | - |
| 15 | 毕业时间 | varchar(50) | ✓ | - | - |
| 16 | 创建时间 | timestamp | ✓ | - | - |
| 17 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_QT班级就业汇总_班级唯一: ({, 校, 区, 名, 称, ,, 年, 份, ,, 班, 级, 名, 称, })

#### 索引

- idx_QT班级就业汇总_校区年份班级 : (校区名称, 年份, 班级名称) [btree]
- uq_QT班级就业汇总_班级唯一 [唯一]: (校区名称, 年份, 班级名称) [btree]

### QT班级薪资预估表 {#teaching_quality-QT班级薪资预估表}

**字段数**: 31 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 班级名称 | varchar(100) | ✗ | - | - |
| 4 | 年份 | int4(32,0) | ✗ | - | - |
| 5 | 月份 | int4(32,0) | ✗ | - | - |
| 6 | 序号 | int4(32,0) | ✗ | - | - |
| 7 | 姓名 | varchar(50) | ✓ | - | - |
| 8 | 性别 | varchar(10) | ✓ | - | - |
| 9 | 出生年月 | varchar(20) | ✓ | - | - |
| 10 | 学历 | varchar(50) | ✓ | - | - |
| 11 | 专业 | varchar(100) | ✓ | - | - |
| 12 | 毕业学校 | varchar(100) | ✓ | - | - |
| 13 | 籍贯 | varchar(100) | ✓ | - | - |
| 14 | QT专业名称 | varchar(100) | ✓ | - | - |
| 15 | QT班主任姓名 | varchar(50) | ✓ | - | - |
| 16 | QT强化教员姓名 | varchar(50) | ✓ | - | - |
| 17 | QT考试成绩 | jsonb | ✓ | - | - |
| 18 | QT项目成绩 | jsonb | ✓ | - | - |
| 19 | QT答辩成绩 | jsonb | ✓ | - | - |
| 20 | QT老师综合评价 | jsonb | ✓ | - | - |
| 21 | 出勤率 | int4(32,0) | ✓ | - | - |
| 22 | 课堂表现评价 | text | ✓ | - | - |
| 23 | COT活动成绩 | int4(32,0) | ✓ | - | - |
| 24 | 千分制 | int4(32,0) | ✓ | - | - |
| 25 | 班主任评价 | text | ✓ | - | - |
| 26 | 教员闫梦雷评价 | text | ✓ | - | - |
| 27 | 教员杨再军评价 | text | ✓ | - | - |
| 28 | 教员伍瑶评价 | text | ✓ | - | - |
| 29 | 预估薪资 | varchar(50) | ✓ | - | - |
| 30 | 创建时间 | timestamp | ✓ | - | - |
| 31 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_QT薪资预估_维度序号: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_QT薪资预估_维度 : (校区名称, 班级名称, 年份, 月份) [btree]
- uq_QT薪资预估_维度序号 [唯一]: (校区名称, 班级名称, 年份, 月份, 序号) [btree]

### QT班级薪资预估配置 {#teaching_quality-QT班级薪资预估配置}

**字段数**: 11 | **估计行数**: 0

**主键**: 配置ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 配置ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 班级名称 | varchar(100) | ✗ | - | - |
| 4 | 年份 | int4(32,0) | ✗ | - | - |
| 5 | 月份 | int4(32,0) | ✗ | - | - |
| 6 | 考试科目 | jsonb | ✓ | - | - |
| 7 | 项目列 | jsonb | ✓ | - | - |
| 8 | 答辩列 | jsonb | ✓ | - | - |
| 9 | 教师列 | jsonb | ✓ | - | - |
| 10 | 元信息 | jsonb | ✓ | - | - |
| 11 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_QT薪资预估_配置维度: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 年, 份, ,, 月, 份, })

#### 索引

- uq_QT薪资预估_配置维度 [唯一]: (校区名称, 班级名称, 年份, 月份) [btree]

### tq_promotion_virtual_class {#teaching_quality-tq_promotion_virtual_class}

**字段数**: 12 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('teaching_quality.t... | - |
| 2 | region_code | varchar(20) | ✓ | - | - |
| 3 | campus_code | varchar(50) | ✓ | - | - |
| 4 | campus_name | varchar(50) | ✓ | - | - |
| 5 | year | int4(32,0) | ✗ | - | - |
| 6 | month | int4(32,0) | ✗ | - | - |
| 7 | virtual_class_name | varchar(100) | ✗ | - | - |
| 8 | from_class_code | varchar(50) | ✓ | - | - |
| 9 | target_count | int4(32,0) | ✗ | - | - |
| 10 | remark | text | ✓ | - | - |
| 11 | created_at | timestamp | ✓ | now() | - |
| 12 | updated_at | timestamp | ✓ | now() | - |

#### 唯一约束

- uq_promotion_vc_campus_year_month_vcname: ({, c, a, m, p, u, s, _, n, a, m, e, ,, y, e, a, r, ,, m, o, n, t, h, ,, v, i, r, t, u, a, l, _, c, l, a, s, s, _, n, a, m, e, })

#### 索引

- idx_promotion_vc_campus_year_month : (campus_name, year, month) [btree]
- idx_promotion_vc_region_year_month : (region_code, year, month) [btree]
- uq_promotion_vc_campus_year_month_vcname [唯一]: (campus_name, year, month, virtual_class_name) [btree]

### tq_promotion_virtual_class_student {#teaching_quality-tq_promotion_virtual_class_student}

**字段数**: 12 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('teaching_quality.t... | - |
| 2 | virtual_class_id | int4(32,0) | ✗ | - | - |
| 3 | student_key | varchar(64) | ✗ | - | - |
| 4 | enroll_date | date | ✓ | - | - |
| 5 | enroll_age | int4(32,0) | ✓ | - | - |
| 6 | receivable_amount | numeric(12,2) | ✓ | - | - |
| 7 | expected_pay_amount | numeric(12,2) | ✓ | - | - |
| 8 | actual_pay_amount | numeric(12,2) | ✓ | - | - |
| 9 | supplement_time | date | ✓ | - | - |
| 10 | remark | text | ✓ | - | - |
| 11 | created_at | timestamp | ✓ | now() | - |
| 12 | updated_at | timestamp | ✓ | now() | - |

#### 外键关系

- `virtual_class_id` → `teaching_quality.tq_promotion_virtual_class.id`

#### 唯一约束

- uq_promotion_vc_student: ({, v, i, r, t, u, a, l, _, c, l, a, s, s, _, i, d, ,, s, t, u, d, e, n, t, _, k, e, y, })

#### 索引

- idx_promotion_vc_student_skey : (student_key) [btree]
- idx_promotion_vc_student_vcid : (virtual_class_id) [btree]
- uq_promotion_vc_student [唯一]: (virtual_class_id, student_key) [btree]

### 专业考试成绩登记表 {#teaching_quality-专业考试成绩登记表}

**字段数**: 11 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 班级名称 | varchar(100) | ✗ | - | - |
| 4 | 年份 | int4(32,0) | ✗ | - | - |
| 5 | 月份 | int4(32,0) | ✗ | - | - |
| 6 | 序号 | int4(32,0) | ✗ | - | - |
| 7 | 学生姓名 | varchar(50) | ✓ | - | - |
| 8 | 科目考试信息 | text | ✓ | - | - |
| 9 | 考试成绩 | varchar(50) | ✓ | - | - |
| 10 | 创建时间 | timestamp | ✓ | - | - |
| 11 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_专业考试成绩_维度序号: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_专业考试成绩_维度 : (校区名称, 班级名称, 年份, 月份) [btree]
- uq_专业考试成绩_维度序号 [唯一]: (校区名称, 班级名称, 年份, 月份, 序号) [btree]

### 个人宿舍管理手填表 {#teaching_quality-个人宿舍管理手填表}

**字段数**: 23 | **估计行数**: 56

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 序号 | int4(32,0) | ✗ | - | - |
| 5 | 班主任姓名 | varchar(100) | ✓ | - | - |
| 6 | 带班人数 | int4(32,0) | ✓ | - | - |
| 7 | 宿舍管理总数量 | int4(32,0) | ✓ | - | - |
| 8 | 住宿总人数 | int4(32,0) | ✓ | - | - |
| 9 | 男宿总数量 | int4(32,0) | ✓ | - | - |
| 10 | 男宿总人数 | int4(32,0) | ✓ | - | - |
| 11 | 男宿空床位总数量 | int4(32,0) | ✓ | - | - |
| 12 | 适合男新生床位数 | int4(32,0) | ✓ | - | - |
| 13 | 女宿总数量 | int4(32,0) | ✓ | - | - |
| 14 | 女宿总人数 | int4(32,0) | ✓ | - | - |
| 15 | 女宿空床位总数量 | int4(32,0) | ✓ | - | - |
| 16 | 适合女新生住宿床位 | int4(32,0) | ✓ | - | - |
| 17 | 计划租宿舍数量 | int4(32,0) | ✓ | - | - |
| 18 | 实际租宿舍数量 | int4(32,0) | ✓ | - | - |
| 19 | 计划退宿舍数量 | int4(32,0) | ✓ | - | - |
| 20 | 实际退宿舍数量 | int4(32,0) | ✓ | - | - |
| 21 | 备注 | text | ✓ | - | - |
| 22 | 创建时间 | timestamp | ✓ | - | - |
| 23 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 个人宿舍管理手填表_校区名称_年份_序号_key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 序, 号, })

#### 索引

- ix_teaching_quality_个人宿舍管理手填表_校区名称 : (校区名称, 年份) [btree]
- 个人宿舍管理手填表_校区名称_年份_序号_key [唯一]: (校区名称, 年份, 序号) [btree]

### 中专1年制学籍注册花名册 {#teaching_quality-中专1年制学籍注册花名册}

**字段数**: 32 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 学校名称 | varchar(200) | ✓ | - | - |
| 6 | 注册时间 | varchar(50) | ✓ | - | - |
| 7 | 毕业时间 | varchar(50) | ✓ | - | - |
| 8 | 学号 | varchar(64) | ✗ | - | - |
| 9 | 姓名 | varchar(100) | ✓ | - | - |
| 10 | 性别 | varchar(10) | ✓ | - | - |
| 11 | 身份证号 | varchar(32) | ✓ | - | - |
| 12 | 专业 | varchar(120) | ✓ | - | - |
| 13 | 年级 | varchar(20) | ✓ | - | - |
| 14 | 学制 | varchar(50) | ✓ | - | - |
| 15 | 班级 | varchar(100) | ✓ | - | - |
| 16 | 学习形式 | varchar(50) | ✓ | - | - |
| 17 | 民族 | varchar(50) | ✓ | - | - |
| 18 | 政治面貌 | varchar(50) | ✓ | - | - |
| 19 | 户口性质 | varchar(50) | ✓ | - | - |
| 20 | 联系电话 | varchar(30) | ✓ | - | - |
| 21 | 户口所在地 | text | ✓ | - | - |
| 22 | 招生对象 | varchar(100) | ✓ | - | - |
| 23 | 是否随迁子女 | varchar(10) | ✓ | - | - |
| 24 | 注册年份 | varchar(16) | ✓ | - | - |
| 25 | 助学金状态 | varchar(100) | ✓ | - | - |
| 26 | 家长姓名1 | varchar(100) | ✓ | - | - |
| 27 | 家长电话1 | varchar(30) | ✓ | - | - |
| 28 | 家长姓名2 | varchar(100) | ✓ | - | - |
| 29 | 家长电话2 | varchar(30) | ✓ | - | - |
| 30 | 班主任 | varchar(50) | ✓ | - | - |
| 31 | 创建时间 | timestamp | ✓ | - | - |
| 32 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_中专1年制花名册_校区年份月份学号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 学, 号, })

#### 索引

- idx_中专1年制花名册_校区年份月份 : (校区名称, 年份, 月份) [btree]
- uq_中专1年制花名册_校区年份月份学号 [唯一]: (校区名称, 年份, 月份, 学号) [btree]

### 中专1年制需注册花名册 {#teaching_quality-中专1年制需注册花名册}

**字段数**: 25 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 需注册时间 | varchar(50) | ✓ | - | - |
| 4 | 姓名 | varchar(100) | ✓ | - | - |
| 5 | 性别 | varchar(10) | ✓ | - | - |
| 6 | 身份证号 | varchar(32) | ✓ | - | - |
| 7 | 专业 | varchar(120) | ✓ | - | - |
| 8 | 学制 | varchar(50) | ✓ | - | - |
| 9 | 班级 | varchar(100) | ✓ | - | - |
| 10 | 民族 | varchar(50) | ✓ | - | - |
| 11 | 政治面貌 | varchar(50) | ✓ | - | - |
| 12 | 户口性质 | varchar(50) | ✓ | - | - |
| 13 | 联系电话 | varchar(30) | ✓ | - | - |
| 14 | 户口所在地 | text | ✓ | - | - |
| 15 | 招生对象 | varchar(100) | ✓ | - | - |
| 16 | 是否随迁子女 | varchar(10) | ✓ | - | - |
| 17 | 注册年份 | varchar(16) | ✓ | - | - |
| 18 | 助学金状态 | varchar(100) | ✓ | - | - |
| 19 | 家长姓名1 | varchar(100) | ✓ | - | - |
| 20 | 家长电话1 | varchar(30) | ✓ | - | - |
| 21 | 家长姓名2 | varchar(100) | ✓ | - | - |
| 22 | 家长电话2 | varchar(30) | ✓ | - | - |
| 23 | 班主任 | varchar(50) | ✓ | - | - |
| 24 | 创建时间 | timestamp | ✓ | - | - |
| 25 | 更新时间 | timestamp | ✓ | - | - |

#### 索引

- idx_中专1年制需注册花名册_校区 : (校区名称) [btree]

### 中专3年学籍注册花名册 {#teaching_quality-中专3年学籍注册花名册}

**字段数**: 32 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 学校名称 | varchar(200) | ✓ | - | - |
| 6 | 注册时间 | varchar(50) | ✓ | - | - |
| 7 | 毕业时间 | varchar(50) | ✓ | - | - |
| 8 | 学号 | varchar(64) | ✗ | - | - |
| 9 | 姓名 | varchar(100) | ✓ | - | - |
| 10 | 性别 | varchar(10) | ✓ | - | - |
| 11 | 身份证号 | varchar(32) | ✓ | - | - |
| 12 | 专业 | varchar(120) | ✓ | - | - |
| 13 | 年级 | varchar(20) | ✓ | - | - |
| 14 | 学制 | varchar(50) | ✓ | - | - |
| 15 | 班级 | varchar(100) | ✓ | - | - |
| 16 | 学习形式 | varchar(50) | ✓ | - | - |
| 17 | 民族 | varchar(50) | ✓ | - | - |
| 18 | 政治面貌 | varchar(50) | ✓ | - | - |
| 19 | 户口性质 | varchar(50) | ✓ | - | - |
| 20 | 联系电话 | varchar(30) | ✓ | - | - |
| 21 | 户口所在地 | text | ✓ | - | - |
| 22 | 招生对象 | varchar(100) | ✓ | - | - |
| 23 | 是否随迁子女 | varchar(10) | ✓ | - | - |
| 24 | 注册年份 | varchar(16) | ✓ | - | - |
| 25 | 助学金状态 | varchar(100) | ✓ | - | - |
| 26 | 家长姓名1 | varchar(100) | ✓ | - | - |
| 27 | 家长电话1 | varchar(30) | ✓ | - | - |
| 28 | 家长姓名2 | varchar(100) | ✓ | - | - |
| 29 | 家长电话2 | varchar(30) | ✓ | - | - |
| 30 | 班主任 | varchar(50) | ✓ | - | - |
| 31 | 创建时间 | timestamp | ✓ | - | - |
| 32 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_中专3年花名册_校区年份月份学号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 学, 号, })

#### 索引

- idx_中专3年花名册_校区年份月份 : (校区名称, 年份, 月份) [btree]
- uq_中专3年花名册_校区年份月份学号 [唯一]: (校区名称, 年份, 月份, 学号) [btree]

### 中专3年学籍需注册花名册 {#teaching_quality-中专3年学籍需注册花名册}

**字段数**: 25 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 需注册时间 | varchar(50) | ✓ | - | - |
| 4 | 姓名 | varchar(100) | ✓ | - | - |
| 5 | 性别 | varchar(10) | ✓ | - | - |
| 6 | 身份证号 | varchar(32) | ✓ | - | - |
| 7 | 专业 | varchar(120) | ✓ | - | - |
| 8 | 学制 | varchar(50) | ✓ | - | - |
| 9 | 班级 | varchar(100) | ✓ | - | - |
| 10 | 民族 | varchar(50) | ✓ | - | - |
| 11 | 政治面貌 | varchar(50) | ✓ | - | - |
| 12 | 户口性质 | varchar(50) | ✓ | - | - |
| 13 | 联系电话 | varchar(30) | ✓ | - | - |
| 14 | 户口所在地 | text | ✓ | - | - |
| 15 | 招生对象 | varchar(100) | ✓ | - | - |
| 16 | 是否随迁子女 | varchar(10) | ✓ | - | - |
| 17 | 注册年份 | varchar(16) | ✓ | - | - |
| 18 | 助学金状态 | varchar(100) | ✓ | - | - |
| 19 | 家长姓名1 | varchar(100) | ✓ | - | - |
| 20 | 家长电话1 | varchar(30) | ✓ | - | - |
| 21 | 家长姓名2 | varchar(100) | ✓ | - | - |
| 22 | 家长电话2 | varchar(30) | ✓ | - | - |
| 23 | 班主任 | varchar(50) | ✓ | - | - |
| 24 | 创建时间 | timestamp | ✓ | - | - |
| 25 | 更新时间 | timestamp | ✓ | - | - |

#### 索引

- idx_中专3年学籍需注册花名册_校区 : (校区名称) [btree]

### 企业文化宣讲计划表 {#teaching_quality-企业文化宣讲计划表}

**字段数**: 16 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✓ | - | - |
| 4 | 月份 | int4(32,0) | ✓ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 宣讲时间 | varchar(50) | ✓ | - | - |
| 7 | 宣讲地点 | varchar(200) | ✓ | - | - |
| 8 | 宣讲方式 | varchar(100) | ✓ | - | - |
| 9 | 宣讲主题 | varchar(200) | ✓ | - | - |
| 10 | 宣讲内容概述 | text | ✓ | - | - |
| 11 | 宣讲对象 | varchar(200) | ✓ | - | - |
| 12 | 主讲人 | varchar(100) | ✓ | - | - |
| 13 | 需准备资料 | text | ✓ | - | - |
| 14 | 备注 | text | ✓ | - | - |
| 15 | 创建时间 | timestamp | ✓ | - | - |
| 16 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_企业文化宣讲计划_校区年月序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_企业文化宣讲计划_校区年月 : (校区名称, 年份, 月份) [btree]
- uq_企业文化宣讲计划_校区年月序号 [唯一]: (校区名称, 年份, 月份, 序号) [btree]

### 企业文化考试计划表 {#teaching_quality-企业文化考试计划表}

**字段数**: 17 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 考试时间 | varchar(50) | ✓ | - | - |
| 7 | 考试地点 | varchar(200) | ✓ | - | - |
| 8 | 考试方式 | varchar(100) | ✓ | - | - |
| 9 | 考试主题 | varchar(200) | ✓ | - | - |
| 10 | 考试内容概述 | text | ✓ | - | - |
| 11 | 考试对象 | varchar(200) | ✓ | - | - |
| 12 | 监考人 | varchar(100) | ✓ | - | - |
| 13 | 考场布置 | varchar(200) | ✓ | - | - |
| 14 | 需准备资料 | text | ✓ | - | - |
| 15 | 备注 | text | ✓ | - | - |
| 16 | 创建时间 | timestamp | ✓ | - | - |
| 17 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_企业文化考试计划_维度序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_企业文化考试计划_维度 : (校区名称, 年份, 月份) [btree]
- uq_企业文化考试计划_维度序号 [唯一]: (校区名称, 年份, 月份, 序号) [btree]

### 休学明细表 {#teaching_quality-休学明细表}

**字段数**: 39 | **估计行数**: 45

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✓ | - | - |
| 6 | 学生姓名 | varchar(100) | ✓ | - | - |
| 7 | 性别 | varchar(10) | ✓ | - | - |
| 8 | 原班级 | varchar(100) | ✓ | - | - |
| 9 | 原班主任 | varchar(100) | ✓ | - | - |
| 10 | 日期 | varchar(50) | ✓ | - | - |
| 11 | 休学开始日期 | varchar(50) | ✓ | - | - |
| 12 | 应复学日期 | varchar(50) | ✓ | - | - |
| 13 | 联系电话 | varchar(50) | ✓ | - | - |
| 14 | 实复学日期 | varchar(50) | ✓ | - | - |
| 15 | 复学班级 | varchar(100) | ✓ | - | - |
| 16 | 复学班级班主任 | varchar(100) | ✓ | - | - |
| 17 | 入学时间 | varchar(50) | ✓ | - | - |
| 18 | 入学年龄 | varchar(50) | ✓ | - | - |
| 19 | 身份证号 | varchar(50) | ✓ | - | - |
| 20 | 咨询师 | varchar(100) | ✓ | - | - |
| 21 | 应收学费 | int4(32,0) | ✓ | - | - |
| 22 | 已收学费 | int4(32,0) | ✓ | - | - |
| 23 | 所报专业 | varchar(100) | ✓ | - | - |
| 24 | 学制 | varchar(50) | ✓ | - | - |
| 25 | 是否承诺注册学历 | varchar(10) | ✓ | - | - |
| 26 | 承诺注册学历性质级别名称 | text | ✓ | - | - |
| 27 | 是否已注册中专大专 | varchar(10) | ✓ | - | - |
| 28 | 所注册学校 | varchar(200) | ✓ | - | - |
| 29 | 已上课时数周期时长 | text | ✓ | - | - |
| 30 | 所学过的课程名称 | text | ✓ | - | - |
| 31 | 剩余没学的课程名称及剩余课时数 | text | ✓ | - | - |
| 32 | 学生休学情况说明 | text | ✓ | - | - |
| 33 | 目前学生和家长的想法 | text | ✓ | - | - |
| 34 | 下一步对他的工作计划 | text | ✓ | - | - |
| 35 | 入学协议签署情况 | varchar(100) | ✓ | - | - |
| 36 | 放弃就业声明 | varchar(100) | ✓ | - | - |
| 37 | 备注 | text | ✓ | - | - |
| 38 | 创建时间 | timestamp | ✓ | - | - |
| 39 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 休学明细表_校区名称_年份_月份_身份证号_key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 身, 份, 证, 号, })

#### 索引

- ix_teaching_quality_休学明细表_校区名称 : (校区名称, 年份, 月份) [btree]
- 休学明细表_校区名称_年份_月份_身份证号_key [唯一]: (校区名称, 年份, 月份, 身份证号) [btree]

### 会议记录表 {#teaching_quality-会议记录表}

**字段数**: 11 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 时间 | varchar(100) | ✓ | - | 时间（自由文本） |
| 4 | 地点 | varchar(200) | ✓ | - | 地点 |
| 5 | 主讲 | varchar(100) | ✓ | - | 主讲 |
| 6 | 参与人 | text | ✓ | - | 参与人 |
| 7 | 议题 | text | ✓ | - | 议题 |
| 8 | 问题解决 | text | ✓ | - | 问题解决 |
| 9 | 问题待解决 | text | ✓ | - | 问题待解决 |
| 10 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 11 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_会议记录_校区 : (校区名称) [btree]

### 作业登记表 {#teaching_quality-作业登记表}

**字段数**: 17 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 班级名称 | varchar(100) | ✗ | - | - |
| 4 | 年份 | int4(32,0) | ✗ | - | - |
| 5 | 月份 | int4(32,0) | ✗ | - | - |
| 6 | 序号 | int4(32,0) | ✗ | - | - |
| 7 | 日期 | varchar(20) | ✓ | - | - |
| 8 | 课程名称 | varchar(100) | ✓ | - | - |
| 9 | 章节 | varchar(200) | ✓ | - | - |
| 10 | 班级人数 | int4(32,0) | ✓ | - | - |
| 11 | 班主任 | varchar(50) | ✓ | - | - |
| 12 | 教员 | varchar(50) | ✓ | - | - |
| 13 | 作业提交率 | int4(32,0) | ✓ | - | - |
| 14 | 作业合格率 | int4(32,0) | ✓ | - | - |
| 15 | 备注 | text | ✓ | - | - |
| 16 | 创建时间 | timestamp | ✓ | - | - |
| 17 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_作业登记_维度序号: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_作业登记_维度 : (校区名称, 班级名称, 年份, 月份) [btree]
- uq_作业登记_维度序号 [唯一]: (校区名称, 班级名称, 年份, 月份, 序号) [btree]

### 入职计划监督表 {#teaching_quality-入职计划监督表}

**字段数**: 19 | **估计行数**: 193

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 班级名称 | varchar(100) | ✗ | - | - |
| 4 | 年份 | int4(32,0) | ✗ | - | - |
| 5 | 月份 | int4(32,0) | ✗ | - | - |
| 6 | 序号 | int4(32,0) | ✗ | - | - |
| 7 | 姓名 | varchar(50) | ✓ | - | - |
| 8 | 性别 | varchar(10) | ✓ | - | - |
| 9 | 目前年龄 | varchar(20) | ✓ | - | - |
| 10 | 现有学历 | varchar(50) | ✓ | - | - |
| 11 | 预计就业地区 | varchar(100) | ✓ | - | - |
| 12 | 目标岗位 | text | ✓ | - | - |
| 13 | 目标薪资 | varchar(50) | ✓ | - | - |
| 14 | 负责班主任 | varchar(50) | ✓ | - | - |
| 15 | 负责教员 | varchar(50) | ✓ | - | - |
| 16 | 日记录 | jsonb | ✓ | - | - |
| 17 | 描述 | text | ✓ | - | - |
| 18 | 创建时间 | timestamp | ✓ | - | - |
| 19 | 更新时间 | timestamp | ✓ | - | - |

### 其他中等教育学籍注册花名册 {#teaching_quality-其他中等教育学籍注册花名册}

**字段数**: 32 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 学校名称 | varchar(200) | ✓ | - | - |
| 6 | 注册时间 | varchar(50) | ✓ | - | - |
| 7 | 毕业时间 | varchar(50) | ✓ | - | - |
| 8 | 学号 | varchar(64) | ✗ | - | - |
| 9 | 姓名 | varchar(100) | ✓ | - | - |
| 10 | 性别 | varchar(10) | ✓ | - | - |
| 11 | 身份证号 | varchar(32) | ✓ | - | - |
| 12 | 专业 | varchar(120) | ✓ | - | - |
| 13 | 年级 | varchar(20) | ✓ | - | - |
| 14 | 学制 | varchar(50) | ✓ | - | - |
| 15 | 班级 | varchar(100) | ✓ | - | - |
| 16 | 学习形式 | varchar(50) | ✓ | - | - |
| 17 | 民族 | varchar(50) | ✓ | - | - |
| 18 | 政治面貌 | varchar(50) | ✓ | - | - |
| 19 | 户口性质 | varchar(50) | ✓ | - | - |
| 20 | 联系电话 | varchar(30) | ✓ | - | - |
| 21 | 户口所在地 | text | ✓ | - | - |
| 22 | 招生对象 | varchar(100) | ✓ | - | - |
| 23 | 是否随迁子女 | varchar(10) | ✓ | - | - |
| 24 | 注册年份 | varchar(16) | ✓ | - | - |
| 25 | 助学金状态 | varchar(100) | ✓ | - | - |
| 26 | 家长姓名1 | varchar(100) | ✓ | - | - |
| 27 | 家长电话1 | varchar(30) | ✓ | - | - |
| 28 | 家长姓名2 | varchar(100) | ✓ | - | - |
| 29 | 家长电话2 | varchar(30) | ✓ | - | - |
| 30 | 班主任 | varchar(50) | ✓ | - | - |
| 31 | 创建时间 | timestamp | ✓ | - | - |
| 32 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_其他中等花名册_校区年份月份学号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 学, 号, })

#### 索引

- idx_其他中等花名册_校区年份月份 : (校区名称, 年份, 月份) [btree]
- uq_其他中等花名册_校区年份月份学号 [唯一]: (校区名称, 年份, 月份, 学号) [btree]

### 其他中等教育需注册花名册 {#teaching_quality-其他中等教育需注册花名册}

**字段数**: 25 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 需注册时间 | varchar(50) | ✓ | - | - |
| 4 | 姓名 | varchar(100) | ✓ | - | - |
| 5 | 性别 | varchar(10) | ✓ | - | - |
| 6 | 身份证号 | varchar(32) | ✓ | - | - |
| 7 | 专业 | varchar(120) | ✓ | - | - |
| 8 | 学制 | varchar(50) | ✓ | - | - |
| 9 | 班级 | varchar(100) | ✓ | - | - |
| 10 | 民族 | varchar(50) | ✓ | - | - |
| 11 | 政治面貌 | varchar(50) | ✓ | - | - |
| 12 | 户口性质 | varchar(50) | ✓ | - | - |
| 13 | 联系电话 | varchar(30) | ✓ | - | - |
| 14 | 户口所在地 | text | ✓ | - | - |
| 15 | 招生对象 | varchar(100) | ✓ | - | - |
| 16 | 是否随迁子女 | varchar(10) | ✓ | - | - |
| 17 | 注册年份 | varchar(16) | ✓ | - | - |
| 18 | 助学金状态 | varchar(100) | ✓ | - | - |
| 19 | 家长姓名1 | varchar(100) | ✓ | - | - |
| 20 | 家长电话1 | varchar(30) | ✓ | - | - |
| 21 | 家长姓名2 | varchar(100) | ✓ | - | - |
| 22 | 家长电话2 | varchar(30) | ✓ | - | - |
| 23 | 班主任 | varchar(50) | ✓ | - | - |
| 24 | 创建时间 | timestamp | ✓ | - | - |
| 25 | 更新时间 | timestamp | ✓ | - | - |

#### 索引

- idx_其他中等教育需注册花名册_校区 : (校区名称) [btree]

### 其他情况明细表 {#teaching_quality-其他情况明细表}

**字段数**: 42 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✓ | - | - |
| 6 | 姓名 | varchar(100) | ✓ | - | - |
| 7 | 性别 | varchar(10) | ✓ | - | - |
| 8 | 入学时间 | varchar(50) | ✓ | - | - |
| 9 | 入学年龄 | varchar(50) | ✓ | - | - |
| 10 | 校区来源 | varchar(120) | ✓ | - | - |
| 11 | 咨询师 | varchar(100) | ✓ | - | - |
| 12 | 应收学费金额 | int4(32,0) | ✓ | - | - |
| 13 | 身份证号 | varchar(50) | ✓ | - | - |
| 14 | 所报专业 | varchar(100) | ✓ | - | - |
| 15 | 学制 | varchar(50) | ✓ | - | - |
| 16 | 班主任姓名 | varchar(100) | ✓ | - | - |
| 17 | 学员状态 | varchar(100) | ✓ | - | - |
| 18 | 学历 | varchar(90) | ✓ | - | - |
| 19 | 专业 | varchar(120) | ✓ | - | - |
| 20 | 毕业学校 | varchar(200) | ✓ | - | - |
| 21 | 最高学历证书及性质 | text | ✓ | - | - |
| 22 | 联系电话 | varchar(50) | ✓ | - | - |
| 23 | 家长电话 | varchar(50) | ✓ | - | - |
| 24 | 通信地址 | text | ✓ | - | - |
| 25 | 户口性质 | varchar(50) | ✓ | - | - |
| 26 | 就读方式 | varchar(50) | ✓ | - | - |
| 27 | 现住址 | text | ✓ | - | - |
| 28 | 是否承诺注册学历 | varchar(10) | ✓ | - | - |
| 29 | 承诺注册学历性质级别名称 | text | ✓ | - | - |
| 30 | 是否已注册中专大专 | varchar(10) | ✓ | - | - |
| 31 | 所注册学校 | varchar(200) | ✓ | - | - |
| 32 | 已上课时数周期时长 | text | ✓ | - | - |
| 33 | 所学过的课程名称 | text | ✓ | - | - |
| 34 | 剩余没学的课程名称及剩余课时数 | text | ✓ | - | - |
| 35 | 情况说明 | text | ✓ | - | - |
| 36 | 目前学生和家长的想法 | text | ✓ | - | - |
| 37 | 下一步对他的工作计划 | text | ✓ | - | - |
| 38 | 入学协议签署情况 | varchar(100) | ✓ | - | - |
| 39 | 放弃就业声明 | varchar(100) | ✓ | - | - |
| 40 | 备注 | text | ✓ | - | - |
| 41 | 创建时间 | timestamp | ✓ | - | - |
| 42 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 其他情况明细表_校区名称_年份_月份_身份证_key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 身, 份, 证, 号, })

#### 索引

- ix_teaching_quality_其他情况明细表_校区名称 : (校区名称, 年份, 月份) [btree]
- 其他情况明细表_校区名称_年份_月份_身份证_key [唯一]: (校区名称, 年份, 月份, 身份证号) [btree]

### 其他访谈记录表 {#teaching_quality-其他访谈记录表}

**字段数**: 11 | **估计行数**: 4

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 姓名 | varchar(100) | ✓ | - | - |
| 7 | 访谈时间 | date | ✓ | - | - |
| 8 | 访谈记录 | text | ✓ | - | - |
| 9 | 班主任 | varchar(50) | ✓ | - | - |
| 10 | 创建时间 | timestamp | ✓ | - | - |
| 11 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_其他访谈记录_维度序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 班, 主, 任, ,, 序, 号, })

#### 索引

- idx_其他访谈记录_维度 : (校区名称, 年份, 月份) [btree]
- uq_其他访谈记录_维度序号 [唯一]: (校区名称, 年份, 月份, 班主任, 序号) [btree]

### 其他高等教育学籍注册花名册 {#teaching_quality-其他高等教育学籍注册花名册}

**字段数**: 19 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 姓名 | varchar(100) | ✓ | - | - |
| 7 | 性别 | varchar(10) | ✓ | - | - |
| 8 | 身份证号 | varchar(32) | ✓ | - | - |
| 9 | 学校名称 | varchar(200) | ✓ | - | - |
| 10 | 注册时间 | varchar(50) | ✓ | - | - |
| 11 | 毕业时间 | varchar(50) | ✓ | - | - |
| 12 | 学号 | varchar(100) | ✓ | - | - |
| 13 | 学籍号 | varchar(100) | ✓ | - | - |
| 14 | 学制 | varchar(50) | ✓ | - | - |
| 15 | 学习形式 | varchar(50) | ✓ | - | - |
| 16 | 联系电话 | varchar(30) | ✓ | - | - |
| 17 | 班主任 | varchar(50) | ✓ | - | - |
| 18 | 创建时间 | timestamp | ✓ | - | - |
| 19 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_其他高等花名册_校区年份月份序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_其他高等花名册_校区年份月份 : (校区名称, 年份, 月份) [btree]
- uq_其他高等花名册_校区年份月份序号 [唯一]: (校区名称, 年份, 月份, 序号) [btree]

### 其他高等教育学籍需注册花名册 {#teaching_quality-其他高等教育学籍需注册花名册}

**字段数**: 25 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 需注册时间 | varchar(50) | ✓ | - | - |
| 4 | 姓名 | varchar(100) | ✓ | - | - |
| 5 | 性别 | varchar(10) | ✓ | - | - |
| 6 | 身份证号 | varchar(32) | ✓ | - | - |
| 7 | 专业 | varchar(120) | ✓ | - | - |
| 8 | 学制 | varchar(50) | ✓ | - | - |
| 9 | 班级 | varchar(100) | ✓ | - | - |
| 10 | 民族 | varchar(50) | ✓ | - | - |
| 11 | 政治面貌 | varchar(50) | ✓ | - | - |
| 12 | 户口性质 | varchar(50) | ✓ | - | - |
| 13 | 联系电话 | varchar(30) | ✓ | - | - |
| 14 | 户口所在地 | text | ✓ | - | - |
| 15 | 招生对象 | varchar(100) | ✓ | - | - |
| 16 | 是否随迁子女 | varchar(10) | ✓ | - | - |
| 17 | 注册年份 | varchar(16) | ✓ | - | - |
| 18 | 助学金状态 | varchar(100) | ✓ | - | - |
| 19 | 家长姓名1 | varchar(100) | ✓ | - | - |
| 20 | 家长电话1 | varchar(30) | ✓ | - | - |
| 21 | 家长姓名2 | varchar(100) | ✓ | - | - |
| 22 | 家长电话2 | varchar(30) | ✓ | - | - |
| 23 | 班主任 | varchar(50) | ✓ | - | - |
| 24 | 创建时间 | timestamp | ✓ | - | - |
| 25 | 更新时间 | timestamp | ✓ | - | - |

#### 索引

- idx_其他高等教育学籍需注册花名册_校区 : (校区名称) [btree]

### 升学计划表 {#teaching_quality-升学计划表}

**字段数**: 17 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 班级名称 | varchar(100) | ✓ | - | - |
| 4 | 年份 | int4(32,0) | ✓ | - | - |
| 5 | 月份 | int4(32,0) | ✓ | - | - |
| 6 | 序号 | int4(32,0) | ✗ | - | - |
| 7 | 记录日期 | date | ✓ | - | - |
| 8 | 星期 | varchar(20) | ✓ | - | - |
| 9 | 核心任务 | varchar(20) | ✓ | - | - |
| 10 | 具体操作 | text | ✓ | - | - |
| 11 | 实施地点 | varchar(100) | ✓ | - | - |
| 12 | 实施者 | varchar(50) | ✓ | - | - |
| 13 | 交付内容 | text | ✓ | - | - |
| 14 | 监督人 | varchar(50) | ✓ | - | - |
| 15 | 完成情况 | varchar(20) | ✓ | - | - |
| 16 | 创建时间 | timestamp | ✓ | - | - |
| 17 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_升学计划_校区班级年月序号: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_升学计划_校区班级年月 : (校区名称, 班级名称, 年份, 月份) [btree]
- uq_升学计划_校区班级年月序号 [唯一]: (校区名称, 班级名称, 年份, 月份, 序号) [btree]

### 升学访谈表 {#teaching_quality-升学访谈表}

**字段数**: 12 | **估计行数**: 125

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 班级名称 | varchar(100) | ✓ | - | - |
| 4 | 年份 | int4(32,0) | ✓ | - | - |
| 5 | 月份 | int4(32,0) | ✓ | - | - |
| 6 | 序号 | int4(32,0) | ✗ | - | - |
| 7 | 姓名 | varchar(100) | ✓ | - | - |
| 8 | 访谈内容 | text | ✓ | - | - |
| 9 | 抗拒点 | text | ✓ | - | - |
| 10 | 是否明确升学 | varchar(10) | ✓ | - | - |
| 11 | 创建时间 | timestamp | ✓ | - | - |
| 12 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_升学访谈_校区班级年月序号: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_升学访谈_校区班级年月 : (校区名称, 班级名称, 年份, 月份) [btree]
- uq_升学访谈_校区班级年月序号 [唯一]: (校区名称, 班级名称, 年份, 月份, 序号) [btree]

### 口碑工作自查表 {#teaching_quality-口碑工作自查表}

**字段数**: 11 | **估计行数**: 1,138

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 班主任姓名 | varchar(50) | ✗ | - | - |
| 6 | 事件 | varchar(20) | ✗ | - | - |
| 7 | 详细内容 | varchar(200) | ✗ | - | - |
| 8 | 日序号 | int4(32,0) | ✗ | - | - |
| 9 | 填写内容 | text | ✓ | - | - |
| 10 | 创建时间 | timestamp | ✓ | - | - |
| 11 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_口碑自查_维度行日: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 班, 主, 任, 姓, 名, ,, 事, 件, ,, 详, 细, 内, 容, ,, 日, 序, 号, })

#### 索引

- idx_口碑自查_维度 : (校区名称, 年份, 月份, 班主任姓名) [btree]
- uq_口碑自查_维度行日 [唯一]: (校区名称, 年份, 月份, 班主任姓名, 事件, 详细内容, 日序号) [btree]

### 口碑报名登记明细表 {#teaching_quality-口碑报名登记明细表}

**字段数**: 24 | **估计行数**: 19

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✓ | - | - |
| 6 | 班主任姓名 | varchar(100) | ✓ | - | - |
| 7 | 口碑量姓名 | varchar(100) | ✓ | - | - |
| 8 | 口碑量电话 | varchar(50) | ✓ | - | - |
| 9 | 是否上门 | varchar(10) | ✓ | - | - |
| 10 | 是否报名 | varchar(10) | ✓ | - | - |
| 11 | 报名时间 | varchar(50) | ✓ | - | - |
| 12 | 报名专业 | varchar(100) | ✓ | - | - |
| 13 | 报名学制 | varchar(50) | ✓ | - | - |
| 14 | 应收学费 | int4(32,0) | ✓ | - | - |
| 15 | 实交学费 | int4(32,0) | ✓ | - | - |
| 16 | 是否过课时 | varchar(10) | ✓ | - | - |
| 17 | 是否稳定 | varchar(10) | ✓ | - | - |
| 18 | 是否退费 | varchar(10) | ✓ | - | - |
| 19 | 咨询师 | varchar(100) | ✓ | - | - |
| 20 | 介绍人姓名 | varchar(100) | ✓ | - | - |
| 21 | 口碑介绍关系 | varchar(100) | ✓ | - | - |
| 22 | 口碑来源 | varchar(100) | ✓ | - | - |
| 23 | 创建时间 | timestamp | ✓ | - | - |
| 24 | 更新时间 | timestamp | ✓ | - | - |

#### 索引

- ix_teaching_quality_口碑报名登记明细表_校区名称 : (校区名称, 年份, 月份) [btree]

### 口碑招生个人目标与结果汇总表 {#teaching_quality-口碑招生个人目标与结果汇总表}

**字段数**: 16 | **估计行数**: 43

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 序号 | int4(32,0) | ✗ | - | - |
| 5 | 姓名 | varchar(100) | ✓ | - | - |
| 6 | 目标口碑量 | int4(32,0) | ✓ | - | - |
| 7 | 实际口碑量 | int4(32,0) | ✓ | - | - |
| 8 | 目标上门量 | int4(32,0) | ✓ | - | - |
| 9 | 实际上门量 | int4(32,0) | ✓ | - | - |
| 10 | 目标招生人数 | int4(32,0) | ✓ | - | - |
| 11 | 实际招生人数 | int4(32,0) | ✓ | - | - |
| 12 | 目标收入 | int4(32,0) | ✓ | - | - |
| 13 | 实际收入 | int4(32,0) | ✓ | - | - |
| 14 | 备注 | varchar | ✓ | - | - |
| 15 | 创建时间 | timestamp | ✓ | - | - |
| 16 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_个人口碑招生_维度序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 序, 号, })

#### 索引

- idx_个人口碑招生_校区年份 : (校区名称, 年份) [btree]
- uq_个人口碑招生_维度序号 [唯一]: (校区名称, 年份, 序号) [btree]

### 口碑招生关键点年度明细表 {#teaching_quality-口碑招生关键点年度明细表}

**字段数**: 17 | **估计行数**: 264

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 类别 | varchar(10) | ✗ | - | - |
| 6 | 朋友圈数量 | int4(32,0) | ✓ | - | - |
| 7 | 抖音数量 | int4(32,0) | ✓ | - | - |
| 8 | 快手数量 | int4(32,0) | ✓ | - | - |
| 9 | 小红书数量 | int4(32,0) | ✓ | - | - |
| 10 | 在校生访谈 | int4(32,0) | ✓ | - | - |
| 11 | 毕业生访谈 | int4(32,0) | ✓ | - | - |
| 12 | 家长访谈 | int4(32,0) | ✓ | - | - |
| 13 | 活动次数 | int4(32,0) | ✓ | - | - |
| 14 | 比赛次数 | int4(32,0) | ✓ | - | - |
| 15 | 送考报名次 | int4(32,0) | ✓ | - | - |
| 16 | 创建时间 | timestamp | ✓ | - | - |
| 17 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_口碑年度明细_维度类别: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 类, 别, })

#### 索引

- idx_口碑年度明细_维度 : (校区名称, 年份, 月份) [btree]
- uq_口碑年度明细_维度类别 [唯一]: (校区名称, 年份, 月份, 类别) [btree]

### 口碑招生关键点结果汇总表 {#teaching_quality-口碑招生关键点结果汇总表}

**字段数**: 19 | **估计行数**: 264

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 班主任姓名 | varchar(50) | ✓ | - | - |
| 7 | 朋友圈数量 | int4(32,0) | ✓ | - | - |
| 8 | 抖音数量 | int4(32,0) | ✓ | - | - |
| 9 | 快手数量 | int4(32,0) | ✓ | - | - |
| 10 | 小红书数量 | int4(32,0) | ✓ | - | - |
| 11 | 在校生访谈 | int4(32,0) | ✓ | - | - |
| 12 | 毕业生访谈 | int4(32,0) | ✓ | - | - |
| 13 | 家长访谈 | int4(32,0) | ✓ | - | - |
| 14 | 活动次数 | int4(32,0) | ✓ | - | - |
| 15 | 比赛次数 | int4(32,0) | ✓ | - | - |
| 16 | 送考报名次 | int4(32,0) | ✓ | - | - |
| 17 | 行类型 | varchar(10) | ✗ | - | - |
| 18 | 创建时间 | timestamp | ✓ | - | - |
| 19 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_口碑关键点_维度序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_口碑关键点_维度 : (校区名称, 年份, 月份) [btree]
- uq_口碑关键点_维度序号 [唯一]: (校区名称, 年份, 月份, 序号) [btree]

### 口碑招生每月个人目标与结果表 {#teaching_quality-口碑招生每月个人目标与结果表}

**字段数**: 16 | **估计行数**: 516

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 姓名 | varchar(100) | ✗ | - | - |
| 6 | 目标口碑量 | int4(32,0) | ✓ | - | - |
| 7 | 实际口碑量 | int4(32,0) | ✓ | - | - |
| 8 | 目标上门量 | int4(32,0) | ✓ | - | - |
| 9 | 实际上门量 | int4(32,0) | ✓ | - | - |
| 10 | 目标招生人数 | int4(32,0) | ✓ | - | - |
| 11 | 实际招生人数 | int4(32,0) | ✓ | - | - |
| 12 | 目标收入 | int4(32,0) | ✓ | - | - |
| 13 | 实际收入 | int4(32,0) | ✓ | - | - |
| 14 | 备注 | text | ✓ | - | - |
| 15 | 创建时间 | timestamp | ✓ | - | - |
| 16 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 口碑招生每月个人目_校区名称_年份_月份__key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 姓, 名, })

#### 索引

- ix_teaching_quality_口碑招生每月个人目标与结果表_ : (校区名称, 年份, 月份) [btree]
- 口碑招生每月个人目_校区名称_年份_月份__key [唯一]: (校区名称, 年份, 月份, 姓名) [btree]

### 口碑招生目标与结果汇总表 {#teaching_quality-口碑招生目标与结果汇总表}

**字段数**: 14 | **估计行数**: 120

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 目标口碑量 | int4(32,0) | ✓ | - | - |
| 6 | 实际口碑量 | int4(32,0) | ✓ | - | - |
| 7 | 目标上门量 | int4(32,0) | ✓ | - | - |
| 8 | 实际上门量 | int4(32,0) | ✓ | - | - |
| 9 | 目标招生人数 | int4(32,0) | ✓ | - | - |
| 10 | 实际招生人数 | int4(32,0) | ✓ | - | - |
| 11 | 目标收入 | int4(32,0) | ✓ | - | - |
| 12 | 实际收入 | int4(32,0) | ✓ | - | - |
| 13 | 创建时间 | timestamp | ✓ | - | - |
| 14 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 口碑招生目标与结果汇_校区名称_年份_月份_key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, })

#### 索引

- idx_口碑招生校区年份月份 : (校区名称, 年份, 月份) [btree]
- 口碑招生目标与结果汇_校区名称_年份_月份_key [唯一]: (校区名称, 年份, 月份) [btree]

### 员工访谈表 {#teaching_quality-员工访谈表}

**字段数**: 10 | **估计行数**: 192

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 月份 | int4(32,0) | ✗ | - | 月份(1-12) |
| 5 | 序号 | int4(32,0) | ✗ | - | 行序号 |
| 6 | 访谈对象 | varchar(100) | ✓ | - | 访谈对象 |
| 7 | 访谈时间 | varchar(100) | ✓ | - | 访谈时间（自由文本） |
| 8 | 访谈内容 | text | ✓ | - | 访谈内容 |
| 9 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 10 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_员工访谈_校区年月序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_员工访谈_校区年月 : (校区名称, 年份, 月份) [btree]
- uq_员工访谈_校区年月序号 [唯一]: (校区名称, 年份, 月份, 序号) [btree]

### 国开学籍注册花名册 {#teaching_quality-国开学籍注册花名册}

**字段数**: 19 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 姓名 | varchar(100) | ✓ | - | - |
| 7 | 性别 | varchar(10) | ✓ | - | - |
| 8 | 身份证号 | varchar(32) | ✓ | - | - |
| 9 | 学校名称 | varchar(200) | ✓ | - | - |
| 10 | 注册时间 | varchar(50) | ✓ | - | - |
| 11 | 毕业时间 | varchar(50) | ✓ | - | - |
| 12 | 学号 | varchar(100) | ✓ | - | - |
| 13 | 学籍号 | varchar(100) | ✓ | - | - |
| 14 | 学制 | varchar(50) | ✓ | - | - |
| 15 | 学习形式 | varchar(50) | ✓ | - | - |
| 16 | 联系电话 | varchar(30) | ✓ | - | - |
| 17 | 班主任 | varchar(50) | ✓ | - | - |
| 18 | 创建时间 | timestamp | ✓ | - | - |
| 19 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_国开花名册_校区年份月份序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_国开花名册_校区年份月份 : (校区名称, 年份, 月份) [btree]
- uq_国开花名册_校区年份月份序号 [唯一]: (校区名称, 年份, 月份, 序号) [btree]

### 国开学籍需注册花名册 {#teaching_quality-国开学籍需注册花名册}

**字段数**: 25 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 需注册时间 | varchar(50) | ✓ | - | - |
| 4 | 姓名 | varchar(100) | ✓ | - | - |
| 5 | 性别 | varchar(10) | ✓ | - | - |
| 6 | 身份证号 | varchar(32) | ✓ | - | - |
| 7 | 专业 | varchar(120) | ✓ | - | - |
| 8 | 学制 | varchar(50) | ✓ | - | - |
| 9 | 班级 | varchar(100) | ✓ | - | - |
| 10 | 民族 | varchar(50) | ✓ | - | - |
| 11 | 政治面貌 | varchar(50) | ✓ | - | - |
| 12 | 户口性质 | varchar(50) | ✓ | - | - |
| 13 | 联系电话 | varchar(30) | ✓ | - | - |
| 14 | 户口所在地 | text | ✓ | - | - |
| 15 | 招生对象 | varchar(100) | ✓ | - | - |
| 16 | 是否随迁子女 | varchar(10) | ✓ | - | - |
| 17 | 注册年份 | varchar(16) | ✓ | - | - |
| 18 | 助学金状态 | varchar(100) | ✓ | - | - |
| 19 | 家长姓名1 | varchar(100) | ✓ | - | - |
| 20 | 家长电话1 | varchar(30) | ✓ | - | - |
| 21 | 家长姓名2 | varchar(100) | ✓ | - | - |
| 22 | 家长电话2 | varchar(30) | ✓ | - | - |
| 23 | 班主任 | varchar(50) | ✓ | - | - |
| 24 | 创建时间 | timestamp | ✓ | - | - |
| 25 | 更新时间 | timestamp | ✓ | - | - |

#### 索引

- idx_国开学籍需注册花名册_校区 : (校区名称) [btree]

### 女宿住宿明细表 {#teaching_quality-女宿住宿明细表}

**字段数**: 92 | **估计行数**: 40

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 序号 | int4(32,0) | ✗ | - | - |
| 5 | 宿舍名称 | varchar(200) | ✓ | - | - |
| 6 | 管理老师 | varchar(100) | ✓ | - | - |
| 7 | 往任管理老师列表 | jsonb | ✓ | - | - |
| 8 | 月份缴费数据 | jsonb | ✓ | - | - |
| 9 | 姓名 | varchar(100) | ✓ | - | - |
| 10 | 学生电话 | varchar(50) | ✓ | - | - |
| 11 | 家长电话 | varchar(50) | ✓ | - | - |
| 12 | 性别 | varchar(10) | ✓ | - | - |
| 13 | 对应班主任 | varchar(100) | ✓ | - | - |
| 14 | 入住日期 | varchar(50) | ✓ | - | - |
| 15 | 搬出时间 | varchar(50) | ✓ | - | - |
| 16 | 房间床位数 | int4(32,0) | ✓ | - | - |
| 17 | 已住宿人数 | int4(32,0) | ✓ | - | - |
| 18 | 剩余床位数 | int4(32,0) | ✓ | - | - |
| 19 | 适合新生床位数 | int4(32,0) | ✓ | - | - |
| 20 | 入住房型 | varchar(200) | ✓ | - | - |
| 21 | 是否住宿 | varchar(10) | ✓ | - | - |
| 22 | 缴费单价 | int4(32,0) | ✓ | - | - |
| 23 | 实际缴纳押金 | int4(32,0) | ✓ | - | - |
| 24 | y22DecAmount | int4(32,0) | ✓ | - | - |
| 25 | y22DecPeriod | varchar(200) | ✓ | - | - |
| 26 | y22DecHeating | int4(32,0) | ✓ | - | - |
| 27 | y22DecNextAmount | int4(32,0) | ✓ | - | - |
| 28 | y22DecNextTime | varchar(100) | ✓ | - | - |
| 29 | y23JanAmount | int4(32,0) | ✓ | - | - |
| 30 | y23JanPeriod | varchar(200) | ✓ | - | - |
| 31 | y23JanHeating | int4(32,0) | ✓ | - | - |
| 32 | y23JanNextAmount | int4(32,0) | ✓ | - | - |
| 33 | y23JanNextTime | varchar(100) | ✓ | - | - |
| 34 | y23FebAmount | int4(32,0) | ✓ | - | - |
| 35 | y23FebPeriod | varchar(200) | ✓ | - | - |
| 36 | y23FebHeating | int4(32,0) | ✓ | - | - |
| 37 | y23FebNextAmount | int4(32,0) | ✓ | - | - |
| 38 | y23FebNextTime | varchar(100) | ✓ | - | - |
| 39 | y23MarAmount | int4(32,0) | ✓ | - | - |
| 40 | y23MarPeriod | varchar(200) | ✓ | - | - |
| 41 | y23MarHeating | int4(32,0) | ✓ | - | - |
| 42 | y23MarNextAmount | int4(32,0) | ✓ | - | - |
| 43 | y23MarNextTime | varchar(100) | ✓ | - | - |
| 44 | y23AprAmount | int4(32,0) | ✓ | - | - |
| 45 | y23AprPeriod | varchar(200) | ✓ | - | - |
| 46 | y23AprHeating | int4(32,0) | ✓ | - | - |
| 47 | y23AprNextAmount | int4(32,0) | ✓ | - | - |
| 48 | y23AprNextTime | varchar(100) | ✓ | - | - |
| 49 | y23MayAmount | int4(32,0) | ✓ | - | - |
| 50 | y23MayPeriod | varchar(200) | ✓ | - | - |
| 51 | y23MayHeating | int4(32,0) | ✓ | - | - |
| 52 | y23MayNextAmount | int4(32,0) | ✓ | - | - |
| 53 | y23MayNextTime | varchar(100) | ✓ | - | - |
| 54 | y23JunAmount | int4(32,0) | ✓ | - | - |
| 55 | y23JunPeriod | varchar(200) | ✓ | - | - |
| 56 | y23JunHeating | int4(32,0) | ✓ | - | - |
| 57 | y23JunNextAmount | int4(32,0) | ✓ | - | - |
| 58 | y23JunNextTime | varchar(100) | ✓ | - | - |
| 59 | y23JulAmount | int4(32,0) | ✓ | - | - |
| 60 | y23JulPeriod | varchar(200) | ✓ | - | - |
| 61 | y23JulHeating | int4(32,0) | ✓ | - | - |
| 62 | y23JulNextAmount | int4(32,0) | ✓ | - | - |
| 63 | y23JulNextTime | varchar(100) | ✓ | - | - |
| 64 | y23AugAmount | int4(32,0) | ✓ | - | - |
| 65 | y23AugPeriod | varchar(200) | ✓ | - | - |
| 66 | y23AugHeating | int4(32,0) | ✓ | - | - |
| 67 | y23AugNextAmount | int4(32,0) | ✓ | - | - |
| 68 | y23AugNextTime | varchar(100) | ✓ | - | - |
| 69 | y23SepAmount | int4(32,0) | ✓ | - | - |
| 70 | y23SepPeriod | varchar(200) | ✓ | - | - |
| 71 | y23SepHeating | int4(32,0) | ✓ | - | - |
| 72 | y23SepNextAmount | int4(32,0) | ✓ | - | - |
| 73 | y23SepNextTime | varchar(100) | ✓ | - | - |
| 74 | y23OctAmount | int4(32,0) | ✓ | - | - |
| 75 | y23OctPeriod | varchar(200) | ✓ | - | - |
| 76 | y23OctHeating | int4(32,0) | ✓ | - | - |
| 77 | y23OctNextAmount | int4(32,0) | ✓ | - | - |
| 78 | y23OctNextTime | varchar(100) | ✓ | - | - |
| 79 | y23NovAmount | int4(32,0) | ✓ | - | - |
| 80 | y23NovPeriod | varchar(200) | ✓ | - | - |
| 81 | y23NovHeating | int4(32,0) | ✓ | - | - |
| 82 | y23NovNextAmount | int4(32,0) | ✓ | - | - |
| 83 | y23NovNextTime | varchar(100) | ✓ | - | - |
| 84 | y23DecAmount | int4(32,0) | ✓ | - | - |
| 85 | y23DecPeriod | varchar(200) | ✓ | - | - |
| 86 | y23DecHeating | int4(32,0) | ✓ | - | - |
| 87 | y23DecNextAmount | int4(32,0) | ✓ | - | - |
| 88 | y23DecNextTime | varchar(100) | ✓ | - | - |
| 89 | 住宿费小计 | int4(32,0) | ✓ | - | - |
| 90 | 备注 | text | ✓ | - | - |
| 91 | 创建时间 | timestamp | ✓ | - | - |
| 92 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 女宿住宿明细表_校区名称_年份_序号_key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 序, 号, })

#### 索引

- ix_teaching_quality_女宿住宿明细表_校区名称 : (校区名称, 年份) [btree]
- 女宿住宿明细表_校区名称_年份_序号_key [唯一]: (校区名称, 年份, 序号) [btree]

### 学员压力面试成绩登记表 {#teaching_quality-学员压力面试成绩登记表}

**字段数**: 53 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 专业名称 | varchar(100) | ✓ | - | - |
| 4 | 班级名称 | varchar(100) | ✓ | - | - |
| 5 | 课程名称 | varchar(100) | ✓ | - | - |
| 6 | 年份 | int4(32,0) | ✗ | - | - |
| 7 | 月份 | int4(32,0) | ✗ | - | - |
| 8 | 学号 | varchar(50) | ✗ | - | - |
| 9 | 学员姓名 | varchar(50) | ✓ | - | - |
| 10 | 强化人数 | int4(32,0) | ✓ | - | - |
| 11 | 面试次数 | int4(32,0) | ✓ | - | - |
| 12 | 应面试数量 | int4(32,0) | ✓ | - | - |
| 13 | 实际面试数量 | int4(32,0) | ✓ | - | - |
| 14 | 合格数量 | int4(32,0) | ✓ | - | - |
| 15 | 教员姓名 | varchar(50) | ✓ | - | - |
| 16 | 班主任姓名 | varchar(50) | ✓ | - | - |
| 17 | 项目1日期 | varchar(20) | ✓ | - | - |
| 18 | 项目1教员1分 | float8(53) | ✓ | - | - |
| 19 | 项目1教员2分 | float8(53) | ✓ | - | - |
| 20 | 项目1教员3分 | float8(53) | ✓ | - | - |
| 21 | 项目1班主任1分 | float8(53) | ✓ | - | - |
| 22 | 项目1班主任2分 | float8(53) | ✓ | - | - |
| 23 | 项目1平均分 | float8(53) | ✓ | - | - |
| 24 | 项目2日期 | varchar(20) | ✓ | - | - |
| 25 | 项目2教员1分 | float8(53) | ✓ | - | - |
| 26 | 项目2教员2分 | float8(53) | ✓ | - | - |
| 27 | 项目2教员3分 | float8(53) | ✓ | - | - |
| 28 | 项目2班主任1分 | float8(53) | ✓ | - | - |
| 29 | 项目2班主任2分 | float8(53) | ✓ | - | - |
| 30 | 项目2平均分 | float8(53) | ✓ | - | - |
| 31 | 项目3日期 | varchar(20) | ✓ | - | - |
| 32 | 项目3教员1分 | float8(53) | ✓ | - | - |
| 33 | 项目3教员2分 | float8(53) | ✓ | - | - |
| 34 | 项目3教员3分 | float8(53) | ✓ | - | - |
| 35 | 项目3班主任1分 | float8(53) | ✓ | - | - |
| 36 | 项目3班主任2分 | float8(53) | ✓ | - | - |
| 37 | 项目3平均分 | float8(53) | ✓ | - | - |
| 38 | 项目4日期 | varchar(20) | ✓ | - | - |
| 39 | 项目4教员1分 | float8(53) | ✓ | - | - |
| 40 | 项目4教员2分 | float8(53) | ✓ | - | - |
| 41 | 项目4教员3分 | float8(53) | ✓ | - | - |
| 42 | 项目4班主任1分 | float8(53) | ✓ | - | - |
| 43 | 项目4班主任2分 | float8(53) | ✓ | - | - |
| 44 | 项目4平均分 | float8(53) | ✓ | - | - |
| 45 | 项目5日期 | varchar(20) | ✓ | - | - |
| 46 | 项目5教员1分 | float8(53) | ✓ | - | - |
| 47 | 项目5教员2分 | float8(53) | ✓ | - | - |
| 48 | 项目5教员3分 | float8(53) | ✓ | - | - |
| 49 | 项目5班主任1分 | float8(53) | ✓ | - | - |
| 50 | 项目5班主任2分 | float8(53) | ✓ | - | - |
| 51 | 项目5平均分 | float8(53) | ✓ | - | - |
| 52 | 创建时间 | timestamp | ✓ | - | - |
| 53 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_压力面试成绩_维度学号: ({, 校, 区, 名, 称, ,, 专, 业, 名, 称, ,, 班, 级, 名, 称, ,, 课, 程, 名, 称, ,, 年, 份, ,, 月, 份, ,, 学, 号, })

#### 索引

- idx_压力面试成绩_维度 : (校区名称, 专业名称, 班级名称, 课程名称, 年份, 月份) [btree]
- uq_压力面试成绩_维度学号 [唯一]: (校区名称, 专业名称, 班级名称, 课程名称, 年份, 月份, 学号) [btree]

### 学员访谈记录表 {#teaching_quality-学员访谈记录表}

**字段数**: 18 | **估计行数**: 865

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 访谈类型 | varchar(20) | ✗ | - | - |
| 6 | 序号 | int4(32,0) | ✗ | - | - |
| 7 | 姓名 | varchar(100) | ✓ | - | - |
| 8 | 专业名称 | varchar(100) | ✓ | - | - |
| 9 | 班级 | varchar(100) | ✓ | - | - |
| 10 | 咨询师 | varchar(50) | ✓ | - | - |
| 11 | 班主任 | varchar(50) | ✓ | - | - |
| 12 | 学历 | varchar(50) | ✓ | - | - |
| 13 | 籍贯 | varchar(100) | ✓ | - | - |
| 14 | 入学时间 | date | ✓ | - | - |
| 15 | 访谈时间 | date | ✓ | - | - |
| 16 | 访谈记录 | text | ✓ | - | - |
| 17 | 创建时间 | timestamp | ✓ | - | - |
| 18 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_访谈记录_维度序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 访, 谈, 类, 型, ,, 班, 主, 任, ,, 序, 号, })

#### 索引

- idx_访谈记录_维度 : (校区名称, 年份, 月份, 访谈类型) [btree]
- uq_访谈记录_维度序号 [唯一]: (校区名称, 年份, 月份, 访谈类型, 班主任, 序号) [btree]

### 家长访谈记录表 {#teaching_quality-家长访谈记录表}

**字段数**: 15 | **估计行数**: 764

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 姓名 | varchar(100) | ✓ | - | - |
| 7 | 咨询师 | varchar(50) | ✓ | - | - |
| 8 | 学历 | varchar(50) | ✓ | - | - |
| 9 | 籍贯 | varchar(100) | ✓ | - | - |
| 10 | 入学时间 | date | ✓ | - | - |
| 11 | 访谈时间 | date | ✓ | - | - |
| 12 | 访谈记录 | text | ✓ | - | - |
| 13 | 班主任 | varchar(50) | ✓ | - | - |
| 14 | 创建时间 | timestamp | ✓ | - | - |
| 15 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_家长访谈记录_维度序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 班, 主, 任, ,, 序, 号, })

#### 索引

- idx_家长访谈记录_维度 : (校区名称, 年份, 月份) [btree]
- uq_家长访谈记录_维度序号 [唯一]: (校区名称, 年份, 月份, 班主任, 序号) [btree]

### 宿舍租赁及缴费信息表 {#teaching_quality-宿舍租赁及缴费信息表}

**字段数**: 52 | **估计行数**: 22

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 序号 | int4(32,0) | ✗ | - | - |
| 5 | 宿舍简称 | varchar(100) | ✓ | - | - |
| 6 | 地址房号 | varchar(200) | ✓ | - | - |
| 7 | 房东姓名 | varchar(100) | ✓ | - | - |
| 8 | 联系方式 | varchar(100) | ✓ | - | - |
| 9 | 平米 | varchar(50) | ✓ | - | - |
| 10 | 租期 | varchar(100) | ✓ | - | - |
| 11 | 付款方式 | varchar(100) | ✓ | - | - |
| 12 | 租金 | int4(32,0) | ✓ | - | - |
| 13 | 押金 | int4(32,0) | ✓ | - | - |
| 14 | 收款信息 | text | ✓ | - | - |
| 15 | 电表号 | varchar(100) | ✓ | - | - |
| 16 | 取暖卡号 | varchar(100) | ✓ | - | - |
| 17 | 水卡 | varchar(100) | ✓ | - | - |
| 18 | 暖气费缴费方式 | varchar(100) | ✓ | - | - |
| 19 | 暖气费缴费金额 | int4(32,0) | ✓ | - | - |
| 20 | 首租租金 | int4(32,0) | ✓ | - | - |
| 21 | 首租租期 | varchar(200) | ✓ | - | - |
| 22 | 一月租金 | int4(32,0) | ✓ | - | - |
| 23 | 一月租期 | varchar(200) | ✓ | - | - |
| 24 | 二月租金 | int4(32,0) | ✓ | - | - |
| 25 | 二月租期 | varchar(200) | ✓ | - | - |
| 26 | 三月租金 | int4(32,0) | ✓ | - | - |
| 27 | 三月租期 | varchar(200) | ✓ | - | - |
| 28 | 四月租金 | int4(32,0) | ✓ | - | - |
| 29 | 四月租期 | varchar(200) | ✓ | - | - |
| 30 | 五月租金 | int4(32,0) | ✓ | - | - |
| 31 | 五月租期 | varchar(200) | ✓ | - | - |
| 32 | 六月租金 | int4(32,0) | ✓ | - | - |
| 33 | 六月租期 | varchar(200) | ✓ | - | - |
| 34 | 七月租金 | int4(32,0) | ✓ | - | - |
| 35 | 七月租期 | varchar(200) | ✓ | - | - |
| 36 | 八月租金 | int4(32,0) | ✓ | - | - |
| 37 | 八月租期 | varchar(200) | ✓ | - | - |
| 38 | 九月租金 | int4(32,0) | ✓ | - | - |
| 39 | 九月租期 | varchar(200) | ✓ | - | - |
| 40 | 十月租金 | int4(32,0) | ✓ | - | - |
| 41 | 十月租期 | varchar(200) | ✓ | - | - |
| 42 | 十一月租金 | int4(32,0) | ✓ | - | - |
| 43 | 十一月租期 | varchar(200) | ✓ | - | - |
| 44 | 十二月租金 | int4(32,0) | ✓ | - | - |
| 45 | 十二月租期 | varchar(200) | ✓ | - | - |
| 46 | 其他月份 | varchar(200) | ✓ | - | - |
| 47 | 宿舍原始状态 | varchar(200) | ✓ | - | - |
| 48 | 签约人 | varchar(100) | ✓ | - | - |
| 49 | 宿舍管理老师 | varchar(100) | ✓ | - | - |
| 50 | 备注 | text | ✓ | - | - |
| 51 | 创建时间 | timestamp | ✓ | - | - |
| 52 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 宿舍租赁及缴费信息表_校区名称_年份_序号_key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 序, 号, })

#### 索引

- ix_teaching_quality_宿舍租赁及缴费信息表_校区名称 : (校区名称, 年份) [btree]
- 宿舍租赁及缴费信息表_校区名称_年份_序号_key [唯一]: (校区名称, 年份, 序号) [btree]

### 宿舍管理月度自查统计表 {#teaching_quality-宿舍管理月度自查统计表}

**字段数**: 18 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 管理老师 | varchar(50) | ✗ | - | - |
| 6 | 序号 | int4(32,0) | ✗ | - | - |
| 7 | 宿舍名称 | varchar(100) | ✓ | - | - |
| 8 | 住宿人数 | int4(32,0) | ✓ | - | - |
| 9 | 是否有投诉或重大事故 | varchar(10) | ✓ | - | - |
| 10 | 是否每日正常查寝 | varchar(10) | ✓ | - | - |
| 11 | 是否按时都已收取住宿费 | varchar(10) | ✓ | - | - |
| 12 | 是否每周开宿舍会 | varchar(10) | ✓ | - | - |
| 13 | 是否每周检查卫生 | varchar(10) | ✓ | - | - |
| 14 | 是否及时解决宿舍问题 | text | ✓ | - | - |
| 15 | 学员纪律 | text | ✓ | - | - |
| 16 | 备注 | text | ✓ | - | - |
| 17 | 创建时间 | timestamp | ✓ | - | - |
| 18 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_宿舍自查_维度序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 管, 理, 老, 师, ,, 序, 号, })

#### 索引

- idx_宿舍自查_维度 : (校区名称, 年份, 月份) [btree]
- uq_宿舍自查_维度序号 [唯一]: (校区名称, 年份, 月份, 管理老师, 序号) [btree]

### 宿舍统计月汇总表 {#teaching_quality-宿舍统计月汇总表}

**字段数**: 22 | **估计行数**: 120

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 在校生数 | int4(32,0) | ✓ | - | - |
| 6 | 宿舍总数量 | int4(32,0) | ✓ | - | - |
| 7 | 住宿总人数 | int4(32,0) | ✓ | - | - |
| 8 | 男宿总数量 | int4(32,0) | ✓ | - | - |
| 9 | 男宿总人数 | int4(32,0) | ✓ | - | - |
| 10 | 男宿空床位总数量 | int4(32,0) | ✓ | - | - |
| 11 | 适合男新生床位数 | int4(32,0) | ✓ | - | - |
| 12 | 女宿总数量 | int4(32,0) | ✓ | - | - |
| 13 | 女宿总人数 | int4(32,0) | ✓ | - | - |
| 14 | 女宿空床位总数量 | int4(32,0) | ✓ | - | - |
| 15 | 适合女新生住宿床位 | int4(32,0) | ✓ | - | - |
| 16 | 计划租宿舍数量 | int4(32,0) | ✓ | - | - |
| 17 | 实际租宿舍数量 | int4(32,0) | ✓ | - | - |
| 18 | 计划退宿舍数量 | int4(32,0) | ✓ | - | - |
| 19 | 实际退宿舍数量 | int4(32,0) | ✓ | - | - |
| 20 | 备注 | text | ✓ | - | - |
| 21 | 创建时间 | timestamp | ✓ | - | - |
| 22 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_宿舍统计汇总_校区年份月份: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, })

#### 索引

- idx_宿舍统计汇总_校区年份 : (校区名称, 年份) [btree]
- uq_宿舍统计汇总_校区年份月份 [唯一]: (校区名称, 年份, 月份) [btree]

### 寒暑假学生明细表 {#teaching_quality-寒暑假学生明细表}

**字段数**: 42 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✓ | - | - |
| 6 | 学生姓名 | varchar(100) | ✓ | - | - |
| 7 | 性别 | varchar(10) | ✓ | - | - |
| 8 | 原班级 | varchar(100) | ✓ | - | - |
| 9 | 原班主任 | varchar(100) | ✓ | - | - |
| 10 | 入学时间 | varchar(50) | ✓ | - | - |
| 11 | 第一次离校时间 | varchar(50) | ✓ | - | - |
| 12 | 联系电话 | varchar(50) | ✓ | - | - |
| 13 | 第二次应复学时间 | varchar(50) | ✓ | - | - |
| 14 | 第二次实际复学时间 | varchar(50) | ✓ | - | - |
| 15 | 第二次离校时间 | varchar(50) | ✓ | - | - |
| 16 | 第二次班主任 | varchar(100) | ✓ | - | - |
| 17 | 第三次应复学时间 | varchar(50) | ✓ | - | - |
| 18 | 第三次实际复学时间 | varchar(50) | ✓ | - | - |
| 19 | 第三次离校时间 | varchar(50) | ✓ | - | - |
| 20 | 第三次班主任 | varchar(100) | ✓ | - | - |
| 21 | 入学年龄 | varchar(50) | ✓ | - | - |
| 22 | 身份证号 | varchar(50) | ✓ | - | - |
| 23 | 咨询师 | varchar(100) | ✓ | - | - |
| 24 | 应收学费 | int4(32,0) | ✓ | - | - |
| 25 | 已收学费 | int4(32,0) | ✓ | - | - |
| 26 | 所报专业 | varchar(100) | ✓ | - | - |
| 27 | 学制 | varchar(50) | ✓ | - | - |
| 28 | 是否承诺注册学历 | varchar(10) | ✓ | - | - |
| 29 | 承诺注册学历性质级别名称 | text | ✓ | - | - |
| 30 | 是否已注册中专大专 | varchar(10) | ✓ | - | - |
| 31 | 所注册学校 | varchar(200) | ✓ | - | - |
| 32 | 已上课时数周期时长 | text | ✓ | - | - |
| 33 | 所学过的课程名称 | text | ✓ | - | - |
| 34 | 剩余没学的课程名称及剩余课时数 | text | ✓ | - | - |
| 35 | 学生寒暑假情况说明 | text | ✓ | - | - |
| 36 | 目前学生和家长的想法 | text | ✓ | - | - |
| 37 | 下一步对他的工作计划 | text | ✓ | - | - |
| 38 | 入学协议签署情况 | varchar(100) | ✓ | - | - |
| 39 | 放弃就业声明 | varchar(100) | ✓ | - | - |
| 40 | 备注 | text | ✓ | - | - |
| 41 | 创建时间 | timestamp | ✓ | - | - |
| 42 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 寒暑假学生明细表_校区名称_年份_月份_身份_key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 身, 份, 证, 号, })

#### 索引

- ix_teaching_quality_寒暑假学生明细表_校区名称 : (校区名称, 年份, 月份) [btree]
- 寒暑假学生明细表_校区名称_年份_月份_身份_key [唯一]: (校区名称, 年份, 月份, 身份证号) [btree]

### 就业期计划监督表 {#teaching_quality-就业期计划监督表}

**字段数**: 23 | **估计行数**: 299

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 班级名称 | varchar(100) | ✗ | - | - |
| 4 | 年份 | int4(32,0) | ✗ | - | - |
| 5 | 月份 | int4(32,0) | ✗ | - | - |
| 6 | 序号 | int4(32,0) | ✗ | - | - |
| 7 | 需就业人数 | int4(32,0) | ✓ | - | - |
| 8 | 就业周期 | varchar(100) | ✓ | - | - |
| 9 | 目标平均薪资 | int4(32,0) | ✓ | - | - |
| 10 | 负责班主任 | varchar(50) | ✓ | - | - |
| 11 | 负责教员 | varchar(50) | ✓ | - | - |
| 12 | 日期 | varchar(50) | ✓ | - | - |
| 13 | 形式地点 | varchar(160) | ✓ | - | - |
| 14 | 工作内容 | text | ✓ | - | - |
| 15 | 工作目标 | text | ✓ | - | - |
| 16 | 如何做 | text | ✓ | - | - |
| 17 | 实际工作结果 | text | ✓ | - | - |
| 18 | 班主任 | varchar(100) | ✓ | - | - |
| 19 | 教员 | varchar(100) | ✓ | - | - |
| 20 | 监督人 | varchar(100) | ✓ | - | - |
| 21 | 备注 | text | ✓ | - | - |
| 22 | 创建时间 | timestamp | ✓ | - | - |
| 23 | 更新时间 | timestamp | ✓ | - | - |

### 当月新生维稳明细表 {#teaching_quality-当月新生维稳明细表}

**字段数**: 29 | **估计行数**: 18

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✓ | - | - |
| 6 | 班主任姓名 | varchar(100) | ✓ | - | - |
| 7 | 新生姓名 | varchar(100) | ✓ | - | - |
| 8 | 报名时间 | varchar(50) | ✓ | - | - |
| 9 | 报道时间 | varchar(50) | ✓ | - | - |
| 10 | 报名专业 | varchar(100) | ✓ | - | - |
| 11 | 报名学制 | varchar(50) | ✓ | - | - |
| 12 | 应收学费 | int4(32,0) | ✓ | - | - |
| 13 | 报名交费金额 | int4(32,0) | ✓ | - | - |
| 14 | 补款金额 | int4(32,0) | ✓ | - | - |
| 15 | 仍欠费金额 | int4(32,0) | ✓ | - | - |
| 16 | 是否全款 | varchar(10) | ✓ | - | - |
| 17 | 是否贷款 | varchar(10) | ✓ | - | - |
| 18 | 是否过课时 | varchar(10) | ✓ | - | - |
| 19 | 试学周期 | varchar(100) | ✓ | - | - |
| 20 | 是否退费 | varchar(10) | ✓ | - | - |
| 21 | 退费时间 | varchar(50) | ✓ | - | - |
| 22 | 退费情况说明 | text | ✓ | - | - |
| 23 | 咨询师 | varchar(100) | ✓ | - | - |
| 24 | 教员 | varchar(100) | ✓ | - | - |
| 25 | 是否住宿 | varchar(10) | ✓ | - | - |
| 26 | 宿舍名 | varchar(200) | ✓ | - | - |
| 27 | 备注 | text | ✓ | - | - |
| 28 | 创建时间 | timestamp | ✓ | - | - |
| 29 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 当月新生维稳明细表_校区名称_年份_月份_序_key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- ix_teaching_quality_当月新生维稳明细表_校区名称 : (校区名称, 年份, 月份) [btree]
- 当月新生维稳明细表_校区名称_年份_月份_序_key [唯一]: (校区名称, 年份, 月份, 序号) [btree]

### 成考学籍注册花名册 {#teaching_quality-成考学籍注册花名册}

**字段数**: 19 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 姓名 | varchar(100) | ✓ | - | - |
| 7 | 性别 | varchar(10) | ✓ | - | - |
| 8 | 身份证号 | varchar(32) | ✓ | - | - |
| 9 | 学校名称 | varchar(200) | ✓ | - | - |
| 10 | 注册时间 | varchar(50) | ✓ | - | - |
| 11 | 毕业时间 | varchar(50) | ✓ | - | - |
| 12 | 学号 | varchar(100) | ✓ | - | - |
| 13 | 学籍号 | varchar(100) | ✓ | - | - |
| 14 | 学制 | varchar(50) | ✓ | - | - |
| 15 | 学习形式 | varchar(50) | ✓ | - | - |
| 16 | 联系电话 | varchar(30) | ✓ | - | - |
| 17 | 班主任 | varchar(50) | ✓ | - | - |
| 18 | 创建时间 | timestamp | ✓ | - | - |
| 19 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_成考花名册_校区年份月份序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_成考花名册_校区年份月份 : (校区名称, 年份, 月份) [btree]
- uq_成考花名册_校区年份月份序号 [唯一]: (校区名称, 年份, 月份, 序号) [btree]

### 成考需注册花名册 {#teaching_quality-成考需注册花名册}

**字段数**: 25 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 需注册时间 | varchar(50) | ✓ | - | - |
| 4 | 姓名 | varchar(100) | ✓ | - | - |
| 5 | 性别 | varchar(10) | ✓ | - | - |
| 6 | 身份证号 | varchar(32) | ✓ | - | - |
| 7 | 专业 | varchar(120) | ✓ | - | - |
| 8 | 学制 | varchar(50) | ✓ | - | - |
| 9 | 班级 | varchar(100) | ✓ | - | - |
| 10 | 民族 | varchar(50) | ✓ | - | - |
| 11 | 政治面貌 | varchar(50) | ✓ | - | - |
| 12 | 户口性质 | varchar(50) | ✓ | - | - |
| 13 | 联系电话 | varchar(30) | ✓ | - | - |
| 14 | 户口所在地 | text | ✓ | - | - |
| 15 | 招生对象 | varchar(100) | ✓ | - | - |
| 16 | 是否随迁子女 | varchar(10) | ✓ | - | - |
| 17 | 注册年份 | varchar(16) | ✓ | - | - |
| 18 | 助学金状态 | varchar(100) | ✓ | - | - |
| 19 | 家长姓名1 | varchar(100) | ✓ | - | - |
| 20 | 家长电话1 | varchar(30) | ✓ | - | - |
| 21 | 家长姓名2 | varchar(100) | ✓ | - | - |
| 22 | 家长电话2 | varchar(30) | ✓ | - | - |
| 23 | 班主任 | varchar(50) | ✓ | - | - |
| 24 | 创建时间 | timestamp | ✓ | - | - |
| 25 | 更新时间 | timestamp | ✓ | - | - |

#### 索引

- idx_成考需注册花名册_校区 : (校区名称) [btree]

### 教质副经理功能分析月表 {#teaching_quality-教质副经理功能分析月表}

**字段数**: 22 | **估计行数**: 25

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 姓名 | varchar(50) | ✗ | - | - |
| 6 | 价值观 | int4(32,0) | ✓ | - | - |
| 7 | 责任感 | int4(32,0) | ✓ | - | - |
| 8 | 执行力 | int4(32,0) | ✓ | - | - |
| 9 | 计划 | int4(32,0) | ✓ | - | - |
| 10 | 组织 | int4(32,0) | ✓ | - | - |
| 11 | 领导 | int4(32,0) | ✓ | - | - |
| 12 | 控制 | int4(32,0) | ✓ | - | - |
| 13 | 学员就业 | int4(32,0) | ✓ | - | - |
| 14 | 口碑招生 | int4(32,0) | ✓ | - | - |
| 15 | 学员流失 | int4(32,0) | ✓ | - | - |
| 16 | 升学 | int4(32,0) | ✓ | - | - |
| 17 | 教务管理能力 | int4(32,0) | ✓ | - | - |
| 18 | 宿舍管理能力 | int4(32,0) | ✓ | - | - |
| 19 | 合计分数 | float8(53) | ✓ | - | 平均分（13个评分项的平均值） |
| 20 | 备注 | text | ✓ | - | - |
| 21 | 创建时间 | timestamp | ✓ | - | - |
| 22 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_教质副经理功能分析_校区年份月份姓名: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 姓, 名, })

#### 索引

- idx_教质副经理功能分析_校区年份 : (校区名称, 年份) [btree]
- idx_教质副经理功能分析_校区年份月份 : (校区名称, 年份, 月份) [btree]
- uq_教质副经理功能分析_校区年份月份姓名 [唯一]: (校区名称, 年份, 月份, 姓名) [btree]

### 教质经理KPI计划表 {#teaching_quality-教质经理KPI计划表}

**字段数**: 20 | **估计行数**: 63

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✓ | - | 年份 |
| 4 | 月份 | int4(32,0) | ✓ | - | 月份(1-12) |
| 5 | 序号 | int4(32,0) | ✗ | - | 序号 |
| 6 | 姓名 | varchar(50) | ✓ | - | 姓名 |
| 7 | 项目指标 | varchar(50) | ✓ | - | 项目指标 |
| 8 | KPI指标 | varchar(50) | ✓ | - | KPI指标 |
| 9 | KPI名称 | varchar(200) | ✓ | - | KPI名称 |
| 10 | 计算细则 | text | ✓ | - | 计算细则 |
| 11 | 数据来源 | varchar(100) | ✓ | - | 数据来源/考核 |
| 12 | 权重 | float8(53) | ✓ | - | 权重 |
| 13 | 项目描述 | text | ✓ | - | 项目描述 |
| 14 | 自我打分 | float8(53) | ✓ | - | 自我打分 |
| 15 | 上级领导打分 | float8(53) | ✓ | - | 上级领导打分 |
| 16 | KPI值 | float8(53) | ✓ | - | KPI值 |
| 17 | 备注 | text | ✓ | - | 备注 |
| 18 | 行类型 | varchar(20) | ✓ | - | 行类型 data/total |
| 19 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 20 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_教质经理kpi_校区年月姓名序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 姓, 名, ,, 序, 号, })

#### 索引

- idx_教质经理kpi_校区年月 : (校区名称, 年份, 月份) [btree]
- uq_教质经理kpi_校区年月姓名序号 [唯一]: (校区名称, 年份, 月份, 姓名, 序号) [btree]

### 教质经理功能分析月表 {#teaching_quality-教质经理功能分析月表}

**字段数**: 22 | **估计行数**: 50

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 姓名 | varchar(50) | ✗ | - | - |
| 6 | 价值观 | int4(32,0) | ✓ | - | - |
| 7 | 责任感 | int4(32,0) | ✓ | - | - |
| 8 | 执行力 | int4(32,0) | ✓ | - | - |
| 9 | 计划 | int4(32,0) | ✓ | - | - |
| 10 | 组织 | int4(32,0) | ✓ | - | - |
| 11 | 领导 | int4(32,0) | ✓ | - | - |
| 12 | 控制 | int4(32,0) | ✓ | - | - |
| 13 | 学员就业 | int4(32,0) | ✓ | - | - |
| 14 | 口碑招生 | int4(32,0) | ✓ | - | - |
| 15 | 学员流失 | int4(32,0) | ✓ | - | - |
| 16 | 升学 | int4(32,0) | ✓ | - | - |
| 17 | 教务管理能力 | int4(32,0) | ✓ | - | - |
| 18 | 宿舍管理能力 | int4(32,0) | ✓ | - | - |
| 19 | 合计分数 | float8(53) | ✓ | - | 平均分（13个评分项的平均值） |
| 20 | 备注 | text | ✓ | - | - |
| 21 | 创建时间 | timestamp | ✓ | - | - |
| 22 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_教质经理功能分析_校区年份月份姓名: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 姓, 名, })

#### 索引

- idx_教质经理功能分析_校区年份 : (校区名称, 年份) [btree]
- idx_教质经理功能分析_校区年份月份 : (校区名称, 年份, 月份) [btree]
- uq_教质经理功能分析_校区年份月份姓名 [唯一]: (校区名称, 年份, 月份, 姓名) [btree]

### 教质部培训成绩明细 {#teaching_quality-教质部培训成绩明细}

**字段数**: 6 | **估计行数**: 36

**主键**: 明细ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 明细ID | int4(32,0) | ✗ | nextval('teaching_quality."... | 明细ID |
| 2 | 计划ID | int4(32,0) | ✗ | - | 计划ID |
| 3 | 培训人 | varchar(100) | ✗ | - | 培训人（班主任姓名） |
| 4 | 成绩 | numeric(6,2) | ✓ | - | 成绩 |
| 5 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 6 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 外键关系

- `计划ID` → `teaching_quality.教质部培训计划.计划ID`

#### 索引

- idx_教质部培训成绩明细_培训人 : (培训人) [btree]
- idx_教质部培训成绩明细_计划 : (计划ID) [btree]

### 教质部培训计划 {#teaching_quality-教质部培训计划}

**字段数**: 11 | **估计行数**: 0

**主键**: 计划ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 计划ID | int4(32,0) | ✗ | nextval('teaching_quality."... | 计划ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 场次名称 | varchar(100) | ✗ | - | 场次名称，如'1月第一次' |
| 4 | 开始日期 | varchar(20) | ✗ | - | 开始日期 YYYY-MM-DD |
| 5 | 结束日期 | varchar(20) | ✗ | - | 结束日期 YYYY-MM-DD |
| 6 | 培训目标 | text | ✓ | - | 培训目标 |
| 7 | 主要内容 | text | ✓ | - | 主要内容 |
| 8 | 培训方式 | varchar(200) | ✓ | - | 培训方式 |
| 9 | 负责人 | varchar(100) | ✓ | - | 负责人 |
| 10 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 11 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_教质部培训计划_校区_场次: ({, 校, 区, 名, 称, ,, 场, 次, 名, 称, })

#### 索引

- idx_教质部培训计划_校区 : (校区名称) [btree]
- uq_教质部培训计划_校区_场次 [唯一]: (校区名称, 场次名称) [btree]

### 教质部培训计划与成绩月度表 {#teaching_quality-教质部培训计划与成绩月度表}

**字段数**: 14 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 培训目标 | varchar(200) | ✓ | - | - |
| 6 | 主要内容 | varchar(200) | ✓ | - | - |
| 7 | 培训方式 | varchar(100) | ✓ | - | - |
| 8 | 负责人 | varchar(100) | ✓ | - | - |
| 9 | 培训人数 | int4(32,0) | ✓ | - | - |
| 10 | 合格人数 | int4(32,0) | ✓ | - | - |
| 11 | 考试合格率 | float8(53) | ✓ | - | - |
| 12 | 平均成绩 | float8(53) | ✓ | - | - |
| 13 | 创建时间 | timestamp | ✓ | - | - |
| 14 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 教质部培训计划与成绩_校区名称_年份_月份_key1: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, })

#### 索引

- 教质部培训计划与成绩_校区名称_年份_月份_key1 [唯一]: (校区名称, 年份, 月份) [btree]

### 教质部培训计划与成绩汇总表 {#teaching_quality-教质部培训计划与成绩汇总表}

**字段数**: 16 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 目标培训计划数 | int4(32,0) | ✓ | - | - |
| 6 | 实际培训计划数 | int4(32,0) | ✓ | - | - |
| 7 | 目标完成数 | int4(32,0) | ✓ | - | - |
| 8 | 实际完成数 | int4(32,0) | ✓ | - | - |
| 9 | 目标平均成绩 | float8(53) | ✓ | - | - |
| 10 | 实际平均成绩 | float8(53) | ✓ | - | - |
| 11 | 目标参与人数 | int4(32,0) | ✓ | - | - |
| 12 | 实际参与人数 | int4(32,0) | ✓ | - | - |
| 13 | 目标合格率 | float8(53) | ✓ | - | - |
| 14 | 实际合格率 | float8(53) | ✓ | - | - |
| 15 | 创建时间 | timestamp | ✓ | - | - |
| 16 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 教质部培训计划与成绩_校区名称_年份_月份_key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, })

#### 索引

- idx_教质部培训计划校区年份月份 : (校区名称, 年份, 月份) [btree]
- 教质部培训计划与成绩_校区名称_年份_月份_key [唯一]: (校区名称, 年份, 月份) [btree]

### 教质部师资配比月度表 {#teaching_quality-教质部师资配比月度表}

**字段数**: 17 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 学生总人数 | int4(32,0) | ✓ | - | - |
| 6 | 目标师生配比 | varchar(20) | ✓ | - | - |
| 7 | 目标老师总数 | int4(32,0) | ✓ | - | - |
| 8 | 实际老师数量 | int4(32,0) | ✓ | - | - |
| 9 | 班主任空缺职数 | int4(32,0) | ✓ | - | - |
| 10 | 班主任冗余职数 | int4(32,0) | ✓ | - | - |
| 11 | 目标中层与班主任配比 | varchar(20) | ✓ | - | - |
| 12 | 目标中层人数 | int4(32,0) | ✓ | - | - |
| 13 | 实际中层人数 | int4(32,0) | ✓ | - | - |
| 14 | 中层空缺职数 | int4(32,0) | ✓ | - | - |
| 15 | 中层冗余职数 | int4(32,0) | ✓ | - | - |
| 16 | 创建时间 | timestamp | ✓ | - | - |
| 17 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 教质部师资配比月度表_校区名称_年份_月份_key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, })

#### 索引

- 教质部师资配比月度表_校区名称_年份_月份_key [唯一]: (校区名称, 年份, 月份) [btree]

### 新生仍欠费明细表 {#teaching_quality-新生仍欠费明细表}

**字段数**: 27 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✓ | - | - |
| 6 | 班主任姓名 | varchar(100) | ✓ | - | - |
| 7 | 新生姓名 | varchar(100) | ✓ | - | - |
| 8 | 报名时间 | varchar(50) | ✓ | - | - |
| 9 | 报道时间 | varchar(50) | ✓ | - | - |
| 10 | 报名专业 | varchar(100) | ✓ | - | - |
| 11 | 报名学制 | varchar(50) | ✓ | - | - |
| 12 | 应收学费 | int4(32,0) | ✓ | - | - |
| 13 | 报名交费金额 | int4(32,0) | ✓ | - | - |
| 14 | 补款金额 | int4(32,0) | ✓ | - | - |
| 15 | 仍欠费金额 | int4(32,0) | ✓ | - | - |
| 16 | 是否全款 | varchar(10) | ✓ | - | - |
| 17 | 是否贷款 | varchar(10) | ✓ | - | - |
| 18 | 是否过课时 | varchar(10) | ✓ | - | - |
| 19 | 试学周期 | varchar(50) | ✓ | - | - |
| 20 | 是否退费 | varchar(10) | ✓ | - | - |
| 21 | 退费情况说明 | text | ✓ | - | - |
| 22 | 咨询师 | varchar(100) | ✓ | - | - |
| 23 | 是否住宿 | varchar(10) | ✓ | - | - |
| 24 | 宿舍名称 | varchar(200) | ✓ | - | - |
| 25 | 备注 | text | ✓ | - | - |
| 26 | 创建时间 | timestamp | ✓ | - | - |
| 27 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 新生仍欠费明细表_校区名称_年份_月份_序号_key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- ix_teaching_quality_新生仍欠费明细表_校区名称 : (校区名称, 年份, 月份) [btree]
- 新生仍欠费明细表_校区名称_年份_月份_序号_key [唯一]: (校区名称, 年份, 月份, 序号) [btree]

### 新生班催费记录表 {#teaching_quality-新生班催费记录表}

**字段数**: 25 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 班级名称 | varchar(100) | ✗ | - | - |
| 4 | 年份 | int4(32,0) | ✗ | - | - |
| 5 | 月份 | int4(32,0) | ✗ | - | - |
| 6 | 序号 | int4(32,0) | ✗ | - | - |
| 7 | 学生姓名 | varchar(50) | ✓ | - | - |
| 8 | 专业 | varchar(100) | ✓ | - | - |
| 9 | 学制 | varchar(50) | ✓ | - | - |
| 10 | 学费应收 | int4(32,0) | ✓ | - | - |
| 11 | 已收 | int4(32,0) | ✓ | - | - |
| 12 | 欠费金额 | int4(32,0) | ✓ | - | - |
| 13 | 报名时间 | varchar(50) | ✓ | - | - |
| 14 | 预计报到时间 | varchar(50) | ✓ | - | - |
| 15 | 预计回款时间 | text | ✓ | - | - |
| 16 | 实际回款时间 | text | ✓ | - | - |
| 17 | 实际回款金额 | text | ✓ | - | - |
| 18 | 剩余回款 | int4(32,0) | ✓ | - | - |
| 19 | 催费记录 | text | ✓ | - | - |
| 20 | 咨询师 | varchar(50) | ✓ | - | - |
| 21 | 班主任 | varchar(50) | ✓ | - | - |
| 22 | 教员 | varchar(50) | ✓ | - | - |
| 23 | 备注 | text | ✓ | - | - |
| 24 | 创建时间 | timestamp | ✓ | - | - |
| 25 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_新生班催费_维度序号: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_新生班催费_维度 : (校区名称, 班级名称, 年份, 月份) [btree]
- uq_新生班催费_维度序号 [唯一]: (校区名称, 班级名称, 年份, 月份, 序号) [btree]

### 晚自习出勤表 {#teaching_quality-晚自习出勤表}

**字段数**: 12 | **估计行数**: 2,043

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✓ | - | - |
| 3 | 班级名称 | varchar(100) | ✗ | - | - |
| 4 | 年份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 学员姓名 | varchar(50) | ✗ | - | - |
| 7 | 日期 | date | ✗ | - | - |
| 8 | 上下半天 | varchar(2) | ✗ | - | - |
| 9 | 值 | text | ✓ | - | - |
| 10 | 日期备注 | text | ✓ | - | - |
| 11 | 创建时间 | timestamp | ✓ | - | - |
| 12 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_晚自习出勤_唯一: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 年, 份, ,, 学, 员, 姓, 名, ,, 日, 期, ,, 上, 下, 半, 天, })

#### 索引

- idx_晚自习出勤_维度 : (校区名称, 班级名称, 年份) [btree]
- uq_晚自习出勤_唯一 [唯一]: (校区名称, 班级名称, 年份, 学员姓名, 日期, 上下半天) [btree]

### 校区个人负责学籍统计表 {#teaching_quality-校区个人负责学籍统计表}

**字段数**: 19 | **估计行数**: 37

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 序号 | int4(32,0) | ✗ | - | - |
| 5 | 姓名 | varchar(100) | ✓ | - | - |
| 6 | 中专3年学籍注册人数 | int4(32,0) | ✓ | - | - |
| 7 | 中专1年制人数 | int4(32,0) | ✓ | - | - |
| 8 | 中专其他已注册人数 | int4(32,0) | ✓ | - | - |
| 9 | 中专目标注册人数 | int4(32,0) | ✓ | - | - |
| 10 | 中专目标注册时间 | varchar(50) | ✓ | - | - |
| 11 | 中专实际注册人数 | int4(32,0) | ✓ | - | - |
| 12 | 大学成考注册人数 | int4(32,0) | ✓ | - | - |
| 13 | 大学国开注册人数 | int4(32,0) | ✓ | - | - |
| 14 | 大学其他已注册人数 | int4(32,0) | ✓ | - | - |
| 15 | 大学目标注册人数 | int4(32,0) | ✓ | - | - |
| 16 | 大学目标注册时间 | varchar(50) | ✓ | - | - |
| 17 | 大学实际注册人数 | int4(32,0) | ✓ | - | - |
| 18 | 创建时间 | timestamp | ✓ | - | - |
| 19 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_个人负责学籍_维度序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 序, 号, })

#### 索引

- idx_个人负责学籍_校区年份 : (校区名称, 年份) [btree]
- uq_个人负责学籍_维度序号 [唯一]: (校区名称, 年份, 序号) [btree]

### 校区升学计划汇总表 {#teaching_quality-校区升学计划汇总表}

**字段数**: 23 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✓ | - | - |
| 3 | 班级ID | varchar(100) | ✗ | - | - |
| 4 | 升学月份 | varchar(50) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 在档人数_合计 | int4(32,0) | ✓ | - | - |
| 7 | 在档人数_校区数据 | jsonb | ✓ | - | - |
| 8 | 目标人数_合计 | int4(32,0) | ✓ | - | - |
| 9 | 目标人数_校区数据 | jsonb | ✓ | - | - |
| 10 | 预计升学率_人数 | int4(32,0) | ✓ | - | - |
| 11 | 单价 | int4(32,0) | ✓ | - | - |
| 12 | 应收_合计 | int4(32,0) | ✓ | - | - |
| 13 | 应收_校区数据 | jsonb | ✓ | - | - |
| 14 | 预计升学金额_合计 | int4(32,0) | ✓ | - | - |
| 15 | 预计升学金额_校区数据 | jsonb | ✓ | - | - |
| 16 | 预计升学率_金额 | int4(32,0) | ✓ | - | - |
| 17 | 实际升学人数 | int4(32,0) | ✓ | - | - |
| 18 | 实际升学金额 | int4(32,0) | ✓ | - | - |
| 19 | 实际升学率_金额 | int4(32,0) | ✓ | - | - |
| 20 | 班主任 | varchar(100) | ✓ | - | - |
| 21 | 教员 | varchar(100) | ✓ | - | - |
| 22 | 创建时间 | timestamp | ✓ | - | - |
| 23 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 校区升学计划汇总表_班级ID_升学月份_key: ({, 班, 级, I, D, ,, 升, 学, 月, 份, })

#### 索引

- ix_teaching_quality_校区升学计划汇总表_班级ID : (班级ID) [btree]
- 校区升学计划汇总表_班级ID_升学月份_key [唯一]: (班级ID, 升学月份) [btree]

### 校区学员异动月统计表 {#teaching_quality-校区学员异动月统计表}

**字段数**: 16 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 累计带生人数 | int4(32,0) | ✓ | - | - |
| 6 | 新生退费人数 | int4(32,0) | ✓ | - | - |
| 7 | 老生退费人数 | int4(32,0) | ✓ | - | - |
| 8 | 退费总人数 | int4(32,0) | ✓ | - | - |
| 9 | 休学人数 | int4(32,0) | ✓ | - | - |
| 10 | 长期请假人数 | int4(32,0) | ✓ | - | - |
| 11 | 长期不上课人数 | int4(32,0) | ✓ | - | - |
| 12 | 寒暑假人数 | int4(32,0) | ✓ | - | - |
| 13 | 其他情况人数 | int4(32,0) | ✓ | - | - |
| 14 | 异动总人数 | int4(32,0) | ✓ | - | - |
| 15 | 创建时间 | timestamp | ✓ | - | - |
| 16 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 校区学员异动月统计表_校区名称_年份_月份_key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, })

#### 索引

- ix_teaching_quality_校区学员异动月统计表_校区名称 : (校区名称, 年份) [btree]
- 校区学员异动月统计表_校区名称_年份_月份_key [唯一]: (校区名称, 年份, 月份) [btree]

### 校区教质部个人企业签约目标与结果汇总表 {#teaching_quality-校区教质部个人企业签约目标与结果汇总表}

**字段数**: 12 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 姓名 | varchar(100) | ✗ | - | - |
| 6 | 目标签约数 | int4(32,0) | ✓ | - | - |
| 7 | 实际签约数 | int4(32,0) | ✓ | - | - |
| 8 | 目标签约收入 | float8(53) | ✓ | - | - |
| 9 | 实际签约收入 | float8(53) | ✓ | - | - |
| 10 | 备注 | text | ✓ | - | - |
| 11 | 创建时间 | timestamp | ✓ | - | - |
| 12 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_campus_personal_enterprise_contract: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 姓, 名, })

#### 索引

- idx_campus_personal_enterprise_cym : (校区名称, 年份, 月份) [btree]
- uq_campus_personal_enterprise_contract [唯一]: (校区名称, 年份, 月份, 姓名) [btree]

### 校区教质部企业签约目标手填表 {#teaching_quality-校区教质部企业签约目标手填表}

**字段数**: 10 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 目标签约数 | int4(32,0) | ✓ | - | - |
| 6 | 目标签约收入 | float8(53) | ✓ | - | - |
| 7 | 实际签约收入 | float8(53) | ✓ | - | - |
| 8 | 备注 | text | ✓ | - | - |
| 9 | 创建时间 | timestamp | ✓ | - | - |
| 10 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_campus_enterprise_goal: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, })

#### 索引

- idx_campus_enterprise_goal_campus_year_month : (校区名称, 年份, 月份) [btree]
- uq_campus_enterprise_goal [唯一]: (校区名称, 年份, 月份) [btree]

### 校区教质部学籍统计表 {#teaching_quality-校区教质部学籍统计表}

**字段数**: 18 | **估计行数**: 132

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 中专3年学籍注册人数 | int4(32,0) | ✓ | - | - |
| 6 | 中专1年制人数 | int4(32,0) | ✓ | - | - |
| 7 | 中专其他已注册人数 | int4(32,0) | ✓ | - | - |
| 8 | 中专目标注册人数 | int4(32,0) | ✓ | - | - |
| 9 | 中专目标注册时间 | varchar(50) | ✓ | - | - |
| 10 | 中专实际注册人数 | int4(32,0) | ✓ | - | - |
| 11 | 大学成考注册人数 | int4(32,0) | ✓ | - | - |
| 12 | 大学国开注册人数 | int4(32,0) | ✓ | - | - |
| 13 | 大学其他已注册人数 | int4(32,0) | ✓ | - | - |
| 14 | 大学目标注册人数 | int4(32,0) | ✓ | - | - |
| 15 | 大学目标注册时间 | varchar(50) | ✓ | - | - |
| 16 | 大学实际注册人数 | int4(32,0) | ✓ | - | - |
| 17 | 创建时间 | timestamp | ✓ | - | - |
| 18 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_学籍统计_校区年份月份: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, })

#### 索引

- uq_学籍统计_校区年份月份 [唯一]: (校区名称, 年份, 月份) [btree]

### 校区教质部招聘计划与总结汇总表 {#teaching_quality-校区教质部招聘计划与总结汇总表}

**字段数**: 33 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区 | varchar(100) | ✗ | - | - |
| 3 | 部门 | varchar(100) | ✗ | - | - |
| 4 | 岗位名称 | varchar(100) | ✗ | - | - |
| 5 | 岗位类别 | varchar(50) | ✓ | - | - |
| 6 | 计划招聘人数 | int4(32,0) | ✓ | - | - |
| 7 | 计划招聘时间 | date | ✓ | - | - |
| 8 | 实际招聘岗位名称 | varchar(100) | ✓ | - | - |
| 9 | 实际招聘人数 | int4(32,0) | ✓ | - | - |
| 10 | 实际招聘时间 | date | ✓ | - | - |
| 11 | 招聘渠道 | varchar(200) | ✓ | - | - |
| 12 | 应聘人数 | int4(32,0) | ✓ | - | - |
| 13 | 面试人数 | int4(32,0) | ✓ | - | - |
| 14 | 录用人数 | int4(32,0) | ✓ | - | - |
| 15 | 录用率 | numeric(5,2) | ✓ | - | - |
| 16 | 入职者姓名 | text | ✓ | - | - |
| 17 | 离职人数 | int4(32,0) | ✓ | - | - |
| 18 | 离职者姓名 | text | ✓ | - | - |
| 19 | 招聘成本 | numeric(12,2) | ✓ | - | - |
| 20 | 人均成本 | numeric(12,2) | ✓ | - | - |
| 21 | 入职后三个月留任率 | numeric(5,2) | ✓ | - | - |
| 22 | 半年留任率 | numeric(5,2) | ✓ | - | - |
| 23 | 一年留任率 | numeric(5,2) | ✓ | - | - |
| 24 | 招聘满意度评分 | numeric(3,1) | ✓ | - | - |
| 25 | 招聘满意度评价 | text | ✓ | - | - |
| 26 | 招聘总结 | text | ✓ | - | - |
| 27 | 存在的问题 | text | ✓ | - | - |
| 28 | 改进措施 | text | ✓ | - | - |
| 29 | 招聘负责人 | varchar(50) | ✓ | - | - |
| 30 | 审核人 | varchar(50) | ✓ | - | - |
| 31 | 创建时间 | timestamp | ✓ | - | - |
| 32 | 更新时间 | timestamp | ✓ | - | - |
| 33 | 备注 | text | ✓ | - | - |

#### 唯一约束

- uq_校区教质部招聘_校区_岗位_时间: ({, 校, 区, ,, 岗, 位, 名, 称, ,, 计, 划, 招, 聘, 时, 间, })

#### 索引

- idx_校区教质部招聘_岗位 : (岗位名称) [btree]
- idx_校区教质部招聘_时间 : (计划招聘时间) [btree]
- idx_校区教质部招聘_校区 : (校区) [btree]
- uq_校区教质部招聘_校区_岗位_时间 [唯一]: (校区, 岗位名称, 计划招聘时间) [btree]

### 校区教质部班主任企业签约目标与结果汇总表 {#teaching_quality-校区教质部班主任企业签约目标与结果汇总表}

**字段数**: 19 | **估计行数**: 71

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 班主任姓名 | varchar(100) | ✗ | - | - |
| 6 | 目标签约数 | int4(32,0) | ✓ | - | - |
| 7 | 实际签约数 | int4(32,0) | ✓ | - | - |
| 8 | 签约完成率 | float8(53) | ✓ | - | - |
| 9 | 目标签约收入 | float8(53) | ✓ | - | - |
| 10 | 实际签约收入 | float8(53) | ✓ | - | - |
| 11 | 收入完成率 | float8(53) | ✓ | - | - |
| 12 | 签约企业名称 | varchar(200) | ✓ | - | - |
| 13 | 签约专业方向 | varchar(100) | ✓ | - | - |
| 14 | 合作周期 | varchar(50) | ✓ | - | - |
| 15 | 企业联系人姓名 | varchar(100) | ✓ | - | - |
| 16 | 企业联系电话 | varchar(20) | ✓ | - | - |
| 17 | 备注 | text | ✓ | - | - |
| 18 | 创建时间 | timestamp | ✓ | - | - |
| 19 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_homeroom_contract_summary: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 班, 主, 任, 姓, 名, })

#### 索引

- idx_homeroom_contract_summary_campus_year_month : (校区名称, 年份, 月份) [btree]
- uq_homeroom_contract_summary [唯一]: (校区名称, 年份, 月份, 班主任姓名) [btree]

### 校区活动计划安排表 {#teaching_quality-校区活动计划安排表}

**字段数**: 15 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 时间 | varchar(100) | ✓ | - | - |
| 7 | 地点 | varchar(100) | ✓ | - | - |
| 8 | 活动形式 | varchar(100) | ✓ | - | - |
| 9 | 主要内容 | text | ✓ | - | - |
| 10 | 负责人 | varchar(50) | ✓ | - | - |
| 11 | 预期结果 | text | ✓ | - | - |
| 12 | 过程关键点 | text | ✓ | - | - |
| 13 | 实标结果 | text | ✓ | - | - |
| 14 | 创建时间 | timestamp | ✓ | - | - |
| 15 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_校区活动计划_维度序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_校区活动计划_维度 : (校区名称, 年份, 月份) [btree]
- uq_校区活动计划_维度序号 [唯一]: (校区名称, 年份, 月份, 序号) [btree]

### 每日新生安排表 {#teaching_quality-每日新生安排表}

**字段数**: 26 | **估计行数**: 50

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 记录日期 | date | ✗ | - | - |
| 4 | 序号 | int4(32,0) | ✗ | - | - |
| 5 | 姓名 | varchar(100) | ✓ | - | - |
| 6 | 年龄 | int4(32,0) | ✓ | - | - |
| 7 | 性别 | varchar(10) | ✓ | - | - |
| 8 | 所报专业 | varchar(100) | ✓ | - | - |
| 9 | 学制 | varchar(50) | ✓ | - | - |
| 10 | 抗拒点关注点 | text | ✓ | - | - |
| 11 | 应收金额 | float8(53) | ✓ | - | - |
| 12 | 已收金额 | float8(53) | ✓ | - | - |
| 13 | 欠费金额 | float8(53) | ✓ | - | - |
| 14 | 预计回款时间 | date | ✓ | - | - |
| 15 | 授课内容 | text | ✓ | - | - |
| 16 | 授课地点 | varchar(100) | ✓ | - | - |
| 17 | 入学日期 | date | ✓ | - | - |
| 18 | 上课天数 | int4(32,0) | ✓ | - | - |
| 19 | 规划师 | varchar(50) | ✓ | - | - |
| 20 | 班主任 | varchar(50) | ✓ | - | - |
| 21 | 教员 | varchar(50) | ✓ | - | - |
| 22 | 备注 | text | ✓ | - | - |
| 23 | 填表人 | varchar(50) | ✓ | - | - |
| 24 | 填表时间 | date | ✓ | - | - |
| 25 | 创建时间 | timestamp | ✓ | - | - |
| 26 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_新生安排_校区日期序号: ({, 校, 区, 名, 称, ,, 记, 录, 日, 期, ,, 序, 号, })

#### 索引

- idx_新生安排_校区日期 : (校区名称, 记录日期) [btree]
- uq_新生安排_校区日期序号 [唯一]: (校区名称, 记录日期, 序号) [btree]

### 每月个人升学目标与结果表 {#teaching_quality-每月个人升学目标与结果表}

**字段数**: 16 | **估计行数**: 180

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 姓名 | varchar(100) | ✓ | - | - |
| 7 | 升学班级总数 | int4(32,0) | ✓ | - | - |
| 8 | 在档总人数 | int4(32,0) | ✓ | - | - |
| 9 | 预计升学总人数 | int4(32,0) | ✓ | - | - |
| 10 | 实际升学总人数 | int4(32,0) | ✓ | - | - |
| 11 | 应收 | int4(32,0) | ✓ | - | - |
| 12 | 预计升学收入 | int4(32,0) | ✓ | - | - |
| 13 | 实际升学收入 | int4(32,0) | ✓ | - | - |
| 14 | 备注 | text | ✓ | - | - |
| 15 | 创建时间 | timestamp | ✓ | - | - |
| 16 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_每月个人升学_维度序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_每月个人升学_校区年月 : (校区名称, 年份, 月份) [btree]
- uq_每月个人升学_维度序号 [唯一]: (校区名称, 年份, 月份, 序号) [btree]

### 每月个人学员异动统计表 {#teaching_quality-每月个人学员异动统计表}

**字段数**: 18 | **估计行数**: 1,872

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 姓名 | varchar(100) | ✗ | - | - |
| 6 | 累计带生人数 | int4(32,0) | ✓ | - | - |
| 7 | 新生退费人数 | int4(32,0) | ✓ | - | - |
| 8 | 老生退费人数 | int4(32,0) | ✓ | - | - |
| 9 | 退费总人数 | int4(32,0) | ✓ | - | - |
| 10 | 休学人数 | int4(32,0) | ✓ | - | - |
| 11 | 长期请假人数 | int4(32,0) | ✓ | - | - |
| 12 | 长期不上课人数 | int4(32,0) | ✓ | - | - |
| 13 | 寒暑假人数 | int4(32,0) | ✓ | - | - |
| 14 | 其他情况人数 | int4(32,0) | ✓ | - | - |
| 15 | 异动总人数 | int4(32,0) | ✓ | - | - |
| 16 | 备注 | text | ✓ | - | - |
| 17 | 创建时间 | timestamp | ✓ | - | - |
| 18 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 每月个人学员异动统_校区名称_年份_月份__key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 姓, 名, })

#### 索引

- ix_teaching_quality_每月个人学员异动统计表_校区名 : (校区名称, 年份, 月份) [btree]
- 每月个人学员异动统_校区名称_年份_月份__key [唯一]: (校区名称, 年份, 月份, 姓名) [btree]

### 每月个人宿舍管理统计表 {#teaching_quality-每月个人宿舍管理统计表}

**字段数**: 23 | **估计行数**: 552

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 姓名 | varchar(100) | ✗ | - | - |
| 6 | 带班人数 | int4(32,0) | ✓ | - | - |
| 7 | 宿舍管理总数量 | int4(32,0) | ✓ | - | - |
| 8 | 住宿总人数 | int4(32,0) | ✓ | - | - |
| 9 | 男宿总数量 | int4(32,0) | ✓ | - | - |
| 10 | 男宿总人数 | int4(32,0) | ✓ | - | - |
| 11 | 男宿空床位总数量 | int4(32,0) | ✓ | - | - |
| 12 | 适合男新生床位数 | int4(32,0) | ✓ | - | - |
| 13 | 女宿总数量 | int4(32,0) | ✓ | - | - |
| 14 | 女宿总人数 | int4(32,0) | ✓ | - | - |
| 15 | 女宿空床位总数量 | int4(32,0) | ✓ | - | - |
| 16 | 适合女新生住宿床位 | int4(32,0) | ✓ | - | - |
| 17 | 计划租宿舍数量 | int4(32,0) | ✓ | - | - |
| 18 | 实际租宿舍数量 | int4(32,0) | ✓ | - | - |
| 19 | 计划退宿舍数量 | int4(32,0) | ✓ | - | - |
| 20 | 实际退宿舍数量 | int4(32,0) | ✓ | - | - |
| 21 | 备注 | text | ✓ | - | - |
| 22 | 创建时间 | timestamp | ✓ | - | - |
| 23 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_每月个人宿管_校区年份月份姓名: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 姓, 名, })

#### 索引

- idx_每月个人宿管_校区年份月份 : (校区名称, 年份, 月份) [btree]
- uq_每月个人宿管_校区年份月份姓名 [唯一]: (校区名称, 年份, 月份, 姓名) [btree]

### 每月个人新生维稳统计表 {#teaching_quality-每月个人新生维稳统计表}

**字段数**: 16 | **估计行数**: 540

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 姓名 | varchar(100) | ✗ | - | - |
| 6 | 交接人数 | int4(32,0) | ✓ | - | - |
| 7 | 报到人数 | int4(32,0) | ✓ | - | - |
| 8 | 稳定过课时人数 | int4(32,0) | ✓ | - | - |
| 9 | 未过课时人数 | int4(32,0) | ✓ | - | - |
| 10 | 回全款人数 | int4(32,0) | ✓ | - | - |
| 11 | 仍欠费人数 | int4(32,0) | ✓ | - | - |
| 12 | 欠费总金额 | int4(32,0) | ✓ | - | - |
| 13 | 退费人数 | int4(32,0) | ✓ | - | - |
| 14 | 退费情况说明 | text | ✓ | - | - |
| 15 | 创建时间 | timestamp | ✓ | - | - |
| 16 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 每月个人新生维稳统_校区名称_年份_月份__key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 姓, 名, })

#### 索引

- ix_teaching_quality_每月个人新生维稳统计表_校区名 : (校区名称, 年份, 月份) [btree]
- 每月个人新生维稳统_校区名称_年份_月份__key [唯一]: (校区名称, 年份, 月份, 姓名) [btree]

### 每月班级升学目标与结果表 {#teaching_quality-每月班级升学目标与结果表}

**字段数**: 17 | **估计行数**: 100

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 班主任 | varchar(100) | ✓ | - | - |
| 7 | 升学班级名称 | varchar(200) | ✓ | - | - |
| 8 | 升学周期 | varchar(100) | ✓ | - | - |
| 9 | 在档总人数 | int4(32,0) | ✓ | - | - |
| 10 | 预计升学总人数 | int4(32,0) | ✓ | - | - |
| 11 | 实际升学总人数 | int4(32,0) | ✓ | - | - |
| 12 | 应收 | int4(32,0) | ✓ | - | - |
| 13 | 预计升学收入 | int4(32,0) | ✓ | - | - |
| 14 | 实际升学收入 | int4(32,0) | ✓ | - | - |
| 15 | 备注 | text | ✓ | - | - |
| 16 | 创建时间 | timestamp | ✓ | - | - |
| 17 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 每月班级升学目标与_校区名称_年份_月份__key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- ix_teaching_quality_每月班级升学目标与结果表_校区 : (校区名称, 年份, 月份) [btree]
- 每月班级升学目标与_校区名称_年份_月份__key [唯一]: (校区名称, 年份, 月份, 序号) [btree]

### 毕业生家长访谈记录表 {#teaching_quality-毕业生家长访谈记录表}

**字段数**: 11 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 姓名 | varchar(100) | ✓ | - | - |
| 7 | 访谈时间 | date | ✓ | - | - |
| 8 | 访谈记录 | text | ✓ | - | - |
| 9 | 班主任 | varchar(50) | ✓ | - | - |
| 10 | 创建时间 | timestamp | ✓ | - | - |
| 11 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_毕业生家长访谈记录_维度班主任序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 班, 主, 任, ,, 序, 号, })

#### 索引

- idx_毕业生家长访谈记录_维度 : (校区名称, 年份, 月份) [btree]
- uq_毕业生家长访谈记录_维度班主任序号 [唯一]: (校区名称, 年份, 月份, 班主任, 序号) [btree]

### 毕业生访谈记录表 {#teaching_quality-毕业生访谈记录表}

**字段数**: 16 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 姓名 | varchar(100) | ✓ | - | - |
| 7 | 班级 | varchar(100) | ✓ | - | - |
| 8 | 咨询师 | varchar(50) | ✓ | - | - |
| 9 | 学历 | varchar(50) | ✓ | - | - |
| 10 | 籍贯 | varchar(100) | ✓ | - | - |
| 11 | 入学时间 | date | ✓ | - | - |
| 12 | 访谈时间 | date | ✓ | - | - |
| 13 | 访谈记录 | text | ✓ | - | - |
| 14 | 班主任 | varchar(50) | ✓ | - | - |
| 15 | 创建时间 | timestamp | ✓ | - | - |
| 16 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_毕业生访谈记录_维度班主任序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 班, 主, 任, ,, 序, 号, })

#### 索引

- idx_毕业生访谈记录_维度 : (校区名称, 年份, 月份) [btree]
- uq_毕业生访谈记录_维度班主任序号 [唯一]: (校区名称, 年份, 月份, 班主任, 序号) [btree]

### 班主任KPI计划表 {#teaching_quality-班主任KPI计划表}

**字段数**: 17 | **估计行数**: 476

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✓ | - | - |
| 4 | 月份 | int4(32,0) | ✓ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 姓名 | varchar(50) | ✓ | - | - |
| 7 | KPI指标 | varchar(50) | ✓ | - | - |
| 8 | KPI名称 | varchar(200) | ✓ | - | - |
| 9 | 计算细则 | text | ✓ | - | - |
| 10 | 数据来源 | varchar(100) | ✓ | - | - |
| 11 | 权重 | float8(53) | ✓ | - | - |
| 12 | 备注 | text | ✓ | - | - |
| 13 | 得分 | float8(53) | ✓ | - | - |
| 14 | KPI值 | float8(53) | ✓ | - | - |
| 15 | 行类型 | varchar(20) | ✓ | - | - |
| 16 | 创建时间 | timestamp | ✓ | - | - |
| 17 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_班主任kpi_校区年月姓名序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 姓, 名, ,, 序, 号, })

#### 索引

- idx_班主任kpi_校区年月 : (校区名称, 年份, 月份) [btree]
- uq_班主任kpi_校区年月姓名序号 [唯一]: (校区名称, 年份, 月份, 姓名, 序号) [btree]

### 班主任业务功能分析 {#teaching_quality-班主任业务功能分析}

**字段数**: 26 | **估计行数**: 192

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 员工姓名 | varchar(50) | ✗ | - | - |
| 6 | 带班量 | int4(32,0) | ✓ | - | - |
| 7 | 带班人数 | int4(32,0) | ✓ | - | - |
| 8 | 带宿舍量 | int4(32,0) | ✓ | - | - |
| 9 | 带宿舍人数 | int4(32,0) | ✓ | - | - |
| 10 | 学生平均出勤率 | float8(53) | ✓ | - | - |
| 11 | 日常访谈率 | float8(53) | ✓ | - | - |
| 12 | 家长访谈率 | float8(53) | ✓ | - | - |
| 13 | 素质课次数 | int4(32,0) | ✓ | - | - |
| 14 | 活动组织次数 | int4(32,0) | ✓ | - | - |
| 15 | 就业率 | float8(53) | ✓ | - | - |
| 16 | 就业平均薪资 | float8(53) | ✓ | - | - |
| 17 | 就业人数 | int4(32,0) | ✓ | - | - |
| 18 | 口碑报名人数 | int4(32,0) | ✓ | - | - |
| 19 | 口碑收入 | float8(53) | ✓ | - | - |
| 20 | 异动人数 | int4(32,0) | ✓ | - | - |
| 21 | 异动率 | float8(53) | ✓ | - | - |
| 22 | 退费人数 | int4(32,0) | ✓ | - | - |
| 23 | 退费率 | float8(53) | ✓ | - | - |
| 24 | 升学率 | float8(53) | ✓ | - | - |
| 25 | 创建时间 | timestamp | ✓ | - | - |
| 26 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_业务功能分析_校区年月姓名: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 员, 工, 姓, 名, })

#### 索引

- idx_业务功能分析_校区年 : (校区名称, 年份) [btree]
- uq_业务功能分析_校区年月姓名 [唯一]: (校区名称, 年份, 月份, 员工姓名) [btree]

### 班主任功能分析 {#teaching_quality-班主任功能分析}

**字段数**: 12 | **估计行数**: 196

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 员工姓名 | varchar(50) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 类别 | varchar(50) | ✓ | - | - |
| 7 | 功能项目 | varchar(100) | ✓ | - | - |
| 8 | 详细要求 | text | ✓ | - | - |
| 9 | 满分 | float8(53) | ✓ | - | - |
| 10 | 得分 | float8(53) | ✓ | - | - |
| 11 | 创建时间 | timestamp | ✓ | - | - |
| 12 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_功能分析_维度: ({, 校, 区, 名, 称, ,, 年, 份, ,, 员, 工, 姓, 名, ,, 序, 号, })

#### 索引

- idx_功能分析_校区年 : (校区名称, 年份) [btree]
- uq_功能分析_维度 [唯一]: (校区名称, 年份, 员工姓名, 序号) [btree]

### 班主任日工单备注表 {#teaching_quality-班主任日工单备注表}

**字段数**: 6 | **估计行数**: 0

**主键**: 备注ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 备注ID | int4(32,0) | ✗ | nextval('teaching_quality."... | 备注ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 日期 | date | ✗ | - | 日期 |
| 4 | 备注 | text | ✓ | - | 备注 |
| 5 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 6 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_日工单备注_校区日期: ({, 校, 区, 名, 称, ,, 日, 期, })

#### 索引

- idx_日工单备注_校区日期 : (校区名称, 日期) [btree]
- uq_日工单备注_校区日期 [唯一]: (校区名称, 日期) [btree]

### 班主任日工单明细表 {#teaching_quality-班主任日工单明细表}

**字段数**: 11 | **估计行数**: 108

**主键**: 明细ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 明细ID | int4(32,0) | ✗ | nextval('teaching_quality."... | 明细ID |
| 2 | 组ID | int4(32,0) | ✗ | - | 组ID |
| 3 | 序号 | int4(32,0) | ✗ | - | 序号 |
| 4 | 任务名称 | varchar(200) | ✓ | - | 任务名称 |
| 5 | 任务描述 | varchar(500) | ✓ | - | 任务描述 |
| 6 | 任务目标 | varchar(500) | ✓ | - | 任务目标 |
| 7 | 执行时间 | varchar(100) | ✓ | - | 执行时间 |
| 8 | 权重 | varchar(50) | ✓ | - | 权重 |
| 9 | 结果 | varchar(200) | ✓ | - | 结果 |
| 10 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 11 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 外键关系

- `组ID` → `teaching_quality.班主任日工单组表.组ID`

#### 唯一约束

- uq_日工单明细_组序号: ({, 组, I, D, ,, 序, 号, })

#### 索引

- idx_日工单明细_组ID : (组ID) [btree]
- uq_日工单明细_组序号 [唯一]: (组ID, 序号) [btree]

### 班主任日工单组表 {#teaching_quality-班主任日工单组表}

**字段数**: 9 | **估计行数**: 18

**主键**: 组ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 组ID | int4(32,0) | ✗ | nextval('teaching_quality."... | 组ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 日期 | date | ✗ | - | 日期 |
| 4 | 执行人 | varchar(50) | ✗ | - | 执行人 |
| 5 | 星期 | varchar(20) | ✓ | - | 星期 |
| 6 | 班主任 | varchar(50) | ✓ | - | 班主任名称 |
| 7 | 备注 | text | ✓ | - | 备注 |
| 8 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 9 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_日工单组_校区日期执行人: ({, 校, 区, 名, 称, ,, 日, 期, ,, 执, 行, 人, })

#### 索引

- idx_日工单组_校区日期 : (校区名称, 日期) [btree]
- uq_日工单组_校区日期执行人 [唯一]: (校区名称, 日期, 执行人) [btree]

### 班主任标准化检查表 {#teaching_quality-班主任标准化检查表}

**字段数**: 11 | **估计行数**: 592

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | 记录ID |
| 2 | 校区名称 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 4 | 月份 | int4(32,0) | ✗ | - | 月份(1-12) |
| 5 | 班主任 | varchar(50) | ✓ | - | 班主任名称 |
| 6 | 日期 | date | ✓ | - | 具体日期(YYYY-MM-DD) |
| 7 | 序号 | int4(32,0) | ✗ | - | 序号（行号） |
| 8 | 项目 | varchar(200) | ✗ | - | 项目名称 |
| 9 | 天数 | jsonb | ✓ | - | 天数映射，如 {1:true,2:false,...} |
| 10 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 11 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_班主任标准化_校区年月班主任序号: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 班, 主, 任, ,, 序, 号, })

#### 索引

- idx_班主任标准化_校区年月 : (校区名称, 年份, 月份) [btree]
- idx_班主任标准化_校区年月班主任 : (校区名称, 年份, 月份, 班主任) [btree]
- idx_班主任标准化_校区班主任日期 : (校区名称, 班主任, 日期) [btree]
- uq_班主任标准化_校区年月班主任序号 [唯一]: (校区名称, 年份, 月份, 班主任, 序号) [btree]

### 班会情况表 {#teaching_quality-班会情况表}

**字段数**: 13 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 班级名称 | varchar(100) | ✗ | - | - |
| 4 | 年份 | int4(32,0) | ✗ | - | - |
| 5 | 月份 | int4(32,0) | ✗ | - | - |
| 6 | 序号 | int4(32,0) | ✗ | - | - |
| 7 | 时间 | varchar(100) | ✓ | - | - |
| 8 | 地点 | varchar(160) | ✓ | - | - |
| 9 | 参与人 | text | ✓ | - | - |
| 10 | 主题 | text | ✓ | - | - |
| 11 | 把控关键点 | text | ✓ | - | - |
| 12 | 创建时间 | timestamp | ✓ | - | - |
| 13 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_班会情况_维度序号: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_班会情况_维度 : (校区名称, 班级名称, 年份, 月份) [btree]
- uq_班会情况_维度序号 [唯一]: (校区名称, 班级名称, 年份, 月份, 序号) [btree]

### 班委会情况表 {#teaching_quality-班委会情况表}

**字段数**: 13 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 班级名称 | varchar(100) | ✗ | - | - |
| 4 | 年份 | int4(32,0) | ✗ | - | - |
| 5 | 月份 | int4(32,0) | ✗ | - | - |
| 6 | 序号 | int4(32,0) | ✗ | - | - |
| 7 | 时间 | varchar(100) | ✓ | - | - |
| 8 | 地点 | varchar(160) | ✓ | - | - |
| 9 | 参与人 | text | ✓ | - | - |
| 10 | 主题 | text | ✓ | - | - |
| 11 | 把控关键点 | text | ✓ | - | - |
| 12 | 创建时间 | timestamp | ✓ | - | - |
| 13 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_班委会情况_维度序号: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_班委会情况_维度 : (校区名称, 班级名称, 年份, 月份) [btree]
- uq_班委会情况_维度序号 [唯一]: (校区名称, 班级名称, 年份, 月份, 序号) [btree]

### 班学员千分制月累计表 {#teaching_quality-班学员千分制月累计表}

**字段数**: 19 | **估计行数**: 673

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 班级名称 | varchar(100) | ✗ | - | - |
| 4 | 年份 | int4(32,0) | ✗ | - | - |
| 5 | 月份 | int4(32,0) | ✗ | - | - |
| 6 | 序号 | int4(32,0) | ✗ | - | - |
| 7 | 学员姓名 | varchar(50) | ✗ | - | - |
| 8 | 加分 | int4(32,0) | ✓ | - | - |
| 9 | 扣分 | int4(32,0) | ✓ | - | - |
| 10 | 累计分 | int4(32,0) | ✓ | - | - |
| 11 | 总扣分 | int4(32,0) | ✓ | - | - |
| 12 | 加分内容 | text | ✓ | - | - |
| 13 | 上次分数 | int4(32,0) | ✓ | - | - |
| 14 | 剩余 | int4(32,0) | ✓ | - | - |
| 15 | 分类明细 | jsonb | ✓ | - | - |
| 16 | 备注 | text | ✓ | - | - |
| 17 | 批注明细 | jsonb | ✓ | - | - |
| 18 | 创建时间 | timestamp | ✓ | - | - |
| 19 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_千分制月累计_维度序号: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_千分制月累计_维度 : (校区名称, 班级名称, 年份, 月份) [btree]
- uq_千分制月累计_维度序号 [唯一]: (校区名称, 班级名称, 年份, 月份, 序号) [btree]

### 班级出勤表 {#teaching_quality-班级出勤表}

**字段数**: 12 | **估计行数**: 13,950

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✓ | - | - |
| 3 | 班级名称 | varchar(100) | ✗ | - | - |
| 4 | 年份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 学员姓名 | varchar(50) | ✗ | - | - |
| 7 | 日期 | date | ✗ | - | - |
| 8 | 上下半天 | varchar(2) | ✗ | - | - |
| 9 | 值 | text | ✓ | - | - |
| 10 | 日期备注 | text | ✓ | - | - |
| 11 | 创建时间 | timestamp | ✓ | - | - |
| 12 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_班级出勤_唯一: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 年, 份, ,, 学, 员, 姓, 名, ,, 日, 期, ,, 上, 下, 半, 天, })

#### 索引

- idx_班级出勤_维度 : (校区名称, 班级名称, 年份) [btree]
- uq_班级出勤_唯一 [唯一]: (校区名称, 班级名称, 年份, 学员姓名, 日期, 上下半天) [btree]

### 班级列表 {#teaching_quality-班级列表}

**字段数**: 11 | **估计行数**: 53

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 班级名称 | varchar(100) | ✗ | - | - |
| 3 | 校区 | varchar(50) | ✗ | - | - |
| 4 | 班主任 | varchar(50) | ✓ | - | - |
| 5 | 专业 | varchar(100) | ✓ | - | - |
| 6 | 学制 | varchar(50) | ✓ | - | - |
| 7 | 开班时间 | date | ✓ | - | - |
| 8 | 学生人数 | int4(32,0) | ✓ | - | - |
| 9 | 备注 | text | ✓ | - | - |
| 10 | 创建时间 | timestamp | ✓ | - | - |
| 11 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_班级列表_校区_班级: ({, 校, 区, ,, 班, 级, 名, 称, })

#### 索引

- idx_班级列表_校区 : (校区) [btree]
- uq_班级列表_校区_班级 [唯一]: (校区, 班级名称) [btree]

### 班级升学计划明细表 {#teaching_quality-班级升学计划明细表}

**字段数**: 19 | **估计行数**: 114

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 班级名称 | varchar(200) | ✗ | - | - |
| 4 | 序号 | int4(32,0) | ✗ | - | - |
| 5 | 姓名 | varchar(100) | ✓ | - | - |
| 6 | 身份证号 | varchar(50) | ✓ | - | - |
| 7 | 入学时间 | varchar(50) | ✓ | - | - |
| 8 | 入学年龄 | varchar(50) | ✓ | - | - |
| 9 | 应收 | int4(32,0) | ✓ | - | - |
| 10 | 预计缴费金额 | int4(32,0) | ✓ | - | - |
| 11 | 实际缴费金额 | int4(32,0) | ✓ | - | - |
| 12 | 补款时间 | varchar(50) | ✓ | - | - |
| 13 | 补款金额 | int4(32,0) | ✓ | - | - |
| 14 | 标准缴费 | int4(32,0) | ✓ | - | - |
| 15 | 计划缴费日期 | varchar(50) | ✓ | - | - |
| 16 | 班主任 | varchar(100) | ✓ | - | - |
| 17 | 教员 | varchar(100) | ✓ | - | - |
| 18 | 创建时间 | timestamp | ✓ | - | - |
| 19 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 班级升学计划明细表_校区名称_班级名称_序_key: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 序, 号, })

#### 索引

- ix_teaching_quality_班级升学计划明细表_校区名称 : (校区名称, 班级名称) [btree]
- 班级升学计划明细表_校区名称_班级名称_序_key [唯一]: (校区名称, 班级名称, 序号) [btree]

### 班级强化期计划监督表 {#teaching_quality-班级强化期计划监督表}

**字段数**: 25 | **估计行数**: 18

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 班级名称 | varchar(100) | ✗ | - | - |
| 4 | 序号 | int4(32,0) | ✗ | - | - |
| 5 | 需就业人数 | int4(32,0) | ✓ | - | - |
| 6 | 强化周期 | varchar(50) | ✓ | - | - |
| 7 | 毕业时间 | varchar(50) | ✓ | - | - |
| 8 | 就业周期 | varchar(100) | ✓ | - | - |
| 9 | 目标平均薪资 | int4(32,0) | ✓ | - | - |
| 10 | 负责班主任 | varchar(50) | ✓ | - | - |
| 11 | 负责教员 | varchar(50) | ✓ | - | - |
| 12 | 日期 | varchar(50) | ✓ | - | - |
| 13 | 星期 | varchar(10) | ✓ | - | - |
| 14 | 工作内容 | text | ✓ | - | - |
| 15 | 形式地点 | varchar(160) | ✓ | - | - |
| 16 | 工作目标 | text | ✓ | - | - |
| 17 | 如何做 | text | ✓ | - | - |
| 18 | 实际工作结果 | text | ✓ | - | - |
| 19 | 后期跟进目标 | text | ✓ | - | - |
| 20 | 参与人 | text | ✓ | - | - |
| 21 | 组织者 | varchar(100) | ✓ | - | - |
| 22 | 监督人 | varchar(100) | ✓ | - | - |
| 23 | 评价结果 | text | ✓ | - | - |
| 24 | 创建时间 | timestamp | ✓ | - | - |
| 25 | 更新时间 | timestamp | ✓ | - | - |

### 班级档案表 {#teaching_quality-班级档案表}

**字段数**: 42 | **估计行数**: 798

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 班级ID | int4(32,0) | ✓ | - | - |
| 3 | 校区名称 | varchar(50) | ✗ | - | - |
| 4 | 班级名称 | varchar(100) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✗ | - | - |
| 6 | 姓名 | varchar(100) | ✓ | - | - |
| 7 | 性别 | varchar(10) | ✓ | - | - |
| 8 | 身份证号 | text | ✓ | - | - |
| 9 | 入学时间 | date | ✓ | - | - |
| 10 | 入学年龄 | varchar(10) | ✓ | - | - |
| 11 | 学历 | varchar(50) | ✓ | - | - |
| 12 | 毕业时间 | date | ✓ | - | - |
| 13 | 毕业年龄 | varchar(10) | ✓ | - | - |
| 14 | 最高学历及性质 | varchar(200) | ✓ | - | - |
| 15 | 校区来源 | varchar(100) | ✓ | - | - |
| 16 | 招生校区 | varchar(100) | ✓ | - | - |
| 17 | 咨询师 | varchar(50) | ✓ | - | - |
| 18 | 所报专业 | varchar(100) | ✓ | - | - |
| 19 | 学制 | varchar(50) | ✓ | - | - |
| 20 | 开班时间 | date | ✓ | - | - |
| 21 | 应收学费金额 | varchar(50) | ✓ | - | - |
| 22 | 班主任姓名 | varchar(50) | ✓ | - | - |
| 23 | 往任班主任 | jsonb | ✓ | - | - |
| 24 | 学员状态 | varchar(50) | ✓ | - | - |
| 25 | 过往专业 | varchar(100) | ✓ | - | - |
| 26 | 毕业学校 | varchar(200) | ✓ | - | - |
| 27 | 联系电话 | varchar(50) | ✓ | - | - |
| 28 | 家长电话 | varchar(200) | ✓ | - | - |
| 29 | 通信地址 | text | ✓ | - | - |
| 30 | 户口性质 | varchar(50) | ✓ | - | - |
| 31 | 就读方式 | varchar(50) | ✓ | - | - |
| 32 | 现住址 | text | ✓ | - | - |
| 33 | 是否承诺注册学历 | varchar(10) | ✓ | - | - |
| 34 | 承诺注册学历性质 | varchar(50) | ✓ | - | - |
| 35 | 承诺注册学历级别 | varchar(50) | ✓ | - | - |
| 36 | 学历学校名称 | varchar(200) | ✓ | - | - |
| 37 | 是否已注册中专或大专 | varchar(50) | ✓ | - | - |
| 38 | 所注册学校 | varchar(200) | ✓ | - | - |
| 39 | 备注 | text | ✓ | - | - |
| 40 | 审批无需就业 | varchar(50) | ✓ | - | - |
| 41 | 创建时间 | timestamp | ✓ | - | - |
| 42 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_班级档案_校区班级序号: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 序, 号, })

#### 索引

- idx_班级档案_校区班级 : (校区名称, 班级名称) [btree]
- uq_班级档案_校区班级序号 [唯一]: (校区名称, 班级名称, 序号) [btree]

### 班级活动计划安排表 {#teaching_quality-班级活动计划安排表}

**字段数**: 16 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 班级名称 | varchar(100) | ✗ | - | - |
| 4 | 年份 | int4(32,0) | ✗ | - | - |
| 5 | 月份 | int4(32,0) | ✗ | - | - |
| 6 | 序号 | int4(32,0) | ✗ | - | - |
| 7 | 时间 | varchar(100) | ✓ | - | - |
| 8 | 地点 | varchar(100) | ✓ | - | - |
| 9 | 活动形式 | varchar(100) | ✓ | - | - |
| 10 | 主要内容 | text | ✓ | - | - |
| 11 | 负责人 | varchar(50) | ✓ | - | - |
| 12 | 预期结果 | text | ✓ | - | - |
| 13 | 过程关键点 | text | ✓ | - | - |
| 14 | 实标结果 | text | ✓ | - | - |
| 15 | 创建时间 | timestamp | ✓ | - | - |
| 16 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_班级活动计划_维度序号: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_班级活动计划_按校区年月 : (校区名称, 年份, 月份) [btree]
- idx_班级活动计划_维度 : (校区名称, 班级名称, 年份, 月份) [btree]
- uq_班级活动计划_维度序号 [唯一]: (校区名称, 班级名称, 年份, 月份, 序号) [btree]

### 班级演讲评分表 {#teaching_quality-班级演讲评分表}

**字段数**: 12 | **估计行数**: 93

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 班级名称 | varchar(100) | ✗ | - | - |
| 4 | 年份 | int4(32,0) | ✗ | - | - |
| 5 | 月份 | int4(32,0) | ✗ | - | - |
| 6 | 序号 | int4(32,0) | ✗ | - | - |
| 7 | 姓名 | varchar(50) | ✓ | - | - |
| 8 | 日期 | varchar(20) | ✓ | - | - |
| 9 | 演讲主题 | text | ✓ | - | - |
| 10 | 评分 | int4(32,0) | ✓ | - | - |
| 11 | 创建时间 | timestamp | ✓ | - | - |
| 12 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_班级演讲评分_维度序号: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_班级演讲评分_维度 : (校区名称, 班级名称, 年份, 月份) [btree]
- uq_班级演讲评分_维度序号 [唯一]: (校区名称, 班级名称, 年份, 月份, 序号) [btree]

### 男宿住宿明细表 {#teaching_quality-男宿住宿明细表}

**字段数**: 92 | **估计行数**: 48

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 序号 | int4(32,0) | ✗ | - | - |
| 5 | 宿舍名称 | varchar(200) | ✓ | - | - |
| 6 | 管理老师 | varchar(100) | ✓ | - | - |
| 7 | 往任管理老师列表 | jsonb | ✓ | - | - |
| 8 | 月份缴费数据 | jsonb | ✓ | - | - |
| 9 | 姓名 | varchar(100) | ✓ | - | - |
| 10 | 学生电话 | varchar(50) | ✓ | - | - |
| 11 | 家长电话 | varchar(50) | ✓ | - | - |
| 12 | 性别 | varchar(10) | ✓ | - | - |
| 13 | 对应班主任 | varchar(100) | ✓ | - | - |
| 14 | 入住日期 | varchar(50) | ✓ | - | - |
| 15 | 搬出时间 | varchar(50) | ✓ | - | - |
| 16 | 房间床位数 | int4(32,0) | ✓ | - | - |
| 17 | 已住宿人数 | int4(32,0) | ✓ | - | - |
| 18 | 剩余床位数 | int4(32,0) | ✓ | - | - |
| 19 | 适合新生床位数 | int4(32,0) | ✓ | - | - |
| 20 | 入住房型 | varchar(200) | ✓ | - | - |
| 21 | 是否住宿 | varchar(10) | ✓ | - | - |
| 22 | 缴费单价 | int4(32,0) | ✓ | - | - |
| 23 | 实际缴纳押金 | int4(32,0) | ✓ | - | - |
| 24 | y22DecAmount | int4(32,0) | ✓ | - | - |
| 25 | y22DecPeriod | varchar(200) | ✓ | - | - |
| 26 | y22DecHeating | int4(32,0) | ✓ | - | - |
| 27 | y22DecNextAmount | int4(32,0) | ✓ | - | - |
| 28 | y22DecNextTime | varchar(100) | ✓ | - | - |
| 29 | y23JanAmount | int4(32,0) | ✓ | - | - |
| 30 | y23JanPeriod | varchar(200) | ✓ | - | - |
| 31 | y23JanHeating | int4(32,0) | ✓ | - | - |
| 32 | y23JanNextAmount | int4(32,0) | ✓ | - | - |
| 33 | y23JanNextTime | varchar(100) | ✓ | - | - |
| 34 | y23FebAmount | int4(32,0) | ✓ | - | - |
| 35 | y23FebPeriod | varchar(200) | ✓ | - | - |
| 36 | y23FebHeating | int4(32,0) | ✓ | - | - |
| 37 | y23FebNextAmount | int4(32,0) | ✓ | - | - |
| 38 | y23FebNextTime | varchar(100) | ✓ | - | - |
| 39 | y23MarAmount | int4(32,0) | ✓ | - | - |
| 40 | y23MarPeriod | varchar(200) | ✓ | - | - |
| 41 | y23MarHeating | int4(32,0) | ✓ | - | - |
| 42 | y23MarNextAmount | int4(32,0) | ✓ | - | - |
| 43 | y23MarNextTime | varchar(100) | ✓ | - | - |
| 44 | y23AprAmount | int4(32,0) | ✓ | - | - |
| 45 | y23AprPeriod | varchar(200) | ✓ | - | - |
| 46 | y23AprHeating | int4(32,0) | ✓ | - | - |
| 47 | y23AprNextAmount | int4(32,0) | ✓ | - | - |
| 48 | y23AprNextTime | varchar(100) | ✓ | - | - |
| 49 | y23MayAmount | int4(32,0) | ✓ | - | - |
| 50 | y23MayPeriod | varchar(200) | ✓ | - | - |
| 51 | y23MayHeating | int4(32,0) | ✓ | - | - |
| 52 | y23MayNextAmount | int4(32,0) | ✓ | - | - |
| 53 | y23MayNextTime | varchar(100) | ✓ | - | - |
| 54 | y23JunAmount | int4(32,0) | ✓ | - | - |
| 55 | y23JunPeriod | varchar(200) | ✓ | - | - |
| 56 | y23JunHeating | int4(32,0) | ✓ | - | - |
| 57 | y23JunNextAmount | int4(32,0) | ✓ | - | - |
| 58 | y23JunNextTime | varchar(100) | ✓ | - | - |
| 59 | y23JulAmount | int4(32,0) | ✓ | - | - |
| 60 | y23JulPeriod | varchar(200) | ✓ | - | - |
| 61 | y23JulHeating | int4(32,0) | ✓ | - | - |
| 62 | y23JulNextAmount | int4(32,0) | ✓ | - | - |
| 63 | y23JulNextTime | varchar(100) | ✓ | - | - |
| 64 | y23AugAmount | int4(32,0) | ✓ | - | - |
| 65 | y23AugPeriod | varchar(200) | ✓ | - | - |
| 66 | y23AugHeating | int4(32,0) | ✓ | - | - |
| 67 | y23AugNextAmount | int4(32,0) | ✓ | - | - |
| 68 | y23AugNextTime | varchar(100) | ✓ | - | - |
| 69 | y23SepAmount | int4(32,0) | ✓ | - | - |
| 70 | y23SepPeriod | varchar(200) | ✓ | - | - |
| 71 | y23SepHeating | int4(32,0) | ✓ | - | - |
| 72 | y23SepNextAmount | int4(32,0) | ✓ | - | - |
| 73 | y23SepNextTime | varchar(100) | ✓ | - | - |
| 74 | y23OctAmount | int4(32,0) | ✓ | - | - |
| 75 | y23OctPeriod | varchar(200) | ✓ | - | - |
| 76 | y23OctHeating | int4(32,0) | ✓ | - | - |
| 77 | y23OctNextAmount | int4(32,0) | ✓ | - | - |
| 78 | y23OctNextTime | varchar(100) | ✓ | - | - |
| 79 | y23NovAmount | int4(32,0) | ✓ | - | - |
| 80 | y23NovPeriod | varchar(200) | ✓ | - | - |
| 81 | y23NovHeating | int4(32,0) | ✓ | - | - |
| 82 | y23NovNextAmount | int4(32,0) | ✓ | - | - |
| 83 | y23NovNextTime | varchar(100) | ✓ | - | - |
| 84 | y23DecAmount | int4(32,0) | ✓ | - | - |
| 85 | y23DecPeriod | varchar(200) | ✓ | - | - |
| 86 | y23DecHeating | int4(32,0) | ✓ | - | - |
| 87 | y23DecNextAmount | int4(32,0) | ✓ | - | - |
| 88 | y23DecNextTime | varchar(100) | ✓ | - | - |
| 89 | 住宿费小计 | int4(32,0) | ✓ | - | - |
| 90 | 备注 | text | ✓ | - | - |
| 91 | 创建时间 | timestamp | ✓ | - | - |
| 92 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 男宿住宿明细表_校区名称_年份_序号_key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 序, 号, })

#### 索引

- ix_teaching_quality_男宿住宿明细表_校区名称 : (校区名称, 年份) [btree]
- 男宿住宿明细表_校区名称_年份_序号_key [唯一]: (校区名称, 年份, 序号) [btree]

### 管理中心就业目标结果手工表 {#teaching_quality-管理中心就业目标结果手工表}

**字段数**: 6 | **估计行数**: 14

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 目标平均就业薪资 | int4(32,0) | ✓ | - | - |
| 5 | 创建时间 | timestamp | ✓ | - | - |
| 6 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_管理中心就业_校区年份: ({, 校, 区, 名, 称, ,, 年, 份, })

#### 索引

- idx_管理中心就业_校区年份 : (校区名称, 年份) [btree]
- uq_管理中心就业_校区年份 [唯一]: (校区名称, 年份) [btree]

### 素质训练登记表 {#teaching_quality-素质训练登记表}

**字段数**: 14 | **估计行数**: 31

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 班级名称 | varchar(100) | ✗ | - | - |
| 4 | 年份 | int4(32,0) | ✗ | - | - |
| 5 | 月份 | int4(32,0) | ✗ | - | - |
| 6 | 序号 | int4(32,0) | ✗ | - | - |
| 7 | 时间 | varchar(50) | ✓ | - | - |
| 8 | 内容 | text | ✓ | - | - |
| 9 | 几节课 | varchar(50) | ✓ | - | - |
| 10 | 作业提交率 | varchar(50) | ✓ | - | - |
| 11 | 考试合格率 | varchar(50) | ✓ | - | - |
| 12 | 问题汇总 | text | ✓ | - | - |
| 13 | 创建时间 | timestamp | ✓ | - | - |
| 14 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_素质训练_维度序号: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, })

#### 索引

- idx_素质训练_维度 : (校区名称, 班级名称, 年份, 月份) [btree]
- uq_素质训练_维度序号 [唯一]: (校区名称, 班级名称, 年份, 月份, 序号) [btree]

### 素质课考试成绩登记表 {#teaching_quality-素质课考试成绩登记表}

**字段数**: 11 | **估计行数**: 95

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 班级名称 | varchar(100) | ✗ | - | - |
| 4 | 年份 | int4(32,0) | ✗ | - | - |
| 5 | 月份 | int4(32,0) | ✗ | - | - |
| 6 | 序号 | int4(32,0) | ✗ | - | - |
| 7 | 学生姓名 | varchar(50) | ✓ | - | - |
| 8 | 科目考试信息 | text | ✓ | - | - |
| 9 | 考试成绩 | varchar(50) | ✓ | - | - |
| 10 | 创建时间 | timestamp | ✓ | - | - |
| 11 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_素质课考试成绩_维度序号_考试: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 年, 份, ,, 月, 份, ,, 序, 号, ,, 科, 目, 考, 试, 信, 息, })

#### 索引

- idx_素质课考试成绩_维度 : (校区名称, 班级名称, 年份, 月份) [btree]
- uq_素质课考试成绩_维度序号_考试 [唯一]: (校区名称, 班级名称, 年份, 月份, 序号, 科目考试信息) [btree]

### 经理功能分析月表 {#teaching_quality-经理功能分析月表}

**字段数**: 22 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 姓名 | varchar(50) | ✗ | - | - |
| 6 | 价值观 | int4(32,0) | ✓ | - | - |
| 7 | 责任感 | int4(32,0) | ✓ | - | - |
| 8 | 执行力 | int4(32,0) | ✓ | - | - |
| 9 | 计划 | int4(32,0) | ✓ | - | - |
| 10 | 组织 | int4(32,0) | ✓ | - | - |
| 11 | 领导 | int4(32,0) | ✓ | - | - |
| 12 | 控制 | int4(32,0) | ✓ | - | - |
| 13 | 学员就业 | int4(32,0) | ✓ | - | - |
| 14 | 口碑招生 | int4(32,0) | ✓ | - | - |
| 15 | 学员流失 | int4(32,0) | ✓ | - | - |
| 16 | 升学 | int4(32,0) | ✓ | - | - |
| 17 | 教务管理能力 | int4(32,0) | ✓ | - | - |
| 18 | 宿舍管理能力 | int4(32,0) | ✓ | - | - |
| 19 | 合计分数 | float8(53) | ✓ | - | - |
| 20 | 备注 | text | ✓ | - | - |
| 21 | 创建时间 | timestamp | ✓ | - | - |
| 22 | 更新时间 | timestamp | ✓ | - | - |

### 自习签到表 {#teaching_quality-自习签到表}

**字段数**: 12 | **估计行数**: 968

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✓ | - | - |
| 3 | 班级名称 | varchar(100) | ✗ | - | - |
| 4 | 年份 | int4(32,0) | ✗ | - | - |
| 5 | 月份 | int4(32,0) | ✗ | - | - |
| 6 | 序号 | int4(32,0) | ✗ | - | - |
| 7 | 学员姓名 | varchar(50) | ✗ | - | - |
| 8 | 槽序号 | int4(32,0) | ✗ | - | - |
| 9 | 到退 | varchar(6) | ✗ | - | - |
| 10 | 值 | text | ✓ | - | - |
| 11 | 创建时间 | timestamp | ✓ | - | - |
| 12 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- uq_自习签到_唯一: ({, 校, 区, 名, 称, ,, 班, 级, 名, 称, ,, 年, 份, ,, 月, 份, ,, 学, 员, 姓, 名, ,, 槽, 序, 号, ,, 到, 退, })

#### 索引

- idx_自习签到_维度 : (校区名称, 班级名称, 年份, 月份) [btree]
- uq_自习签到_唯一 [唯一]: (校区名称, 班级名称, 年份, 月份, 学员姓名, 槽序号, 到退) [btree]

### 退费明细表 {#teaching_quality-退费明细表}

**字段数**: 38 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✓ | - | - |
| 6 | 姓名 | varchar(100) | ✓ | - | - |
| 7 | 性别 | varchar(10) | ✓ | - | - |
| 8 | 身份证号 | varchar(50) | ✓ | - | - |
| 9 | 入学时间 | varchar(50) | ✓ | - | - |
| 10 | 入学年龄 | varchar(50) | ✓ | - | - |
| 11 | 学历 | varchar(50) | ✓ | - | - |
| 12 | 毕业时间 | varchar(50) | ✓ | - | - |
| 13 | 毕业年龄 | varchar(50) | ✓ | - | - |
| 14 | 最高学历证书及性质 | text | ✓ | - | - |
| 15 | 校区来源 | varchar(100) | ✓ | - | - |
| 16 | 咨询师 | varchar(100) | ✓ | - | - |
| 17 | 所报专业 | varchar(100) | ✓ | - | - |
| 18 | 学制 | varchar(50) | ✓ | - | - |
| 19 | 应收学费金额 | int4(32,0) | ✓ | - | - |
| 20 | 班主任姓名 | varchar(100) | ✓ | - | - |
| 21 | 学员状态 | varchar(100) | ✓ | - | - |
| 22 | 过往专业 | varchar(100) | ✓ | - | - |
| 23 | 毕业学校 | varchar(200) | ✓ | - | - |
| 24 | 联系电话 | varchar(50) | ✓ | - | - |
| 25 | 家长电话 | varchar(50) | ✓ | - | - |
| 26 | 通信地址 | text | ✓ | - | - |
| 27 | 户口性质 | varchar(50) | ✓ | - | - |
| 28 | 就读方式 | varchar(50) | ✓ | - | - |
| 29 | 现住址 | text | ✓ | - | - |
| 30 | 是否承诺注册学历 | varchar(10) | ✓ | - | - |
| 31 | 承诺注册学历性质级别名称 | text | ✓ | - | - |
| 32 | 是否已注册中专大专 | varchar(10) | ✓ | - | - |
| 33 | 所注册学校 | varchar(200) | ✓ | - | - |
| 34 | 备注 | text | ✓ | - | - |
| 35 | 退费时间 | date | ✓ | - | - |
| 36 | 退费金额 | int4(32,0) | ✓ | - | - |
| 37 | 创建时间 | timestamp | ✓ | - | - |
| 38 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 退费明细表_校区名称_年份_月份_身份证号_key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 身, 份, 证, 号, })

#### 索引

- ix_teaching_quality_退费明细表_校区名称 : (校区名称, 年份, 月份) [btree]
- 退费明细表_校区名称_年份_月份_身份证号_key [唯一]: (校区名称, 年份, 月份, 身份证号) [btree]

### 长期不上课明细表 {#teaching_quality-长期不上课明细表}

**字段数**: 37 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✓ | - | - |
| 6 | 学生姓名 | varchar(100) | ✓ | - | - |
| 7 | 性别 | varchar(10) | ✓ | - | - |
| 8 | 原班级 | varchar(100) | ✓ | - | - |
| 9 | 原班主任 | varchar(100) | ✓ | - | - |
| 10 | 不来上课开始日期 | varchar(50) | ✓ | - | - |
| 11 | 联系电话 | varchar(50) | ✓ | - | - |
| 12 | 实复学日期 | varchar(50) | ✓ | - | - |
| 13 | 复学班级 | varchar(100) | ✓ | - | - |
| 14 | 复学班级班主任 | varchar(100) | ✓ | - | - |
| 15 | 入学时间 | varchar(50) | ✓ | - | - |
| 16 | 入学年龄 | varchar(50) | ✓ | - | - |
| 17 | 身份证号 | varchar(50) | ✓ | - | - |
| 18 | 咨询师 | varchar(100) | ✓ | - | - |
| 19 | 应收学费 | int4(32,0) | ✓ | - | - |
| 20 | 已收学费 | int4(32,0) | ✓ | - | - |
| 21 | 所报专业 | varchar(100) | ✓ | - | - |
| 22 | 学制 | varchar(50) | ✓ | - | - |
| 23 | 是否承诺注册学历 | varchar(10) | ✓ | - | - |
| 24 | 承诺注册学历性质级别名称 | text | ✓ | - | - |
| 25 | 是否已注册中专大专 | varchar(10) | ✓ | - | - |
| 26 | 所注册学校 | varchar(200) | ✓ | - | - |
| 27 | 已上课时数周期时长 | text | ✓ | - | - |
| 28 | 所学过的课程名称 | text | ✓ | - | - |
| 29 | 剩余没学的课程名称及剩余课时数 | text | ✓ | - | - |
| 30 | 学生不来上课情况说明 | text | ✓ | - | - |
| 31 | 目前学生和家长的想法 | text | ✓ | - | - |
| 32 | 下一步对他的工作计划 | text | ✓ | - | - |
| 33 | 入学协议签署情况 | varchar(100) | ✓ | - | - |
| 34 | 放弃就业声明 | varchar(100) | ✓ | - | - |
| 35 | 备注 | text | ✓ | - | - |
| 36 | 创建时间 | timestamp | ✓ | - | - |
| 37 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 长期不上课明细表_校区名称_年份_月份_身份_key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 身, 份, 证, 号, })

#### 索引

- ix_teaching_quality_长期不上课明细表_校区名称 : (校区名称, 年份, 月份) [btree]
- 长期不上课明细表_校区名称_年份_月份_身份_key [唯一]: (校区名称, 年份, 月份, 身份证号) [btree]

### 长期请假明细表 {#teaching_quality-长期请假明细表}

**字段数**: 38 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('teaching_quality."... | - |
| 2 | 校区名称 | varchar(50) | ✗ | - | - |
| 3 | 年份 | int4(32,0) | ✗ | - | - |
| 4 | 月份 | int4(32,0) | ✗ | - | - |
| 5 | 序号 | int4(32,0) | ✓ | - | - |
| 6 | 学生姓名 | varchar(100) | ✓ | - | - |
| 7 | 性别 | varchar(10) | ✓ | - | - |
| 8 | 原班级 | varchar(100) | ✓ | - | - |
| 9 | 原班主任 | varchar(100) | ✓ | - | - |
| 10 | 请假开始日期 | varchar(50) | ✓ | - | - |
| 11 | 请假截止日期 | varchar(50) | ✓ | - | - |
| 12 | 联系电话 | varchar(50) | ✓ | - | - |
| 13 | 实复学日期 | varchar(50) | ✓ | - | - |
| 14 | 复学班级 | varchar(100) | ✓ | - | - |
| 15 | 复学班级班主任 | varchar(100) | ✓ | - | - |
| 16 | 入学时间 | varchar(50) | ✓ | - | - |
| 17 | 入学年龄 | varchar(50) | ✓ | - | - |
| 18 | 身份证号 | varchar(50) | ✓ | - | - |
| 19 | 咨询师 | varchar(100) | ✓ | - | - |
| 20 | 应收学费 | int4(32,0) | ✓ | - | - |
| 21 | 已收学费 | int4(32,0) | ✓ | - | - |
| 22 | 所报专业 | varchar(100) | ✓ | - | - |
| 23 | 学制 | varchar(50) | ✓ | - | - |
| 24 | 是否承诺注册学历 | varchar(10) | ✓ | - | - |
| 25 | 承诺注册学历性质级别名称 | text | ✓ | - | - |
| 26 | 是否已注册中专大专 | varchar(10) | ✓ | - | - |
| 27 | 所注册学校 | varchar(200) | ✓ | - | - |
| 28 | 已上课时数周期时长 | text | ✓ | - | - |
| 29 | 所学过的课程名称 | text | ✓ | - | - |
| 30 | 剩余没学的课程名称及剩余课时数 | text | ✓ | - | - |
| 31 | 学生长期请假情况说明 | text | ✓ | - | - |
| 32 | 目前学生和家长的想法 | text | ✓ | - | - |
| 33 | 下一步对他的工作计划 | text | ✓ | - | - |
| 34 | 入学协议签署情况 | varchar(100) | ✓ | - | - |
| 35 | 放弃就业声明 | varchar(100) | ✓ | - | - |
| 36 | 备注 | text | ✓ | - | - |
| 37 | 创建时间 | timestamp | ✓ | - | - |
| 38 | 更新时间 | timestamp | ✓ | - | - |

#### 唯一约束

- 长期请假明细表_校区名称_年份_月份_身份证_key: ({, 校, 区, 名, 称, ,, 年, 份, ,, 月, 份, ,, 身, 份, 证, 号, })

#### 索引

- ix_teaching_quality_长期请假明细表_校区名称 : (校区名称, 年份, 月份) [btree]
- 长期请假明细表_校区名称_年份_月份_身份证_key [唯一]: (校区名称, 年份, 月份, 身份证号) [btree]

---

## consult

**表数量**: 30


### 员工功能分析评分表 {#consult-员工功能分析评分表}

**说明**: 员工功能分析评分表

**字段数**: 29 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('consult."员工功能分析评分表... | 记录ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 4 | 员工ID | varchar(50) | ✗ | - | 员工ID（来自public.users） |
| 5 | 员工姓名 | varchar(50) | ✗ | - | 员工姓名 |
| 6 | 员工岗位 | varchar(50) | ✓ | - | 员工岗位 |
| 7 | 员工角色 | varchar(20) | ✓ | - | 员工角色: principal/manager/consultant |
| 8 | 招生收入 | int4(32,0) | ✓ | - | 招生收入评分(满分10) |
| 9 | 面转率 | int4(32,0) | ✓ | - | 面转率评分(满分5) |
| 10 | 上门率 | int4(32,0) | ✓ | - | 上门率评分(满分10) |
| 11 | 总转率 | int4(32,0) | ✓ | - | 总转率评分(满分10) |
| 12 | 宣讲 | int4(32,0) | ✓ | - | 宣讲评分(满分5) |
| 13 | 电话量 | int4(32,0) | ✓ | - | 电话量评分(满分5) |
| 14 | 退费率 | int4(32,0) | ✓ | - | 退费率评分(满分5) |
| 15 | 数据分析 | int4(32,0) | ✓ | - | 数据分析评分(满分5) |
| 16 | 责任心 | int4(32,0) | ✓ | - | 责任心评分(满分5) |
| 17 | 执行力 | int4(32,0) | ✓ | - | 执行力评分(满分5) |
| 18 | 吃苦耐劳 | int4(32,0) | ✓ | - | 吃苦耐劳评分(满分5) |
| 19 | 团队精神 | int4(32,0) | ✓ | - | 团队精神评分(满分5) |
| 20 | 职业化 | int4(32,0) | ✓ | - | 职业化评分(满分5) |
| 21 | 向内归因 | int4(32,0) | ✓ | - | 向内归因评分(满分5) |
| 22 | 结果导向 | int4(32,0) | ✓ | - | 结果导向评分(满分5) |
| 23 | 情绪管理 | int4(32,0) | ✓ | - | 情绪管理评分(满分5) |
| 24 | 沟通能力 | int4(32,0) | ✓ | - | 沟通能力评分(满分5) |
| 25 | 可异地调度 | int4(32,0) | ✓ | - | 可异地调度评分(满分20) |
| 26 | 总分 | int4(32,0) | ✓ | - | 总分(满分120) |
| 27 | 备注 | text | ✓ | - | 备注 |
| 28 | 创建时间 | varchar(50) | ✓ | - | 创建时间 |
| 29 | 更新时间 | varchar(50) | ✓ | - | 更新时间 |

#### 唯一约束

- uq_staff_function_score_year_campus_staff: ({, 年, 份, ,, 校, 区, ,, 员, 工, I, D, })

#### 索引

- idx_staff_function_score_员工ID : (员工ID) [btree]
- idx_staff_function_score_年份 : (年份) [btree]
- idx_staff_function_score_校区 : (校区) [btree]
- uq_staff_function_score_year_campus_staff [唯一]: (年份, 校区, 员工ID) [btree]

### 咨询师人员明细表 {#consult-咨询师人员明细表}

**说明**: 咨询师人员明细表

**字段数**: 11 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('consult."咨询师人员明细表_... | 记录ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 4 | 序号 | int4(32,0) | ✗ | - | 序号 |
| 5 | 姓名 | varchar(50) | ✓ | - | 姓名 |
| 6 | 岗位 | varchar(100) | ✓ | - | 岗位 |
| 7 | 思想 | text | ✓ | - | 思想 |
| 8 | 管理 | text | ✓ | - | 管理 |
| 9 | 业务 | text | ✓ | - | 业务 |
| 10 | 创建时间 | varchar(50) | ✓ | - | 创建时间 |
| 11 | 更新时间 | varchar(50) | ✓ | - | 更新时间 |

#### 唯一约束

- uq_consultant_detail_year_campus_seq: ({, 年, 份, ,, 校, 区, ,, 序, 号, })

#### 索引

- idx_consultant_detail_年份 : (年份) [btree]
- idx_consultant_detail_校区 : (校区) [btree]
- uq_consultant_detail_year_campus_seq [唯一]: (年份, 校区, 序号) [btree]

### 咨询师月度归属记录 {#consult-咨询师月度归属记录}

**字段数**: 11 | **估计行数**: 816

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('consult."咨询师月度归属记录... | 记录ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | 月份 | int4(32,0) | ✗ | - | 月份(1-12) |
| 4 | 咨询师姓名 | varchar(50) | ✗ | - | 咨询师真实姓名 |
| 5 | 岗位 | varchar(50) | ✓ | - | 岗位（咨询师/咨询助理等） |
| 6 | 校区 | varchar(50) | ✗ | - | 该月归属校区 |
| 7 | 是否在职 | int4(32,0) | ✓ | - | 该月是否在职: 1=在职 0=离职/停岗 |
| 8 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 9 | 更新时间 | timestamp | ✓ | - | 更新时间 |
| 10 | 操作人 | varchar(50) | ✓ | - | 最后操作人 |
| 11 | 备注 | varchar(200) | ✓ | - | 备注（如：从盛邦调入） |

#### 唯一约束

- uq_consultant_assignment_year_month_name: ({, 年, 份, ,, 月, 份, ,, 咨, 询, 师, 姓, 名, })

#### 索引

- idx_assignment_consultant : (咨询师姓名) [btree]
- idx_assignment_year_month_campus : (年份, 月份, 校区) [btree]
- idx_assignment_咨询师 : (咨询师姓名) [btree]
- idx_assignment_年份_月份_校区 : (年份, 月份, 校区) [btree]
- uq_consultant_assignment_year_month_name [唯一]: (年份, 月份, 咨询师姓名) [btree]

### 咨询师月度计划数据 {#consult-咨询师月度计划数据}

**字段数**: 13 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('consult."咨询师月度计划数据... | 记录ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 统计年份 |
| 3 | 月份 | int4(32,0) | ✗ | - | 月份（1-12） |
| 4 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 5 | 咨询师 | varchar(50) | ✗ | - | 咨询师姓名 |
| 6 | 计划收入 | numeric(15,2) | ✓ | - | 计划收入（元） |
| 7 | 计划招生 | int4(32,0) | ✓ | - | 计划招生人数 |
| 8 | 创建人ID | int4(32,0) | ✓ | - | 创建人ID |
| 9 | 创建人姓名 | varchar(50) | ✓ | - | 创建人姓名 |
| 10 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 11 | 更新时间 | timestamp | ✓ | - | 更新时间 |
| 12 | 数据类型 | varchar(50) | ✗ | '汇总'::character varying | - |
| 13 | 费用投入 | numeric(15,2) | ✓ | 0 | - |

#### 唯一约束

- uq_consultant_plan_year_month_campus_consultant_type: ({, 年, 份, ,, 月, 份, ,, 校, 区, ,, 咨, 询, 师, ,, 数, 据, 类, 型, })

#### 索引

- idx_consultant_plan_year_campus_consultant : (年份, 校区, 咨询师) [btree]
- idx_consultant_plan_year_campus_month : (年份, 校区, 月份) [btree]
- idx_consultant_plan_年份_校区_咨询师 : (年份, 校区, 咨询师) [btree]
- idx_consultant_plan_年份_校区_数据类型 : (年份, 校区, 数据类型) [btree]
- idx_consultant_plan_年份_校区_月份 : (年份, 校区, 月份) [btree]
- uq_consultant_plan_year_month_campus_consultant_type [唯一]: (年份, 月份, 校区, 咨询师, 数据类型) [btree]

### 咨询沟通记录表 {#consult-咨询沟通记录表}

**说明**: 咨询沟通记录表 - 记录每次与咨询者的沟通详情

**字段数**: 24 | **估计行数**: 0

**主键**: 沟通ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 沟通ID | int4(32,0) | ✗ | nextval('consult."咨询沟通记录表_沟... | 沟通记录ID |
| 2 | 记录ID | int4(32,0) | ✗ | - | 关联的咨询量明细记录ID |
| 3 | 对象ID | int4(32,0) | ✗ | - | 关联的咨询对象ID |
| 4 | 沟通时间 | timestamp | ✗ | - | 沟通时间 |
| 5 | 用时 | int4(32,0) | ✓ | - | 沟通用时（分钟） |
| 6 | 咨询师 | varchar(50) | ✓ | - | 咨询师（沟通人） |
| 7 | 沟通方式 | varchar(20) | ✗ | - | 沟通方式：网聊、电话、当面 |
| 8 | 需求点 | varchar(200) | ✓ | - | 需求点 |
| 9 | 关注点 | varchar(200) | ✓ | - | 关注点 |
| 10 | 抗拒点 | varchar(200) | ✓ | - | 抗拒点 |
| 11 | 咨询内容 | text | ✓ | - | 咨询内容详情 |
| 12 | 咨询结果 | text | ✓ | - | 咨询结果 |
| 13 | 报名意愿 | varchar(20) | ✓ | - | 报名意愿等级：A/B/C/D类 |
| 14 | 有需求 | int4(32,0) | ✓ | - | 是否有需求：0-否，1-是 |
| 15 | 有钱 | int4(32,0) | ✓ | - | 是否有钱：0-否，1-是 |
| 16 | 有时间 | int4(32,0) | ✓ | - | 是否有时间：0-否，1-是 |
| 17 | 有支持 | int4(32,0) | ✓ | - | 是否有支持：0-否，1-是 |
| 18 | 具备条件 | varchar(100) | ✓ | - | 具备条件描述 |
| 19 | 课程意向 | varchar(100) | ✓ | - | 课程意向 |
| 20 | 联系不上 | int4(32,0) | ✓ | - | 是否联系不上：0-否，1-是 |
| 21 | 预定回访时间 | timestamp | ✓ | - | 预定下次回访时间 |
| 22 | 创建人 | varchar(50) | ✓ | - | 创建人 |
| 23 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 24 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_comm_咨询师 : (咨询师) [btree]
- idx_comm_对象ID : (对象ID) [btree]
- idx_comm_对象id : (对象ID) [btree]
- idx_comm_沟通方式 : (沟通方式) [btree]
- idx_comm_沟通时间 : (沟通时间) [btree]
- idx_comm_记录ID : (记录ID) [btree]
- idx_comm_记录id : (记录ID) [btree]

### 咨询缴费明细表 {#consult-咨询缴费明细表}

**说明**: 咨询缴费明细表 - 记录后续每次缴费的详细信息

**字段数**: 10 | **估计行数**: 0

**主键**: 明细ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 明细ID | int4(32,0) | ✗ | nextval('consult."咨询缴费明细表_明... | - |
| 2 | 缴费ID | int4(32,0) | ✗ | - | - |
| 3 | 缴费金额 | int4(32,0) | ✗ | - | - |
| 4 | 缴费时间 | timestamp | ✗ | - | - |
| 5 | 缴费方式 | varchar(50) | ✓ | - | - |
| 6 | 收款人 | varchar(50) | ✓ | - | - |
| 7 | 凭证号 | varchar(100) | ✓ | - | - |
| 8 | 备注 | varchar(500) | ✓ | - | - |
| 9 | 创建人 | varchar(50) | ✓ | - | - |
| 10 | 创建时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |

#### 外键关系

- `缴费ID` → `consult.咨询缴费记录表.缴费ID`

#### 索引

- idx_detail_payment_id : (缴费ID) [btree]
- idx_detail_time : (缴费时间) [btree]

### 咨询缴费记录表 {#consult-咨询缴费记录表}

**说明**: 咨询缴费记录表 - 与咨询量一对一绑定，记录缴费汇总信息

**字段数**: 22 | **估计行数**: 0

**主键**: 缴费ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 缴费ID | int4(32,0) | ✗ | nextval('consult."咨询缴费记录表_缴... | - |
| 2 | 记录ID | int4(32,0) | ✗ | - | 关联咨询量明细表的记录ID（唯一） |
| 3 | 对象ID | int4(32,0) | ✗ | - | - |
| 4 | 应交金额 | int4(32,0) | ✓ | 0 | - |
| 5 | 首款金额 | int4(32,0) | ✓ | 0 | - |
| 6 | 首款时间 | timestamp | ✓ | - | - |
| 7 | 首款方式 | varchar(50) | ✓ | - | - |
| 8 | 首款收款人 | varchar(50) | ✓ | - | - |
| 9 | 首款备注 | varchar(500) | ✓ | - | - |
| 10 | 已交总额 | int4(32,0) | ✓ | 0 | - |
| 11 | 欠费金额 | int4(32,0) | ✓ | 0 | - |
| 12 | 缴费状态 | varchar(20) | ✓ | '未缴费'::character varying | - |
| 13 | 后续缴费次数 | int4(32,0) | ✓ | 0 | - |
| 14 | 班主任 | varchar(50) | ✓ | - | 分配的教质班主任 |
| 15 | 班级 | varchar(100) | ✓ | - | - |
| 16 | 催缴状态 | varchar(50) | ✓ | - | 催缴状态：无需催缴、待催缴、催缴中、已催缴 |
| 17 | 催缴备注 | text | ✓ | - | - |
| 18 | 最后催缴时间 | timestamp | ✓ | - | - |
| 19 | 创建人 | varchar(50) | ✓ | - | - |
| 20 | 创建时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |
| 21 | 更新时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |
| 22 | 首款凭证号 | varchar(100) | ✓ | - | - |

#### 唯一约束

- 咨询缴费记录表_记录ID_key: ({, 记, 录, I, D, })

#### 索引

- idx_payment_object_id : (对象ID) [btree]
- idx_payment_record_id : (记录ID) [btree]
- idx_payment_status : (缴费状态) [btree]
- idx_payment_teacher : (班主任) [btree]
- 咨询缴费记录表_记录ID_key [唯一]: (记录ID) [btree]

### 咨询部人员基础信息表 {#consult-咨询部人员基础信息表}

**说明**: 咨询部人员基础信息表

**字段数**: 22 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('consult."咨询部人员基础信息... | 记录ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | 序号 | int4(32,0) | ✓ | - | 序号 |
| 4 | 员工ID | varchar(50) | ✓ | - | 员工ID（来自public.users） |
| 5 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 6 | 部门 | varchar(50) | ✓ | - | 部门 |
| 7 | 岗位 | varchar(50) | ✓ | - | 岗位 |
| 8 | 岗位类别 | varchar(50) | ✓ | - | 岗位类别（干部/员工） |
| 9 | 姓名 | varchar(50) | ✗ | - | 姓名 |
| 10 | 性别 | varchar(10) | ✓ | - | 性别 |
| 11 | 民族 | varchar(20) | ✓ | - | 民族 |
| 12 | 联系电话 | varchar(50) | ✓ | - | 联系电话 |
| 13 | 籍贯 | varchar(100) | ✓ | - | 籍贯 |
| 14 | 第一学历 | varchar(50) | ✓ | - | 第一学历 |
| 15 | 第一学历专业 | varchar(100) | ✓ | - | 第一学历所学专业 |
| 16 | 第一学历院校 | varchar(200) | ✓ | - | 第一学历毕业院校 |
| 17 | 第二学历 | varchar(50) | ✓ | - | 第二学历 |
| 18 | 第二学历专业 | varchar(100) | ✓ | - | 第二学历所学专业 |
| 19 | 第二学历院校 | varchar(200) | ✓ | - | 第二学历毕业院校 |
| 20 | 备注 | text | ✓ | - | 备注 |
| 21 | 创建时间 | varchar(50) | ✓ | - | 创建时间 |
| 22 | 更新时间 | varchar(50) | ✓ | - | 更新时间 |

#### 唯一约束

- uq_hr_basic_year_campus_name: ({, 年, 份, ,, 校, 区, ,, 姓, 名, })

#### 索引

- idx_hr_basic_员工ID : (员工ID) [btree]
- idx_hr_basic_姓名 : (姓名) [btree]
- idx_hr_basic_年份 : (年份) [btree]
- idx_hr_basic_校区 : (校区) [btree]
- uq_hr_basic_year_campus_name [唯一]: (年份, 校区, 姓名) [btree]

### 咨询部会议记录表 {#consult-咨询部会议记录表}

**字段数**: 5 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('consult."咨询部会议记录表_... | 记录ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | 表格数据 | json | ✗ | - | 会议记录表格 JSON |
| 4 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 5 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_咨询会议记录_年份 [唯一]: (年份) [btree]

### 咨询部入职离职明细表 {#consult-咨询部入职离职明细表}

**说明**: 咨询部入职离职明细表

**字段数**: 11 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('consult."咨询部入职离职明细... | 记录ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | 板块 | varchar(50) | ✓ | - | 板块 |
| 4 | 岗位 | varchar(50) | ✓ | - | 岗位 |
| 5 | 类别 | varchar(50) | ✓ | - | 类别 |
| 6 | 姓名 | varchar(50) | ✓ | - | 姓名 |
| 7 | 入职时间 | date | ✓ | - | 入职时间 |
| 8 | 离职时间 | date | ✓ | - | 离职时间 |
| 9 | 备注 | text | ✓ | - | 备注 |
| 10 | 创建时间 | varchar(50) | ✓ | - | 创建时间 |
| 11 | 更新时间 | varchar(50) | ✓ | - | 更新时间 |

#### 索引

- idx_entry_exit_detail_姓名 : (姓名) [btree]
- idx_entry_exit_detail_岗位 : (岗位) [btree]
- idx_entry_exit_detail_年份 : (年份) [btree]

### 咨询部入职离职汇总表 {#consult-咨询部入职离职汇总表}

**字段数**: 22 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('consult."咨询部入职离职汇总... | 记录ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 统计年份 |
| 3 | 岗位 | varchar(50) | ✗ | - | 岗位名称（咨询干部/咨询/咨询助理/渠道） |
| 4 | 指标类型 | varchar(20) | ✗ | - | 指标类型（实际招聘人数/离职人数） |
| 5 | 一月 | int4(32,0) | ✓ | - | 1月数据 |
| 6 | 二月 | int4(32,0) | ✓ | - | 2月数据 |
| 7 | 三月 | int4(32,0) | ✓ | - | 3月数据 |
| 8 | 四月 | int4(32,0) | ✓ | - | 4月数据 |
| 9 | 五月 | int4(32,0) | ✓ | - | 5月数据 |
| 10 | 六月 | int4(32,0) | ✓ | - | 6月数据 |
| 11 | 七月 | int4(32,0) | ✓ | - | 7月数据 |
| 12 | 八月 | int4(32,0) | ✓ | - | 8月数据 |
| 13 | 九月 | int4(32,0) | ✓ | - | 9月数据 |
| 14 | 十月 | int4(32,0) | ✓ | - | 10月数据 |
| 15 | 十一月 | int4(32,0) | ✓ | - | 11月数据 |
| 16 | 十二月 | int4(32,0) | ✓ | - | 12月数据 |
| 17 | 合计 | int4(32,0) | ✓ | - | 全年合计 |
| 18 | 校区 | varchar(50) | ✓ | - | 校区 |
| 19 | 创建人ID | int4(32,0) | ✓ | - | 创建人ID |
| 20 | 创建人姓名 | varchar(50) | ✓ | - | 创建人姓名 |
| 21 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 22 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_entry_exit_年份_岗位_指标 : (年份, 岗位, 指标类型) [btree]
- idx_entry_exit_校区 : (校区) [btree]

### 咨询部培训周度表 {#consult-咨询部培训周度表}

**说明**: 咨询部培训计划与成绩周度统计表

**字段数**: 17 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('consult."咨询部培训周度表_... | 记录ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | 岗位 | varchar(50) | ✓ | - | 岗位名称 |
| 4 | 培训时间 | date | ✓ | - | 培训时间（年-月-日） |
| 5 | 培训项目 | varchar(200) | ✓ | - | 培训项目（价值观、校区专业知识培训、岗位知识培训、职业素养等） |
| 6 | 主要内容 | varchar(500) | ✓ | - | 主要内容（培训的标题/主题） |
| 7 | 培训方式 | varchar(50) | ✓ | - | 培训方式（演讲、互动、授课） |
| 8 | 组织负责人 | varchar(50) | ✓ | - | 组织负责人 |
| 9 | 培训人次 | int4(32,0) | ✓ | - | 培训人次 |
| 10 | 合格人数 | int4(32,0) | ✓ | - | 合格人数 |
| 11 | 考试合格率 | numeric(5,2) | ✓ | - | 考试合格率（百分比） |
| 12 | 平均成绩 | numeric(5,2) | ✓ | - | 平均成绩 |
| 13 | 校区 | varchar(50) | ✓ | - | 校区 |
| 14 | 创建人ID | int4(32,0) | ✓ | - | 创建人ID |
| 15 | 创建人姓名 | varchar(50) | ✓ | - | 创建人姓名 |
| 16 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 17 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_培训周度_培训时间 : (培训时间) [btree]
- idx_培训周度_岗位 : (岗位) [btree]
- idx_培训周度_年份 : (年份) [btree]
- ix_consult_咨询部培训周度表_年份 : (年份) [btree]

### 咨询部培训月度表 {#consult-咨询部培训月度表}

**说明**: 咨询部培训月度表

**字段数**: 9 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('consult."咨询部培训月度表_... | 记录ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | 岗位 | varchar(50) | ✗ | - | 岗位名称（校长、咨询经理、咨询师、运营） |
| 4 | 月度数据 | json | ✗ | - | 12个月的培训数据JSON |
| 5 | 校区 | varchar(50) | ✓ | - | 校区 |
| 6 | 创建人ID | int4(32,0) | ✓ | - | 创建人ID |
| 7 | 创建人姓名 | varchar(50) | ✓ | - | 创建人姓名 |
| 8 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 9 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_培训月度_年份岗位 [唯一]: (年份, 岗位) [btree]
- ix_consult_咨询部培训月度表_岗位 : (岗位) [btree]
- ix_consult_咨询部培训月度表_年份 : (年份) [btree]

### 咨询部职数汇总表 {#consult-咨询部职数汇总表}

**说明**: 咨询部职数汇总表

**字段数**: 12 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('consult."咨询部职数汇总表_... | 记录ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 4 | 咨询总职数 | int4(32,0) | ✓ | - | 咨询总职数 |
| 5 | 咨询干部职数 | int4(32,0) | ✓ | - | 咨询干部职数 |
| 6 | 咨询员工职数 | int4(32,0) | ✓ | - | 咨询员工职数 |
| 7 | 渠道总职数 | int4(32,0) | ✓ | - | 渠道总职数 |
| 8 | 县办 | int4(32,0) | ✓ | - | 县办职数 |
| 9 | 乡办 | int4(32,0) | ✓ | - | 乡办职数 |
| 10 | 信息员 | int4(32,0) | ✓ | - | 信息员职数 |
| 11 | 创建时间 | varchar(50) | ✓ | - | 创建时间 |
| 12 | 更新时间 | varchar(50) | ✓ | - | 更新时间 |

#### 唯一约束

- uq_staffing_summary_year_campus: ({, 年, 份, ,, 校, 区, })

#### 索引

- idx_staffing_summary_年份 : (年份) [btree]
- idx_staffing_summary_校区 : (校区) [btree]
- uq_staffing_summary_year_campus [唯一]: (年份, 校区) [btree]

### 咨询部访谈记录表 {#consult-咨询部访谈记录表}

**字段数**: 5 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('consult."咨询部访谈记录表_... | 记录ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | 表格数据 | json | ✗ | - | 访谈表格 JSON |
| 4 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 5 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_咨询访谈记录_年份 [唯一]: (年份) [btree]

### 咨询量主表 {#consult-咨询量主表}

**字段数**: 22 | **估计行数**: 3,507

**主键**: 对象ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 对象ID | int4(32,0) | ✗ | nextval('consult."咨询量主表_对象I... | 对象ID，唯一标识一个咨询者 |
| 2 | 电话列表 | json | ✗ | - | 电话号码列表，支持多个电话 |
| 3 | 咨询日期列表 | json | ✓ | - | 咨询日期列表，按咨询顺序存储 |
| 4 | 最新咨询者姓名 | varchar(50) | ✓ | - | 最新咨询者姓名 |
| 5 | 最新状态 | varchar(20) | ✓ | - | 最新状态 |
| 6 | 咨询次数 | int4(32,0) | ✓ | - | 咨询次数 |
| 7 | 首次登记时间 | timestamp | ✗ | - | 首次登记时间 |
| 8 | 首次分量人 | varchar(50) | ✓ | - | 首次分量人 |
| 9 | 首次咨询师 | varchar(50) | ✓ | - | 首次咨询师 |
| 10 | 最后更新时间 | timestamp | ✓ | - | 最后更新时间 |
| 11 | 校区 | varchar(50) | ✓ | - | 校区 |
| 12 | 最后追访时间 | timestamp | ✓ | - | 最后追访时间（私域保护期判断依据） |
| 13 | 保护期状态 | varchar(20) | ✓ | '私域保护中'::character varying | 保护期状态：私域保护中/已释放到校域/已释放到公域 |
| 14 | 释放时间 | timestamp | ✓ | - | 释放到校域/公域的时间 |
| 15 | 是否已转量 | int4(32,0) | ✓ | 0 | 是否已转量：0-否，1-是 |
| 16 | 转量类型 | varchar(20) | ✓ | - | 转量类型：同城转量/跨省转量 |
| 17 | 转量阶段 | varchar(20) | ✓ | - | 转量阶段：上门前/上门后/报名后 |
| 18 | 原校区 | varchar(50) | ✓ | - | 转量前的原校区 |
| 19 | 目标校区 | varchar(50) | ✓ | - | 转量后的目标校区 |
| 20 | 转量时间 | timestamp | ✓ | - | 转量时间 |
| 21 | 转量操作人 | varchar(50) | ✓ | - | 转量操作人 |
| 22 | 转量原因 | text | ✓ | - | 转量原因 |

#### 索引

- idx_consultation_最新咨询者姓名 : (最新咨询者姓名) [btree]
- idx_consultation_校区 : (校区) [btree]
- idx_consultation_首次登记时间 : (首次登记时间) [btree]
- idx_main_原校区 : (原校区) [btree]
- idx_main_是否已转量 : (是否已转量) [btree]
- idx_main_目标校区 : (目标校区) [btree]
- idx_main_转量类型 : (转量类型) [btree]
- idx_主表_保护期状态 : (保护期状态) [btree]
- idx_主表_最后追访时间 : (最后追访时间) [btree]

### 咨询量交接记录 {#consult-咨询量交接记录}

**字段数**: 25 | **估计行数**: 0

**主键**: 交接ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 交接ID | int4(32,0) | ✗ | nextval('consult."咨询量交接记录_交... | 交接ID |
| 2 | 咨询记录ID | int4(32,0) | ✗ | - | 关联的咨询量明细表记录ID |
| 3 | 姓名 | varchar(50) | ✓ | - | 咨询者姓名 |
| 4 | 性别 | varchar(10) | ✓ | - | 性别 |
| 5 | 电话 | varchar(20) | ✓ | - | 电话 |
| 6 | 学历 | varchar(20) | ✓ | - | 学历 |
| 7 | 报名专业 | varchar(100) | ✓ | - | 报名专业 |
| 8 | 已交学费 | varchar(50) | ✓ | - | 已交学费金额 |
| 9 | 量来源 | varchar(50) | ✓ | - | 量来源 |
| 10 | 媒体来源 | varchar(50) | ✓ | - | 媒体来源 |
| 11 | 咨询师 | varchar(50) | ✓ | - | 咨询师 |
| 12 | 状态 | varchar(20) | ✓ | - | 状态（报名/订座） |
| 13 | 校区 | varchar(50) | ✓ | - | 校区 |
| 14 | 交接人 | varchar(50) | ✓ | - | 交接人（咨询师） |
| 15 | 交接人ID | int4(32,0) | ✓ | - | 交接人ID |
| 16 | 交接时间 | timestamp | ✓ | - | 交接时间 |
| 17 | 交接备注 | text | ✓ | - | 交接备注 |
| 18 | 处理状态 | varchar(20) | ✓ | - | 处理状态：待分配/已分配/已完成 |
| 19 | 分配班级 | varchar(100) | ✓ | - | 分配的班级名称 |
| 20 | 分配班主任 | varchar(50) | ✓ | - | 分配的班主任 |
| 21 | 分配时间 | timestamp | ✓ | - | 分配时间 |
| 22 | 分配人 | varchar(50) | ✓ | - | 分配操作人 |
| 23 | 分配人ID | int4(32,0) | ✓ | - | 分配操作人ID |
| 24 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 25 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_handover_campus : (校区) [btree]
- idx_handover_status : (处理状态) [btree]
- idx_handover_time : (交接时间) [btree]

### 咨询量导出审批人 {#consult-咨询量导出审批人}

**字段数**: 7 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('consult."咨询量导出审批人_... | - |
| 2 | user_id | int4(32,0) | ✗ | - | 用户ID |
| 3 | user_name | varchar(50) | ✗ | - | 用户名 |
| 4 | real_name | varchar(50) | ✗ | - | 真实姓名 |
| 5 | is_active | bool | ✓ | - | 是否启用 |
| 6 | created_at | timestamp | ✓ | now() | 创建时间 |
| 7 | created_by | int4(32,0) | ✓ | - | 创建人ID |

### 咨询量导出申请 {#consult-咨询量导出申请}

**字段数**: 16 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('consult."咨询量导出申请_i... | - |
| 2 | applicant_id | int4(32,0) | ✗ | - | 申请人ID |
| 3 | applicant_name | varchar(50) | ✗ | - | 申请人姓名 |
| 4 | applicant_campus | varchar(50) | ✓ | - | 申请人校区 |
| 5 | reason | text | ✗ | - | 申请原因 |
| 6 | filters | json | ✓ | - | 筛选条件 |
| 7 | total_records | int4(32,0) | ✓ | - | 记录总数 |
| 8 | status | varchar(20) | ✓ | - | 状态: pending/approved/rejected |
| 9 | approver_id | int4(32,0) | ✓ | - | 审批人ID |
| 10 | approver_name | varchar(50) | ✓ | - | 审批人姓名 |
| 11 | approval_time | timestamp | ✓ | - | 审批时间 |
| 12 | approval_comment | text | ✓ | - | 审批意见 |
| 13 | download_url | varchar(500) | ✓ | - | 下载地址 |
| 14 | download_expires_at | timestamp | ✓ | - | 下载过期时间 |
| 15 | created_at | timestamp | ✓ | now() | 创建时间 |
| 16 | updated_at | timestamp | ✓ | now() | 更新时间 |

### 咨询量明细表_v2 {#consult-咨询量明细表_v2}

**字段数**: 95 | **估计行数**: 3,127

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('consult."咨询量明细表_v2... | 记录ID |
| 2 | 对象ID | int4(32,0) | ✗ | - | 关联的对象ID |
| 3 | 登记日期 | timestamp | ✗ | - | 登记日期，精确到年月日时分秒 |
| 4 | 登记时间 | timestamp | ✓ | - | 系统登记时间 |
| 5 | 分量人 | varchar(50) | ✓ | - | 分量人 |
| 6 | 咨询师 | varchar(50) | ✓ | - | 咨询师 |
| 7 | 咨询者姓名 | varchar(50) | ✓ | - | 咨询者姓名 |
| 8 | 年龄 | varchar(20) | ✓ | - | 年龄 |
| 9 | 性别 | varchar(10) | ✓ | - | 性别 |
| 10 | 电话 | varchar(20) | ✓ | - | 电话（必填） |
| 11 | QQ | varchar(20) | ✓ | - | QQ |
| 12 | 微信 | varchar(50) | ✓ | - | 微信 |
| 13 | 抖音 | varchar(50) | ✓ | - | 抖音 |
| 14 | 快手 | varchar(50) | ✓ | - | 快手 |
| 15 | 学历 | varchar(20) | ✓ | - | 学历 |
| 16 | 状态 | varchar(20) | ✓ | - | 状态 |
| 17 | 位置 | varchar(100) | ✓ | - | 位置 |
| 18 | 报名意向 | varchar(50) | ✓ | - | 报名意向 |
| 19 | 咨询类别 | varchar(50) | ✓ | - | 咨询类别 |
| 20 | 量来源 | varchar(50) | ✓ | - | 量来源 |
| 21 | 媒体来源 | varchar(50) | ✓ | - | 媒体来源 |
| 22 | 关键字 | varchar(50) | ✓ | - | 关键字 |
| 23 | 备注 | text | ✓ | - | 备注 |
| 24 | 校区 | varchar(50) | ✓ | - | 校区 |
| 25 | 是否无效量 | int4(32,0) | ✓ | - | 是否无效量：0-否，1-是 |
| 26 | 无效原因 | varchar(100) | ✓ | - | 无效原因 |
| 27 | 是否不算量 | int4(32,0) | ✓ | - | 是否不算量：0-否，1-是 |
| 28 | 不算量原因 | varchar(100) | ✓ | - | 不算量原因 |
| 29 | 是否上门 | int4(32,0) | ✓ | - | 是否上门：0-否，1-是 |
| 30 | 上门时间 | timestamp | ✓ | - | 上门时间 |
| 31 | 是否报名 | int4(32,0) | ✓ | - | 是否报名：0-否，1-是 |
| 32 | 报名时间 | timestamp | ✓ | - | 报名时间 |
| 33 | 是否订座 | int4(32,0) | ✓ | - | 是否订座：0-否，1-是 |
| 34 | 是否校园量 | int4(32,0) | ✓ | - | 是否校园量：0-否，1-是 |
| 35 | 网络专员 | varchar(50) | ✓ | - | 网络专员 |
| 36 | 渠道专员 | varchar(50) | ✓ | - | 渠道专员 |
| 37 | 留量时间 | varchar(50) | ✓ | - | 留量时间 |
| 38 | 咨询结果 | text | ✓ | - | 咨询结果 |
| 39 | 代咨 | varchar(50) | ✓ | - | 代咨 |
| 40 | 网转上门 | int4(32,0) | ✓ | - | 网转上门 |
| 41 | 网络新媒体 | int4(32,0) | ✓ | - | 网络新媒体 |
| 42 | 口碑上门 | int4(32,0) | ✓ | - | 口碑上门 |
| 43 | 渠道上门 | int4(32,0) | ✓ | - | 渠道上门 |
| 44 | 校园新渠道 | int4(32,0) | ✓ | - | 校园新渠道 |
| 45 | 新媒体来源 | int4(32,0) | ✓ | - | 新媒体来源 |
| 46 | 就读学校 | varchar(100) | ✓ | - | 就读学校 |
| 47 | 目前状态 | varchar(50) | ✓ | - | 目前状态 |
| 48 | 地区 | varchar(50) | ✓ | - | 地区 |
| 49 | 县 | varchar(50) | ✓ | - | 县 |
| 50 | 报名专业 | varchar(100) | ✓ | - | 报名专业 |
| 51 | 咨询时间 | varchar(50) | ✓ | - | 咨询时间 |
| 52 | 录量人 | varchar(50) | ✓ | - | 录量人（当前登录用户的real_name） |
| 53 | 创建人ID | int4(32,0) | ✓ | - | 创建人ID |
| 54 | 创建人姓名 | varchar(50) | ✓ | - | 创建人姓名 |
| 55 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 56 | 更新时间 | timestamp | ✓ | - | 更新时间 |
| 57 | 口碑提供人 | varchar(50) | ✓ | - | 口碑提供人（量来源为口碑时填写） |
| 58 | 已交学费 | varchar(50) | ✓ | - | - |
| 59 | 是否已交接 | int4(32,0) | ✓ | 0 | - |
| 60 | 交接时间 | timestamp | ✓ | - | - |
| 61 | 交接人 | varchar(50) | ✓ | - | - |
| 62 | 长期短期 | varchar(20) | ✓ | - | 长期/短期 |
| 63 | 课程 | varchar(100) | ✓ | - | 课程 |
| 64 | 全款 | int4(32,0) | ✓ | 0 | 全款金额 |
| 65 | 分期 | int4(32,0) | ✓ | 0 | 分期金额 |
| 66 | 注册 | int4(32,0) | ✓ | 0 | 注册金额 |
| 67 | 贷款 | int4(32,0) | ✓ | 0 | 贷款金额 |
| 68 | 详细地址 | varchar(200) | ✓ | - | 详细地址 |
| 69 | 订座时间 | timestamp | ✓ | - | 订座时间 |
| 70 | 订座金额 | int4(32,0) | ✓ | 0 | 订座金额 |
| 71 | 缴费金额 | int4(32,0) | ✓ | 0 | - |
| 72 | 是否退费 | int4(32,0) | ✓ | 0 | - |
| 73 | 退费原因 | varchar(200) | ✓ | - | - |
| 74 | 退费金额 | int4(32,0) | ✓ | 0 | - |
| 75 | 分期备注 | varchar(200) | ✓ | - | - |
| 76 | 最近追访时间 | timestamp | ✓ | - | 最近追访时间 |
| 77 | 追访记录 | text | ✓ | - | 追访记录内容 |
| 78 | 是否已转量 | int4(32,0) | ✓ | 0 | 是否已转量：0-否，1-是 |
| 79 | 转量类型 | varchar(20) | ✓ | - | 转量类型：同城转量/跨省转量 |
| 80 | 转量阶段 | varchar(20) | ✓ | - | 转量阶段：上门前/上门后/报名后 |
| 81 | 原校区 | varchar(50) | ✓ | - | 转量前的原校区 |
| 82 | 目标校区 | varchar(50) | ✓ | - | 转量后的目标校区 |
| 83 | 转量时间 | timestamp | ✓ | - | 转量时间 |
| 84 | 转量操作人 | varchar(50) | ✓ | - | 转量操作人 |
| 85 | 转量原因 | text | ✓ | - | 转量原因 |
| 86 | 原咨询师 | varchar(100) | ✓ | - | - |
| 87 | 转自咨询师 | varchar(100) | ✓ | - | - |
| 88 | 咨询师转量次数 | int4(32,0) | ✓ | 0 | - |
| 89 | 转量审批状态 | varchar(50) | ✓ | - | - |
| 90 | 转量审批人 | varchar(100) | ✓ | - | - |
| 91 | 转量审批时间 | timestamp | ✓ | - | - |
| 92 | 转量审批意见 | varchar(500) | ✓ | - | - |
| 93 | 渠道代理 | varchar(50) | ✓ | - | - |
| 94 | 网聊专员 | varchar(50) | ✓ | - | - |
| 95 | 咨询次数 | int4(32,0) | ✓ | 1 | - |

#### 索引

- idx_detail_分量人 : (分量人) [btree]
- idx_detail_原校区 : (原校区) [btree]
- idx_detail_咨询师 : (咨询师) [btree]
- idx_detail_咨询者姓名 : (咨询者姓名) [btree]
- idx_detail_媒体来源 : (媒体来源) [btree]
- idx_detail_对象ID : (对象ID) [btree]
- idx_detail_是否已转量 : (是否已转量) [btree]
- idx_detail_校区 : (校区) [btree]
- idx_detail_状态 : (状态) [btree]
- idx_detail_电话 : (电话) [btree]
- idx_detail_登记日期 : (登记日期) [btree]
- idx_detail_目标校区 : (目标校区) [btree]
- idx_detail_转量类型 : (转量类型) [btree]
- idx_detail_量来源 : (量来源) [btree]

### 当面标准化检查表 {#consult-当面标准化检查表}

**字段数**: 22 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('consult."当面标准化检查表_... | 记录ID |
| 2 | 咨询日期 | timestamp | ✗ | - | 咨询日期 |
| 3 | 学员姓名 | varchar(50) | ✗ | - | 学员姓名 |
| 4 | 性别 | varchar(10) | ✓ | - | 性别 |
| 5 | 年龄 | varchar(10) | ✓ | - | 年龄 |
| 6 | 状态 | varchar(20) | ✓ | - | 状态 |
| 7 | 需求 | text | ✓ | - | 需求 |
| 8 | 关注点 | text | ✓ | - | 关注点 |
| 9 | 抗拒点 | text | ✓ | - | 抗拒点 |
| 10 | 陪同人 | varchar(50) | ✓ | - | 陪同人 |
| 11 | 决策人 | varchar(50) | ✓ | - | 决策人 |
| 12 | 地区 | varchar(100) | ✓ | - | 地区 |
| 13 | 记录类型 | varchar(20) | ✗ | - | 记录类型（预案/复盘） |
| 14 | 关联预案ID | int4(32,0) | ✓ | - | 关联的预案ID |
| 15 | 咨询步骤内容 | json | ✓ | - | 咨询步骤内容 |
| 16 | 自我总结 | text | ✓ | - | 自我总结 |
| 17 | 领导指正 | text | ✓ | - | 领导指正 |
| 18 | 创建人ID | int4(32,0) | ✓ | - | 创建人ID |
| 19 | 创建人姓名 | varchar(50) | ✓ | - | 创建人姓名 |
| 20 | 校区 | varchar(50) | ✓ | - | 校区 |
| 21 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 22 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 外键关系

- `关联预案ID` → `consult.当面标准化检查表.记录ID`

#### 索引

- idx_face_to_face_关联预案ID : (关联预案ID) [btree]
- idx_face_to_face_咨询日期 : (咨询日期) [btree]
- idx_face_to_face_学员姓名 : (学员姓名) [btree]
- idx_face_to_face_校区 : (校区) [btree]
- idx_face_to_face_记录类型 : (记录类型) [btree]

### 当面标准化模板配置 {#consult-当面标准化模板配置}

**字段数**: 14 | **估计行数**: 0

**主键**: 模板ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 模板ID | int4(32,0) | ✗ | nextval('consult."当面标准化模板配置... | 模板ID |
| 2 | 模板名称 | varchar(100) | ✗ | - | 模板名称 |
| 3 | 模板类型 | varchar(20) | ✗ | - | 模板类型（预案/复盘） |
| 4 | 咨询步骤配置 | json | ✗ | - | 咨询步骤配置 |
| 5 | 基本信息字段配置 | json | ✓ | - | 基本信息字段配置 |
| 6 | 是否启用 | int4(32,0) | ✓ | - | 是否启用（0-禁用 1-启用） |
| 7 | 是否默认 | int4(32,0) | ✓ | - | 是否默认模板（0-否 1-是） |
| 8 | 排序序号 | int4(32,0) | ✓ | - | 排序序号 |
| 9 | 备注 | text | ✓ | - | 备注 |
| 10 | 创建人ID | int4(32,0) | ✓ | - | 创建人ID |
| 11 | 创建人姓名 | varchar(50) | ✓ | - | 创建人姓名 |
| 12 | 校区 | varchar(50) | ✓ | - | 校区 |
| 13 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 14 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_face_template_是否启用 : (是否启用) [btree]
- idx_face_template_是否默认 : (是否默认) [btree]
- idx_face_template_校区 : (校区) [btree]
- idx_face_template_模板类型 : (模板类型) [btree]

### 校区月度财务数据 {#consult-校区月度财务数据}

**字段数**: 14 | **估计行数**: 72

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('consult."校区月度财务数据_... | 记录ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 统计年份 |
| 3 | 月份 | int4(32,0) | ✗ | - | 月份（1-12） |
| 4 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 5 | 数据类型 | varchar(50) | ✗ | - | 数据类型（SEM/新媒体/市场口碑/合作伙伴/口碑/渠道/校区新媒体/汇总） |
| 6 | 计划收入 | numeric(15,2) | ✓ | - | 计划收入（元） |
| 7 | 实际收入 | numeric(15,2) | ✓ | - | 实际收入（元） |
| 8 | 计划招生 | int4(32,0) | ✓ | - | 计划招生人数 |
| 9 | 实际招生 | int4(32,0) | ✓ | - | 实际招生人数 |
| 10 | 退费人数 | int4(32,0) | ✓ | - | 退费人数 |
| 11 | 创建人ID | int4(32,0) | ✓ | - | 创建人ID |
| 12 | 创建人姓名 | varchar(50) | ✓ | - | 创建人姓名 |
| 13 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 14 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_financial_年份_数据类型 : (年份, 数据类型) [btree]
- idx_financial_年份_校区_月份_类型 : (年份, 校区, 月份, 数据类型) [btree]

### 渠道人员明细表 {#consult-渠道人员明细表}

**说明**: 渠道人员明细表

**字段数**: 11 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('consult."渠道人员明细表_记... | 记录ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 4 | 序号 | int4(32,0) | ✗ | - | 序号 |
| 5 | 姓名 | varchar(50) | ✓ | - | 姓名 |
| 6 | 岗位 | varchar(100) | ✓ | - | 岗位 |
| 7 | 思想 | text | ✓ | - | 思想 |
| 8 | 管理 | text | ✓ | - | 管理 |
| 9 | 业务 | text | ✓ | - | 业务 |
| 10 | 创建时间 | varchar(50) | ✓ | - | 创建时间 |
| 11 | 更新时间 | varchar(50) | ✓ | - | 更新时间 |

#### 唯一约束

- uq_channel_detail_year_campus_seq: ({, 年, 份, ,, 校, 区, ,, 序, 号, })

#### 索引

- idx_channel_detail_年份 : (年份) [btree]
- idx_channel_detail_校区 : (校区) [btree]
- uq_channel_detail_year_campus_seq [唯一]: (年份, 校区, 序号) [btree]

### 渠道代理数据 {#consult-渠道代理数据}

**字段数**: 15 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int8(64,0) | ✗ | nextval('consult."渠道代理数据_id... | 主键ID |
| 2 | 年度 | int4(32,0) | ✗ | - | 年度 |
| 3 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 4 | 月份 | int4(32,0) | ✗ | - | 月份 |
| 5 | 渠道代理 | varchar(50) | ✗ | - | 渠道代理姓名 |
| 6 | 区域数 | varchar(50) | ✓ | - | 区域数 |
| 7 | 咨询量 | int4(32,0) | ✓ | - | 咨询量 |
| 8 | 上门量 | int4(32,0) | ✓ | - | 上门量 |
| 9 | 订座 | int4(32,0) | ✓ | - | 订座 |
| 10 | 实际招生 | int4(32,0) | ✓ | - | 实际招生 |
| 11 | 退费人数 | int4(32,0) | ✓ | - | 退费人数 |
| 12 | 渠道总职数 | int4(32,0) | ✓ | - | 渠道总职数 |
| 13 | 县办 | int4(32,0) | ✓ | - | 县办 |
| 14 | 乡办 | int4(32,0) | ✓ | - | 乡办 |
| 15 | 信息员 | int4(32,0) | ✓ | - | 信息员 |

### 电话标准化检查表 {#consult-电话标准化检查表}

**字段数**: 16 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('consult."电话标准化检查表_... | 记录ID |
| 2 | 校区 | varchar(50) | ✓ | - | 校区 |
| 3 | 咨询师 | varchar(50) | ✗ | - | 咨询师 |
| 4 | 审核人 | varchar(50) | ✓ | - | 审核人 |
| 5 | 日期 | timestamp | ✗ | - | 日期 |
| 6 | 学员姓名 | varchar(50) | ✓ | - | 学员姓名 |
| 7 | 联系方式 | varchar(50) | ✓ | - | 联系方式 |
| 8 | 检查内容 | json | ✓ | - | 检查内容（含步骤、子结构、次子结构） |
| 9 | 总结 | text | ✓ | - | 总结 |
| 10 | 备注 | text | ✓ | - | 备注 |
| 11 | 总分 | int4(32,0) | ✓ | - | 总分 |
| 12 | 得分 | int4(32,0) | ✓ | - | 得分 |
| 13 | 创建人ID | int4(32,0) | ✓ | - | 创建人ID |
| 14 | 创建人姓名 | varchar(50) | ✓ | - | 创建人姓名 |
| 15 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 16 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_phone_check_创建时间 : (创建时间) [btree]
- idx_phone_check_咨询师 : (咨询师) [btree]
- idx_phone_check_日期 : (日期) [btree]
- idx_phone_check_校区 : (校区) [btree]

### 电话标准化模板配置 {#consult-电话标准化模板配置}

**字段数**: 12 | **估计行数**: 0

**主键**: 模板ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 模板ID | int4(32,0) | ✗ | nextval('consult."电话标准化模板配置... | 模板ID |
| 2 | 模板名称 | varchar(100) | ✗ | - | 模板名称 |
| 3 | 模板内容 | json | ✗ | - | 模板内容（步骤、子结构、次子结构） |
| 4 | 是否启用 | int4(32,0) | ✓ | - | 是否启用（0-禁用 1-启用） |
| 5 | 是否默认 | int4(32,0) | ✓ | - | 是否默认模板（0-否 1-是） |
| 6 | 排序序号 | int4(32,0) | ✓ | - | 排序序号 |
| 7 | 备注 | text | ✓ | - | 备注 |
| 8 | 创建人ID | int4(32,0) | ✓ | - | 创建人ID |
| 9 | 创建人姓名 | varchar(50) | ✓ | - | 创建人姓名 |
| 10 | 校区 | varchar(50) | ✓ | - | 校区 |
| 11 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 12 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_phone_template_是否启用 : (是否启用) [btree]
- idx_phone_template_是否默认 : (是否默认) [btree]
- idx_phone_template_校区 : (校区) [btree]

### 管理中心核心数据汇总 {#consult-管理中心核心数据汇总}

**字段数**: 13 | **估计行数**: 0

**主键**: 记录ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 记录ID | int4(32,0) | ✗ | nextval('consult."管理中心核心数据汇... | 记录ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 统计年份 |
| 3 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 4 | 数据类型 | varchar(50) | ✗ | - | 数据类型（SEM/新媒体/市场口碑/合作伙伴/口碑/渠道/校区新媒体/汇总） |
| 5 | 计划收入 | numeric(15,2) | ✓ | - | 计划收入（元） |
| 6 | 实际收入 | numeric(15,2) | ✓ | - | 实际收入（元） |
| 7 | 计划招生 | int4(32,0) | ✓ | - | 计划招生人数 |
| 8 | 实际招生 | int4(32,0) | ✓ | - | 实际招生人数 |
| 9 | 退费人数 | int4(32,0) | ✓ | - | 退费人数 |
| 10 | 创建人ID | int4(32,0) | ✓ | - | 创建人ID |
| 11 | 创建人姓名 | varchar(50) | ✓ | - | 创建人姓名 |
| 12 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 13 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_mgnt_core_年份_数据类型 : (年份, 数据类型) [btree]
- idx_mgnt_core_年份_校区_类型 : (年份, 校区, 数据类型) [btree]

### 缴费汇总表 {#consult-缴费汇总表}

**字段数**: 13 | **估计行数**: 0

**主键**: 汇总ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 汇总ID | int4(32,0) | ✗ | nextval('consult."缴费汇总表_汇总I... | 汇总ID |
| 2 | 记录ID | int4(32,0) | ✗ | - | 关联的咨询量明细记录ID |
| 3 | 对象ID | int4(32,0) | ✗ | - | 关联的咨询对象ID |
| 4 | 应交金额 | numeric(10,2) | ✓ | - | 应交金额 |
| 5 | 首款金额 | numeric(10,2) | ✓ | - | 首款金额 |
| 6 | 已交金额 | numeric(10,2) | ✓ | - | 已交金额 |
| 7 | 欠费金额 | numeric(10,2) | ✓ | - | 欠费金额 |
| 8 | 缴费状态 | varchar(20) | ✓ | - | 缴费状态：未缴费、部分缴费、已缴清 |
| 9 | 后续交费次数 | int4(32,0) | ✓ | - | 后续交费次数 |
| 10 | 备注 | text | ✓ | - | 备注 |
| 11 | 创建人 | varchar(50) | ✓ | - | 创建人 |
| 12 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 13 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- 缴费汇总表_记录ID_key: ({, 记, 录, I, D, })

#### 索引

- idx_payment_summary_对象ID : (对象ID) [btree]
- idx_payment_summary_缴费状态 : (缴费状态) [btree]
- idx_payment_summary_记录ID : (记录ID) [btree]
- idx_缴费汇总_对象ID : (对象ID) [btree]
- idx_缴费汇总_缴费状态 : (缴费状态) [btree]
- 缴费汇总表_记录ID_key [唯一]: (记录ID) [btree]

### 缴费记录表 {#consult-缴费记录表}

**字段数**: 13 | **估计行数**: 0

**主键**: 缴费ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 缴费ID | int4(32,0) | ✗ | nextval('consult."缴费记录表_缴费I... | 缴费记录ID |
| 2 | 记录ID | int4(32,0) | ✗ | - | 关联的咨询量明细记录ID |
| 3 | 对象ID | int4(32,0) | ✗ | - | 关联的咨询对象ID |
| 4 | 缴费类型 | varchar(20) | ✗ | - | 缴费类型：首款、后续交费 |
| 5 | 缴费金额 | numeric(10,2) | ✗ | - | 本次缴费金额 |
| 6 | 缴费时间 | timestamp | ✗ | - | 缴费时间 |
| 7 | 缴费方式 | varchar(50) | ✓ | - | 缴费方式：现金、微信、支付宝、银行卡、刷卡、其他 |
| 8 | 收款人 | varchar(50) | ✓ | - | 收款人 |
| 9 | 备注 | text | ✓ | - | 缴费备注 |
| 10 | 凭证号 | varchar(100) | ✓ | - | 收据/凭证号 |
| 11 | 创建人 | varchar(50) | ✓ | - | 创建人 |
| 12 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 13 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_payment_record_对象ID : (对象ID) [btree]
- idx_payment_record_缴费时间 : (缴费时间) [btree]
- idx_payment_record_缴费类型 : (缴费类型) [btree]
- idx_payment_record_记录ID : (记录ID) [btree]
- idx_缴费记录_对象ID : (对象ID) [btree]
- idx_缴费记录_缴费时间 : (缴费时间) [btree]
- idx_缴费记录_缴费类型 : (缴费类型) [btree]
- idx_缴费记录_记录ID : (记录ID) [btree]

---

## market

**表数量**: 60


### 枚举类型

- **userrole**: ADMIN, MANAGER, TEACHER, CONSULTANT, STAFF, VIEWER
- **userstatus**: ACTIVE, INACTIVE, SUSPENDED, PENDING

### baidu_marketing_app {#market-baidu_marketing_app}

**说明**: 百度营销应用配置表

**字段数**: 10 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market.baidu_marke... | 主键ID |
| 2 | app_id | varchar(64) | ✗ | - | 应用ID |
| 3 | app_name | varchar(100) | ✗ | - | 应用名称 |
| 4 | secret_key | varchar(128) | ✗ | - | 应用密钥（加密存储） |
| 5 | callback_url | varchar(500) | ✗ | - | 回调地址 |
| 6 | developer_user_id | int8(64,0) | ✗ | - | 开发者用户ID |
| 7 | scope | varchar(500) | ✓ | - | 权限范围 |
| 8 | status | int4(32,0) | ✓ | - | 状态: 1-正常, 0-禁用 |
| 9 | created_at | timestamp | ✓ | - | 创建时间 |
| 10 | updated_at | timestamp | ✓ | - | 更新时间 |

#### 索引

- ix_market_baidu_marketing_app_app_id [唯一]: (app_id) [btree]

### baidu_marketing_auth_log {#market-baidu_marketing_auth_log}

**说明**: 百度营销授权日志表

**字段数**: 12 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market.baidu_marke... | 主键ID |
| 2 | app_id | varchar(64) | ✗ | - | 应用ID |
| 3 | user_id | int8(64,0) | ✓ | - | 用户ID |
| 4 | action | varchar(50) | ✗ | - | 操作类型: callback/exchange_token/refresh_token/revoke |
| 5 | status | varchar(20) | ✗ | - | 状态: success/failed |
| 6 | error_code | varchar(20) | ✓ | - | 错误码 |
| 7 | error_message | text | ✓ | - | 错误信息 |
| 8 | request_data | text | ✓ | - | 请求数据（脱敏） |
| 9 | response_data | text | ✓ | - | 响应数据（脱敏） |
| 10 | ip_address | varchar(50) | ✓ | - | IP地址 |
| 11 | user_agent | varchar(500) | ✓ | - | User-Agent |
| 12 | created_at | timestamp | ✓ | - | 创建时间 |

#### 索引

- idx_baidu_marketing_app_action : (app_id, action) [btree]
- idx_baidu_marketing_user_action : (user_id, action) [btree]
- ix_market_baidu_marketing_auth_log_app_id : (app_id) [btree]
- ix_market_baidu_marketing_auth_log_created_at : (created_at) [btree]

### baidu_marketing_token {#market-baidu_marketing_token}

**说明**: 百度营销Token表

**字段数**: 15 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market.baidu_marke... | 主键ID |
| 2 | app_id | varchar(64) | ✗ | - | 应用ID |
| 3 | user_id | int8(64,0) | ✗ | - | 授权用户ID（ucid） |
| 4 | user_name | varchar(100) | ✗ | - | 推广账户名称（ucname） |
| 5 | open_id | varchar(64) | ✓ | - | 用户标识 |
| 6 | access_token | text | ✗ | - | 授权令牌 |
| 7 | refresh_token | text | ✗ | - | 刷新令牌 |
| 8 | expires_at | timestamp | ✗ | - | accessToken过期时间 |
| 9 | refresh_expires_at | timestamp | ✗ | - | refreshToken过期时间 |
| 10 | user_acct_type | int4(32,0) | ✓ | - | 账户类型: 1-普通账户, 2-超管账户 |
| 11 | master_uid | int8(64,0) | ✓ | - | 超管账户ID（如果是子账户） |
| 12 | master_name | varchar(100) | ✓ | - | 超管账户名称 |
| 13 | status | int4(32,0) | ✓ | - | 状态: 1-正常, 0-已失效 |
| 14 | created_at | timestamp | ✓ | - | 创建时间 |
| 15 | updated_at | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_baidu_marketing_app_user: ({, a, p, p, _, i, d, ,, u, s, e, r, _, i, d, })

#### 索引

- idx_baidu_marketing_expires_at : (expires_at) [btree]
- idx_baidu_marketing_status_expires : (status, expires_at) [btree]
- ix_market_baidu_marketing_token_app_id : (app_id) [btree]
- ix_market_baidu_marketing_token_user_id : (user_id) [btree]
- uq_baidu_marketing_app_user [唯一]: (app_id, user_id) [btree]

### 冀美投放明细表 {#market-冀美投放明细表}

**字段数**: 13 | **估计行数**: 0

**主键**: 明细ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 明细ID | int4(32,0) | ✗ | nextval('market."冀美投放明细表_明细... | 明细ID |
| 2 | 日期 | date | ✗ | - | 日期(年月日) |
| 3 | 媒体来源 | varchar(10) | ✗ | - | 媒体来源 |
| 4 | 消费金额 | numeric(10,2) | ✗ | - | 消费金额(元) |
| 5 | 展现量 | int4(32,0) | ✗ | - | 展现量 |
| 6 | 点击量 | int4(32,0) | ✗ | - | 点击量 |
| 7 | IP | int4(32,0) | ✗ | - | IP |
| 8 | PV | int4(32,0) | ✗ | - | PV |
| 9 | 对话量 | int4(32,0) | ✗ | - | 对话量 |
| 10 | 有效对话 | int4(32,0) | ✗ | - | 有效对话 |
| 11 | 咨询量 | int4(32,0) | ✗ | - | 咨询量 |
| 12 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 13 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_冀美投放明细表_媒体来源 : (媒体来源) [btree]
- idx_冀美投放明细表_日期 : (日期) [btree]

### 原美投放明细表 {#market-原美投放明细表}

**字段数**: 13 | **估计行数**: 0

**主键**: 明细ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 明细ID | int4(32,0) | ✗ | nextval('market."原美投放明细表_明细... | 明细ID |
| 2 | 日期 | date | ✗ | - | 日期(年月日) |
| 3 | 媒体来源 | varchar(10) | ✗ | - | 媒体来源 |
| 4 | 消费金额 | numeric(10,2) | ✗ | - | 消费金额(元) |
| 5 | 展现量 | int4(32,0) | ✗ | - | 展现量 |
| 6 | 点击量 | int4(32,0) | ✗ | - | 点击量 |
| 7 | IP | int4(32,0) | ✗ | - | IP |
| 8 | PV | int4(32,0) | ✗ | - | PV |
| 9 | 对话量 | int4(32,0) | ✗ | - | 对话量 |
| 10 | 有效对话 | int4(32,0) | ✗ | - | 有效对话 |
| 11 | 咨询量 | int4(32,0) | ✗ | - | 咨询量 |
| 12 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 13 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_原美投放明细表_媒体来源 : (媒体来源) [btree]
- idx_原美投放明细表_日期 : (日期) [btree]

### 太美投放明细表 {#market-太美投放明细表}

**字段数**: 13 | **估计行数**: 0

**主键**: 明细ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 明细ID | int4(32,0) | ✗ | nextval('market."太美投放明细表_明细... | 明细ID |
| 2 | 日期 | date | ✗ | - | 日期(年月日) |
| 3 | 媒体来源 | varchar(10) | ✗ | - | 媒体来源 |
| 4 | 消费金额 | numeric(10,2) | ✗ | - | 消费金额(元) |
| 5 | 展现量 | int4(32,0) | ✗ | - | 展现量 |
| 6 | 点击量 | int4(32,0) | ✗ | - | 点击量 |
| 7 | IP | int4(32,0) | ✗ | - | IP |
| 8 | PV | int4(32,0) | ✗ | - | PV |
| 9 | 对话量 | int4(32,0) | ✗ | - | 对话量 |
| 10 | 有效对话 | int4(32,0) | ✗ | - | 有效对话 |
| 11 | 咨询量 | int4(32,0) | ✗ | - | 咨询量 |
| 12 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 13 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_太美投放明细表_媒体来源 : (媒体来源) [btree]
- idx_太美投放明细表_日期 : (日期) [btree]

### 市场部AI研发功能分析表 {#market-市场部AI研发功能分析表}

**字段数**: 7 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部AI研发功能分... | - |
| 2 | year | varchar(10) | ✗ | - | 年份 |
| 3 | employee_key | varchar(100) | ✗ | - | 员工唯一标识 |
| 4 | row_id | int4(32,0) | ✗ | - | 评分项序号(1-18) |
| 5 | score | float8(53) | ✗ | - | 得分 |
| 6 | created_at | timestamp | ✗ | now() | - |
| 7 | updated_at | timestamp | ✗ | now() | - |

#### 索引

- idx_AI研发功能分析_员工 : (employee_key) [btree]
- idx_AI研发功能分析_年份 : (year) [btree]

### 市场部B站日度数据表 {#market-市场部B站日度数据表}

**字段数**: 20 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部B站日度数据表... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 日期 | date | ✗ | - | 日期（年月日） |
| 4 | B站实际收入 | numeric(10,2) | ✗ | - | B站实际收入 |
| 5 | 退费数 | int4(32,0) | ✗ | - | 退费数 |
| 6 | 净报名 | int4(32,0) | ✗ | - | 净报名 |
| 7 | 毛报总数 | int4(32,0) | ✗ | - | 毛报总数 |
| 8 | 订座数 | int4(32,0) | ✗ | - | 订座数 |
| 9 | 上门人数 | int4(32,0) | ✗ | - | 上门人数 |
| 10 | B站咨询量 | int4(32,0) | ✗ | - | B站咨询量 |
| 11 | B站花费 | numeric(10,2) | ✗ | - | B站花费 |
| 12 | 展示量 | int4(32,0) | ✗ | - | 展示量 |
| 13 | 点击量 | int4(32,0) | ✗ | - | 点击量 |
| 14 | 单次点击价格 | numeric(10,2) | ✗ | - | 单次点击价格 |
| 15 | 千次展示价格 | numeric(10,2) | ✗ | - | 千次展示价格 |
| 16 | 表单 | int4(32,0) | ✗ | - | 表单 |
| 17 | 转化数 | int4(32,0) | ✗ | - | 转化数 |
| 18 | 有效咨询量 | int4(32,0) | ✗ | - | 有效咨询量 |
| 19 | 创建时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |
| 20 | 更新时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |

#### 唯一约束

- uq_市场部B站日度数据表_校区_日期: ({, 校, 区, ,, 日, 期, })

#### 索引

- idx_市场部B站日度数据表_日期 : (日期) [btree]
- idx_市场部B站日度数据表_校区 : (校区) [btree]
- idx_市场部B站日度数据表_校区_日期 : (校区, 日期) [btree]
- uq_市场部B站日度数据表_校区_日期 [唯一]: (校区, 日期) [btree]

### 市场部SEM其他平台日度数据表 {#market-市场部SEM其他平台日度数据表}

**字段数**: 15 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部SEM其他平台... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 日期 | date | ✗ | - | 日期（年月日） |
| 4 | 其他收入 | numeric(10,2) | ✗ | - | 其他收入 |
| 5 | 退费数 | int4(32,0) | ✗ | - | 退费数 |
| 6 | 净报名 | int4(32,0) | ✗ | - | 净报名 |
| 7 | 毛报数 | int4(32,0) | ✗ | - | 毛报数 |
| 8 | 订座数 | int4(32,0) | ✗ | - | 订座数 |
| 9 | 上门人数 | int4(32,0) | ✗ | - | 上门人数 |
| 10 | 其他咨询量 | int4(32,0) | ✗ | - | 其他咨询量 |
| 11 | 其他消费 | numeric(10,2) | ✗ | - | 其他消费 |
| 12 | 校区网站直接访问 | int4(32,0) | ✗ | - | 校区网站/直接访问 |
| 13 | GEO | int4(32,0) | ✗ | - | GEO |
| 14 | 创建时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |
| 15 | 更新时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |

#### 唯一约束

- uq_市场部SEM其他平台日度数据表_校区_日期: ({, 校, 区, ,, 日, 期, })

#### 索引

- idx_市场部SEM其他平台日度数据表_日期 : (日期) [btree]
- idx_市场部SEM其他平台日度数据表_校区 : (校区) [btree]
- idx_市场部SEM其他平台日度数据表_校区_日期 : (校区, 日期) [btree]
- uq_市场部SEM其他平台日度数据表_校区_日期 [唯一]: (校区, 日期) [btree]

### 市场部SEM月度计划表 {#market-市场部SEM月度计划表}

**字段数**: 11 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部SEM月度计划... | 主键ID |
| 2 | year | varchar(4) | ✗ | - | 年份，格式YYYY |
| 3 | month | int4(32,0) | ✗ | - | 月份，1-12 |
| 4 | campus | varchar(50) | ✗ | - | 校区名称 |
| 5 | channel | varchar(50) | ✗ | - | 渠道名称，如百度推广、校区网站等 |
| 6 | plan_income | numeric(14,2) | ✓ | - | 计划收入 |
| 7 | plan_enrollment | int4(32,0) | ✓ | - | 计划报名 |
| 8 | plan_consult_volume | int4(32,0) | ✓ | - | 计划咨询量 |
| 9 | plan_cost | numeric(14,2) | ✓ | - | 计划消费 |
| 10 | created_at | timestamp | ✓ | - | 创建时间 |
| 11 | updated_at | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_sem_plan_year_month_campus_channel: ({, y, e, a, r, ,, m, o, n, t, h, ,, c, a, m, p, u, s, ,, c, h, a, n, n, e, l, })

#### 索引

- idx_sem_plan_campus : (campus) [btree]
- idx_sem_plan_channel : (channel) [btree]
- idx_sem_plan_year : (year) [btree]
- uq_sem_plan_year_month_campus_channel [唯一]: (year, month, campus, channel) [btree]

### 市场部SEM百度推广日度数据表 {#market-市场部SEM百度推广日度数据表}

**字段数**: 23 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部SEM百度推广... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 日期 | date | ✗ | - | 日期（年月日） |
| 4 | 百度收入 | numeric(10,2) | ✗ | - | 百度收入 |
| 5 | 退费数 | int4(32,0) | ✗ | - | 退费数 |
| 6 | 净报名 | int4(32,0) | ✗ | - | 净报名 |
| 7 | 毛报数 | int4(32,0) | ✗ | - | 毛报数 |
| 8 | 订座数 | int4(32,0) | ✗ | - | 订座数 |
| 9 | 上门人数 | int4(32,0) | ✗ | - | 上门人数 |
| 10 | 百度咨询量 | int4(32,0) | ✗ | - | 百度咨询量 |
| 11 | 百度消费 | numeric(10,2) | ✗ | - | 百度消费 |
| 12 | 百度表单 | int4(32,0) | ✗ | - | 百度表单 |
| 13 | 中心来电 | int4(32,0) | ✗ | - | 中心来电 |
| 14 | 百度聊出 | int4(32,0) | ✗ | - | 百度聊出 |
| 15 | 总咨询量 | int4(32,0) | ✗ | - | 总咨询量 |
| 16 | 有效咨询量 | int4(32,0) | ✗ | - | 有效咨询量 |
| 17 | 百度总对话 | int4(32,0) | ✗ | - | 百度总对话 |
| 18 | 有效对话 | int4(32,0) | ✗ | - | 有效对话 |
| 19 | 展现 | int4(32,0) | ✗ | - | 展现 |
| 20 | 点击 | int4(32,0) | ✗ | - | 点击 |
| 21 | 消费 | numeric(10,2) | ✗ | - | 消费 |
| 22 | 创建时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |
| 23 | 更新时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |

#### 唯一约束

- uq_市场部SEM百度推广日度数据表_校区_日期: ({, 校, 区, ,, 日, 期, })

#### 索引

- idx_市场部SEM百度推广日度数据表_日期 : (日期) [btree]
- idx_市场部SEM百度推广日度数据表_校区 : (校区) [btree]
- idx_市场部SEM百度推广日度数据表_校区_日期 : (校区, 日期) [btree]
- uq_市场部SEM百度推广日度数据表_校区_日期 [唯一]: (校区, 日期) [btree]

### 市场部中层功能分析权重表 {#market-市场部中层功能分析权重表}

**字段数**: 6 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部中层功能分析权... | - |
| 2 | year | varchar(10) | ✗ | - | 年份 |
| 3 | row_id | int4(32,0) | ✗ | - | 评分项序号(1-20) |
| 4 | weight | float8(53) | ✗ | - | 权重百分比 |
| 5 | created_at | timestamp | ✗ | now() | - |
| 6 | updated_at | timestamp | ✗ | now() | - |

#### 索引

- idx_中层功能分析权重_年份 : (year) [btree]

### 市场部中层功能分析表 {#market-市场部中层功能分析表}

**字段数**: 7 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部中层功能分析表... | - |
| 2 | year | varchar(10) | ✗ | - | 年份 |
| 3 | employee_key | varchar(100) | ✗ | - | 员工唯一标识 |
| 4 | row_id | int4(32,0) | ✗ | - | 评分项序号(1-20) |
| 5 | rating | float8(53) | ✗ | - | 评分 |
| 6 | created_at | timestamp | ✗ | now() | - |
| 7 | updated_at | timestamp | ✗ | now() | - |

#### 索引

- idx_中层功能分析_员工 : (employee_key) [btree]
- idx_中层功能分析_年份 : (year) [btree]

### 市场部会议记录表 {#market-市场部会议记录表}

**字段数**: 11 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部会议记录表_i... | - |
| 2 | meeting_time | varchar(100) | ✗ | - | 时间 |
| 3 | location | varchar(200) | ✗ | - | 地点 |
| 4 | host | varchar(100) | ✗ | - | 主持人 |
| 5 | important_leader | varchar(200) | ✗ | - | 重要领导 |
| 6 | participants | text | ✗ | - | 参与人 |
| 7 | agenda | text | ✗ | - | 议题 |
| 8 | issues_resolved | text | ✗ | - | 问题解决 |
| 9 | issues_pending | text | ✗ | - | 问题待解决 |
| 10 | created_at | timestamp | ✗ | now() | - |
| 11 | updated_at | timestamp | ✗ | now() | - |

#### 索引

- idx_市场部会议记录_时间 : (meeting_time) [btree]

### 市场部免费推广分类信息日度数据表 {#market-市场部免费推广分类信息日度数据表}

**字段数**: 22 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部免费推广分类信... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 日期 | date | ✗ | - | 数据日期 |
| 4 | 分类信息实际收入 | numeric(15,2) | ✓ | - | 分类信息实际收入 |
| 5 | 分类信息报名转化率 | numeric(10,2) | ✓ | - | 分类信息报名转化率 |
| 6 | 退费数 | int4(32,0) | ✓ | - | 退费数 |
| 7 | 净报名 | int4(32,0) | ✓ | - | 净报名 |
| 8 | 毛报总数 | int4(32,0) | ✓ | - | 毛报总数 |
| 9 | 订座数 | int4(32,0) | ✓ | - | 订座数 |
| 10 | 上门人数 | int4(32,0) | ✓ | - | 上门人数 |
| 11 | 分类信息咨询量 | int4(32,0) | ✓ | - | 分类信息咨询量 |
| 12 | 咨询量成本 | numeric(15,2) | ✓ | - | 咨询量成本 |
| 13 | 分类信息花费 | numeric(15,2) | ✓ | - | 分类信息花费 |
| 14 | 同城有效条数 | int4(32,0) | ✓ | - | 58同城有效条数 |
| 15 | 同城浏览量 | int4(32,0) | ✓ | - | 58同城浏览量 |
| 16 | 同城收藏数 | int4(32,0) | ✓ | - | 58同城收藏数 |
| 17 | 同城咨询量 | int4(32,0) | ✓ | - | 58同城咨询量 |
| 18 | 赶集有效条数 | int4(32,0) | ✓ | - | 赶集网有效条数 |
| 19 | 赶集浏览量 | int4(32,0) | ✓ | - | 赶集网浏览量 |
| 20 | 赶集收藏数 | int4(32,0) | ✓ | - | 赶集网收藏数 |
| 21 | 赶集咨询量 | int4(32,0) | ✓ | - | 赶集网咨询量 |
| 22 | 备注 | text | ✓ | - | 备注 |

#### 索引

- idx_free_classified_campus_date : (校区, 日期) [btree]

### 市场部免费推广分类信息明细登记表 {#market-市场部免费推广分类信息明细登记表}

**字段数**: 11 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部免费推广分类信... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 月份 | varchar(10) | ✗ | - | 月份，格式：YYYY-MM |
| 4 | 序号 | int4(32,0) | ✗ | - | 序号 |
| 5 | 日期 | date | ✗ | - | 发布日期 |
| 6 | 发布平台 | varchar(50) | ✓ | - | 发布平台 |
| 7 | 重点人群 | varchar(100) | ✓ | - | 重点人群 |
| 8 | 主题标题 | varchar(500) | ✓ | - | 主题/标题 |
| 9 | 分类信息链接 | text | ✓ | - | 分类信息链接 |
| 10 | 有效数 | int4(32,0) | ✓ | - | 有效数 |
| 11 | 备注 | text | ✓ | - | 备注 |

#### 索引

- idx_classified_detail_campus_month : (校区, 月份) [btree]

### 市场部免费推广地图日度数据表 {#market-市场部免费推广地图日度数据表}

**字段数**: 18 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部免费推广地图日... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 日期 | date | ✗ | - | 数据日期 |
| 4 | 地图实际收入 | numeric(15,2) | ✓ | - | 地图实际收入 |
| 5 | 地图报名转化率 | numeric(10,2) | ✓ | - | 地图报名转化率 |
| 6 | 退费数 | int4(32,0) | ✓ | - | 退费数 |
| 7 | 净报名 | int4(32,0) | ✓ | - | 净报名 |
| 8 | 毛报总数 | int4(32,0) | ✓ | - | 毛报总数 |
| 9 | 订座数 | int4(32,0) | ✓ | - | 订座数 |
| 10 | 上门人数 | int4(32,0) | ✓ | - | 上门人数 |
| 11 | 地图咨询量 | int4(32,0) | ✓ | - | 地图咨询量 |
| 12 | 咨询量成本 | numeric(15,2) | ✓ | - | 咨询量成本 |
| 13 | 地图花费 | numeric(15,2) | ✓ | - | 地图花费 |
| 14 | 百度地图浏览量 | int4(32,0) | ✓ | - | 百度地图浏览量 |
| 15 | 百度地图咨询量 | int4(32,0) | ✓ | - | 百度地图咨询量 |
| 16 | 高德地图浏览量 | int4(32,0) | ✓ | - | 高德地图浏览量 |
| 17 | 高德地图咨询量 | int4(32,0) | ✓ | - | 高德地图咨询量 |
| 18 | 备注 | text | ✓ | - | 备注 |

#### 索引

- idx_free_map_campus_date : (校区, 日期) [btree]

### 市场部免费推广微信平台日度数据表 {#market-市场部免费推广微信平台日度数据表}

**字段数**: 22 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部免费推广微信平... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 日期 | date | ✗ | - | 数据日期 |
| 4 | 微信平台实际收入 | numeric(15,2) | ✓ | - | 微信平台实际收入 |
| 5 | 微信平台报名转化率 | numeric(10,2) | ✓ | - | 微信平台报名转化率 |
| 6 | 退费数 | int4(32,0) | ✓ | - | 退费数 |
| 7 | 净报名 | int4(32,0) | ✓ | - | 净报名 |
| 8 | 毛报总数 | int4(32,0) | ✓ | - | 毛报总数 |
| 9 | 订座数 | int4(32,0) | ✓ | - | 订座数 |
| 10 | 上门人数 | int4(32,0) | ✓ | - | 上门人数 |
| 11 | 微信平台咨询量 | int4(32,0) | ✓ | - | 微信平台咨询量 |
| 12 | 咨询量成本 | numeric(15,2) | ✓ | - | 咨询量成本 |
| 13 | 微信平台花费 | numeric(15,2) | ✓ | - | 微信平台花费 |
| 14 | 公众号文章数 | int4(32,0) | ✓ | - | 公众号文章数 |
| 15 | 公众号阅读量 | int4(32,0) | ✓ | - | 公众号阅读量 |
| 16 | 公众号点赞数 | int4(32,0) | ✓ | - | 公众号点赞数 |
| 17 | 公众号分享数 | int4(32,0) | ✓ | - | 公众号分享数 |
| 18 | 公众号咨询量 | int4(32,0) | ✓ | - | 公众号咨询量 |
| 19 | 朋友圈发布数 | int4(32,0) | ✓ | - | 朋友圈发布数 |
| 20 | 朋友圈互动量 | int4(32,0) | ✓ | - | 朋友圈互动量 |
| 21 | 朋友圈咨询量 | int4(32,0) | ✓ | - | 朋友圈咨询量 |
| 22 | 备注 | text | ✓ | - | 备注 |

#### 索引

- idx_free_wechat_campus_date : (校区, 日期) [btree]

### 市场部免费推广微信平台明细登记表 {#market-市场部免费推广微信平台明细登记表}

**字段数**: 13 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部免费推广微信平... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 月份 | varchar(10) | ✗ | - | 月份，格式：YYYY-MM |
| 4 | 序号 | int4(32,0) | ✗ | - | 序号 |
| 5 | 日期 | date | ✗ | - | 发布日期 |
| 6 | 发布平台 | varchar(50) | ✓ | - | 发布平台 |
| 7 | 重点人群 | varchar(100) | ✓ | - | 重点人群 |
| 8 | 主题题目 | varchar(500) | ✓ | - | 主题/题目 |
| 9 | 剪辑短视频小程序名称 | varchar(200) | ✓ | - | 剪辑短视频/小程序名称 |
| 10 | 秒 | int4(32,0) | ✓ | - | 视频时长(秒) |
| 11 | 发布链接 | text | ✓ | - | 发布链接 |
| 12 | 有效数 | int4(32,0) | ✓ | - | 有效数 |
| 13 | 备注 | text | ✓ | - | 备注 |

#### 索引

- idx_wechat_detail_campus_month : (校区, 月份) [btree]

### 市场部免费推广月度计划表 {#market-市场部免费推广月度计划表}

**字段数**: 10 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部免费推广月度计... | 主键ID |
| 2 | year | varchar(4) | ✗ | - | 年份，格式YYYY |
| 3 | month | int4(32,0) | ✗ | - | 月份，1-12 |
| 4 | campus | varchar(50) | ✗ | - | 校区名称 |
| 5 | plan_income | numeric(14,2) | ✓ | - | 计划收入 |
| 6 | plan_enrollment | int4(32,0) | ✓ | - | 计划报名 |
| 7 | plan_consult_volume | int4(32,0) | ✓ | - | 计划咨询量 |
| 8 | plan_cost | numeric(14,2) | ✓ | - | 计划消费 |
| 9 | created_at | timestamp | ✓ | - | 创建时间 |
| 10 | updated_at | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_free_promotion_plan_year_month_campus: ({, y, e, a, r, ,, m, o, n, t, h, ,, c, a, m, p, u, s, })

#### 索引

- idx_free_promotion_plan_campus : (campus) [btree]
- idx_free_promotion_plan_year : (year) [btree]
- uq_free_promotion_plan_year_month_campus [唯一]: (year, month, campus) [btree]

### 市场部免费推广社交新媒体日度数据表 {#market-市场部免费推广社交新媒体日度数据表}

**字段数**: 47 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部免费推广社交新... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 日期 | date | ✗ | - | 数据日期 |
| 4 | 社交新媒体实际收入 | numeric(15,2) | ✓ | - | 社交新媒体实际收入 |
| 5 | 社交新媒体报名转化率 | numeric(10,2) | ✓ | - | 社交新媒体报名转化率 |
| 6 | 退费数 | int4(32,0) | ✓ | - | 退费数 |
| 7 | 净报名 | int4(32,0) | ✓ | - | 净报名 |
| 8 | 毛报总数 | int4(32,0) | ✓ | - | 毛报总数 |
| 9 | 订座数 | int4(32,0) | ✓ | - | 订座数 |
| 10 | 上门人数 | int4(32,0) | ✓ | - | 上门人数 |
| 11 | 社交新媒体咨询量 | int4(32,0) | ✓ | - | 社交新媒体咨询量 |
| 12 | 咨询量成本 | numeric(15,2) | ✓ | - | 咨询量成本 |
| 13 | 社交新媒体消耗 | numeric(15,2) | ✓ | - | 社交新媒体消耗 |
| 14 | 抖音有效条数 | int4(32,0) | ✓ | - | 抖音有效条数 |
| 15 | 抖音播放量 | int4(32,0) | ✓ | - | 抖音播放量 |
| 16 | 抖音点赞量 | int4(32,0) | ✓ | - | 抖音点赞量 |
| 17 | 抖音评论量 | int4(32,0) | ✓ | - | 抖音评论量 |
| 18 | 抖音分享量 | int4(32,0) | ✓ | - | 抖音分享量 |
| 19 | 抖音收藏量 | int4(32,0) | ✓ | - | 抖音收藏量 |
| 20 | 抖音咨询量 | int4(32,0) | ✓ | - | 抖音咨询量 |
| 21 | 抖音完播率 | numeric(10,2) | ✓ | - | 抖音完播率 |
| 22 | 抖音2s跳出率 | numeric(10,2) | ✓ | - | 抖音2s跳出率 |
| 23 | 抖音平均访问时长 | numeric(10,2) | ✓ | - | 抖音平均访问时长(秒) |
| 24 | 抖音5s完播率 | numeric(10,2) | ✓ | - | 抖音5s完播率 |
| 25 | 抖音平均播放占比 | numeric(10,2) | ✓ | - | 抖音平均播放占比 |
| 26 | 抖音点赞率 | numeric(10,2) | ✓ | - | 抖音点赞率 |
| 27 | 抖音评论率 | numeric(10,2) | ✓ | - | 抖音评论率 |
| 28 | 抖音分享率 | numeric(10,2) | ✓ | - | 抖音分享率 |
| 29 | 抖音收藏率 | numeric(10,2) | ✓ | - | 抖音收藏率 |
| 30 | 抖音不感兴趣率 | numeric(10,2) | ✓ | - | 抖音不感兴趣率 |
| 31 | 快手有效条数 | int4(32,0) | ✓ | - | 快手有效条数 |
| 32 | 快手喜爱分 | numeric(10,2) | ✓ | - | 快手喜爱分 |
| 33 | 快手画质清晰度 | numeric(10,2) | ✓ | - | 快手画质清晰度 |
| 34 | 快手标题质量 | numeric(10,2) | ✓ | - | 快手标题质量 |
| 35 | 快手咨询量 | int4(32,0) | ✓ | - | 快手咨询量 |
| 36 | 快手播放量 | int4(32,0) | ✓ | - | 快手播放量 |
| 37 | 快手平均播放时长 | numeric(10,2) | ✓ | - | 快手平均播放时长(秒) |
| 38 | 快手封面点击率 | numeric(10,2) | ✓ | - | 快手封面点击率 |
| 39 | 快手2s跳出率 | numeric(10,2) | ✓ | - | 快手2s跳出率 |
| 40 | 快手5s完播率 | numeric(10,2) | ✓ | - | 快手5s完播率 |
| 41 | 快手完播率 | numeric(10,2) | ✓ | - | 快手完播率 |
| 42 | 快手点赞量 | int4(32,0) | ✓ | - | 快手点赞量 |
| 43 | 快手评论量 | int4(32,0) | ✓ | - | 快手评论量 |
| 44 | 快手分享量 | int4(32,0) | ✓ | - | 快手分享量 |
| 45 | 快手收藏量 | int4(32,0) | ✓ | - | 快手收藏量 |
| 46 | 快手涨粉量 | int4(32,0) | ✓ | - | 快手涨粉量 |
| 47 | 备注 | text | ✓ | - | 备注 |

#### 索引

- idx_free_social_campus_date : (校区, 日期) [btree]

### 市场部免费推广社交新媒体明细登记表 {#market-市场部免费推广社交新媒体明细登记表}

**字段数**: 13 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部免费推广社交新... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 月份 | varchar(10) | ✗ | - | 月份，格式：YYYY-MM |
| 4 | 序号 | int4(32,0) | ✗ | - | 序号 |
| 5 | 日期 | date | ✗ | - | 发布日期 |
| 6 | 发布平台 | varchar(50) | ✓ | - | 发布平台 |
| 7 | 重点人群 | varchar(100) | ✓ | - | 重点人群 |
| 8 | 主题题目 | varchar(500) | ✓ | - | 主题/题目 |
| 9 | 剪辑短视频名称 | varchar(200) | ✓ | - | 剪辑短视频名称 |
| 10 | 秒 | int4(32,0) | ✓ | - | 视频时长(秒) |
| 11 | 备注链接 | text | ✓ | - | 备注链接 |
| 12 | 有效数 | int4(32,0) | ✓ | - | 有效数 |
| 13 | 备注 | text | ✓ | - | 备注 |

#### 索引

- idx_social_detail_campus_month : (校区, 月份) [btree]

### 市场部免费推广视频日度数据表 {#market-市场部免费推广视频日度数据表}

**字段数**: 24 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部免费推广视频日... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 日期 | date | ✗ | - | 数据日期 |
| 4 | 视频实际收入 | numeric(15,2) | ✓ | - | 视频实际收入 |
| 5 | 视频报名转化率 | numeric(10,2) | ✓ | - | 视频报名转化率 |
| 6 | 退费数 | int4(32,0) | ✓ | - | 退费数 |
| 7 | 净报名 | int4(32,0) | ✓ | - | 净报名 |
| 8 | 毛报总数 | int4(32,0) | ✓ | - | 毛报总数 |
| 9 | 订座数 | int4(32,0) | ✓ | - | 订座数 |
| 10 | 上门人数 | int4(32,0) | ✓ | - | 上门人数 |
| 11 | 视频咨询量 | int4(32,0) | ✓ | - | 视频咨询量 |
| 12 | 咨询量成本 | numeric(15,2) | ✓ | - | 咨询量成本 |
| 13 | 视频花费 | numeric(15,2) | ✓ | - | 视频花费 |
| 14 | 腾讯视频数 | int4(32,0) | ✓ | - | 腾讯视频数 |
| 15 | 腾讯播放量 | int4(32,0) | ✓ | - | 腾讯播放量 |
| 16 | 腾讯点赞量 | int4(32,0) | ✓ | - | 腾讯点赞量 |
| 17 | 腾讯评论量 | int4(32,0) | ✓ | - | 腾讯评论量 |
| 18 | 腾讯咨询量 | int4(32,0) | ✓ | - | 腾讯咨询量 |
| 19 | 优酷视频数 | int4(32,0) | ✓ | - | 优酷视频数 |
| 20 | 优酷播放量 | int4(32,0) | ✓ | - | 优酷播放量 |
| 21 | 优酷点赞量 | int4(32,0) | ✓ | - | 优酷点赞量 |
| 22 | 优酷评论量 | int4(32,0) | ✓ | - | 优酷评论量 |
| 23 | 优酷咨询量 | int4(32,0) | ✓ | - | 优酷咨询量 |
| 24 | 备注 | text | ✓ | - | 备注 |

#### 索引

- idx_free_video_campus_date : (校区, 日期) [btree]

### 市场部免费推广视频明细登记表 {#market-市场部免费推广视频明细登记表}

**字段数**: 13 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部免费推广视频明... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 月份 | varchar(10) | ✗ | - | 月份，格式：YYYY-MM |
| 4 | 序号 | int4(32,0) | ✗ | - | 序号 |
| 5 | 日期 | date | ✗ | - | 发布日期 |
| 6 | 发布平台 | varchar(50) | ✓ | - | 发布平台 |
| 7 | 重点人群 | varchar(100) | ✓ | - | 重点人群 |
| 8 | 视频主题标题 | varchar(500) | ✓ | - | 视频主题/标题 |
| 9 | 剪辑短长视频名称 | varchar(200) | ✓ | - | 剪辑短/长视频名称 |
| 10 | 秒 | int4(32,0) | ✓ | - | 视频时长(秒) |
| 11 | 备注链接 | text | ✓ | - | 备注链接 |
| 12 | 有效数 | int4(32,0) | ✓ | - | 有效数 |
| 13 | 备注 | text | ✓ | - | 备注 |

#### 索引

- idx_video_detail_campus_month : (校区, 月份) [btree]

### 市场部免费推广问答日度数据表 {#market-市场部免费推广问答日度数据表}

**字段数**: 26 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部免费推广问答日... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 日期 | date | ✗ | - | 数据日期 |
| 4 | 问答实际收入 | numeric(15,2) | ✓ | - | 问答实际收入 |
| 5 | 问答报名转化率 | numeric(10,2) | ✓ | - | 问答报名转化率 |
| 6 | 退费数 | int4(32,0) | ✓ | - | 退费数 |
| 7 | 净报名 | int4(32,0) | ✓ | - | 净报名 |
| 8 | 毛报总数 | int4(32,0) | ✓ | - | 毛报总数 |
| 9 | 订座数 | int4(32,0) | ✓ | - | 订座数 |
| 10 | 上门人数 | int4(32,0) | ✓ | - | 上门人数 |
| 11 | 问答咨询量 | int4(32,0) | ✓ | - | 问答咨询量 |
| 12 | 咨询量成本 | numeric(15,2) | ✓ | - | 咨询量成本 |
| 13 | 问答花费 | numeric(15,2) | ✓ | - | 问答花费 |
| 14 | 百度知道有效条数 | int4(32,0) | ✓ | - | 百度知道有效条数 |
| 15 | 百度知道浏览量 | int4(32,0) | ✓ | - | 百度知道浏览量 |
| 16 | 百度知道点赞数 | int4(32,0) | ✓ | - | 百度知道点赞数 |
| 17 | 百度知道有效数 | int4(32,0) | ✓ | - | 百度知道有效数 |
| 18 | 百度知道有效率 | numeric(10,2) | ✓ | - | 百度知道有效率 |
| 19 | 百度知道咨询量 | int4(32,0) | ✓ | - | 百度知道咨询量 |
| 20 | 知乎有效条数 | int4(32,0) | ✓ | - | 知乎有效条数 |
| 21 | 知乎浏览量 | int4(32,0) | ✓ | - | 知乎浏览量 |
| 22 | 知乎点赞数 | int4(32,0) | ✓ | - | 知乎点赞数 |
| 23 | 知乎有效数 | int4(32,0) | ✓ | - | 知乎有效数 |
| 24 | 知乎有效率 | numeric(10,2) | ✓ | - | 知乎有效率 |
| 25 | 知乎咨询量 | int4(32,0) | ✓ | - | 知乎咨询量 |
| 26 | 备注 | text | ✓ | - | 备注 |

#### 索引

- idx_free_qa_campus_date : (校区, 日期) [btree]

### 市场部免费推广问答明细登记表 {#market-市场部免费推广问答明细登记表}

**字段数**: 11 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部免费推广问答明... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 月份 | varchar(10) | ✗ | - | 月份，格式：YYYY-MM |
| 4 | 序号 | int4(32,0) | ✗ | - | 序号 |
| 5 | 日期 | date | ✗ | - | 发布日期 |
| 6 | 发布平台 | varchar(50) | ✓ | - | 发布平台 |
| 7 | 重点人群 | varchar(100) | ✓ | - | 重点人群 |
| 8 | 主题提问语 | varchar(500) | ✓ | - | 主题/提问语 |
| 9 | 问答链接 | text | ✓ | - | 问答链接 |
| 10 | 有效数 | int4(32,0) | ✓ | - | 有效数 |
| 11 | 备注 | text | ✓ | - | 备注 |

#### 索引

- idx_qa_detail_campus_month : (校区, 月份) [btree]

### 市场部剪辑周度汇报表 {#market-市场部剪辑周度汇报表}

**字段数**: 27 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部剪辑周度汇报表... | - |
| 2 | year | int4(32,0) | ✗ | - | 年份 |
| 3 | month | int4(32,0) | ✗ | - | 月份 |
| 4 | week | int4(32,0) | ✗ | - | 周序号 |
| 5 | row_type | varchar(20) | ✗ | - | 行类型: month-summary月合计/summary周汇总/campus校区 |
| 6 | week_label | varchar(20) | ✓ | - | 周标签，如: 第1周 |
| 7 | week_date_range | varchar(50) | ✓ | - | 周日期范围，如: 1月1日-1月7日 |
| 8 | campus | varchar(50) | ✓ | - | 校区名称，合计行则为"合计" |
| 9 | audience_type_count | float8(53) | ✓ | - | 人群类别数量(支持小数) |
| 10 | planned_articles | int4(32,0) | ✓ | - | 计划文案数 |
| 11 | actual_articles | int4(32,0) | ✓ | - | 实际文案数 |
| 12 | planned_edit_demand | int4(32,0) | ✓ | - | 计划拍摄次数 |
| 13 | completed_edit_demand | int4(32,0) | ✓ | - | 截止昨日应完成拍摄次数 |
| 14 | actual_shoot_videos | int4(32,0) | ✓ | - | 实际拍摄次数 |
| 15 | shoot_edit_completion_rate | varchar(20) | ✓ | - | 拍摄完成率 |
| 16 | shoot_completion_progress | varchar(20) | ✓ | - | 拍摄完成进度 |
| 17 | monthly_edit_plans | int4(32,0) | ✓ | - | 本月计划剪辑数 |
| 18 | completed_early_plans | int4(32,0) | ✓ | - | 截止昨日应完成剪辑次数 |
| 19 | actual_edited_videos | int4(32,0) | ✓ | - | 实际完成剪辑数 |
| 20 | edit_progress_rate | varchar(20) | ✓ | - | 剪辑完成进度 |
| 21 | released_video_count | int4(32,0) | ✓ | - | 发布视频数 |
| 22 | release_rate | varchar(20) | ✓ | - | 发布率 |
| 23 | audit_pass_video_count | int4(32,0) | ✓ | - | 审核通过数 |
| 24 | audit_pass_rate | varchar(20) | ✓ | - | 审核通过率 |
| 25 | group_activity | varchar(200) | ✓ | - | 集团活动 |
| 26 | created_at | timestamp | ✗ | now() | - |
| 27 | updated_at | timestamp | ✗ | now() | - |

#### 索引

- idx_剪辑周度_年月周 : (year, month, week) [btree]

### 市场部剪辑月度汇报表 {#market-市场部剪辑月度汇报表}

**字段数**: 23 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部剪辑月度汇报表... | - |
| 2 | year | int4(32,0) | ✗ | - | 年份 |
| 3 | month | int4(32,0) | ✗ | - | 月份 |
| 4 | row_type | varchar(20) | ✗ | - | 行类型: summary合计/data校区 |
| 5 | period | varchar(20) | ✗ | - | period标识: all-year 或 1-12 |
| 6 | period_label | varchar(20) | ✓ | - | period名称: 全年度 或 1月 |
| 7 | campus | varchar(50) | ✓ | - | 校区名称，合计行则为"合计" |
| 8 | audience_type_count | varchar(100) | ✓ | - | 人群类别(文本输入) |
| 9 | planned_articles | int4(32,0) | ✓ | - | 计划文案数 |
| 10 | actual_articles | int4(32,0) | ✓ | - | 实际文案数 |
| 11 | planned_edit_demand | int4(32,0) | ✓ | - | 计划拍摄次数 |
| 12 | completed_edit_demand | int4(32,0) | ✓ | - | 截止昨日应完成拍摄次数 |
| 13 | actual_shoot_videos | int4(32,0) | ✓ | - | 实际拍摄次数 |
| 14 | shoot_completion_progress | varchar(20) | ✓ | - | 拍摄完成进度 |
| 15 | monthly_edit_plans | int4(32,0) | ✓ | - | 本月计划剪辑数 |
| 16 | completed_early_plans | int4(32,0) | ✓ | - | 截止昨日应完成剪辑次数 |
| 17 | actual_edited_videos | int4(32,0) | ✓ | - | 实际完成剪辑数 |
| 18 | edit_progress_rate | varchar(20) | ✓ | - | 剪辑完成进度 |
| 19 | audit_pass_video_count | int4(32,0) | ✓ | - | 审核通过数 |
| 20 | audit_pass_rate | varchar(20) | ✓ | - | 审核通过率 |
| 21 | group_activity | text | ✓ | - | 集团活动 |
| 22 | created_at | timestamp | ✓ | now() | 创建时间 |
| 23 | updated_at | timestamp | ✓ | now() | 更新时间 |

#### 索引

- idx_剪辑月度_年月 : (year, month) [btree]

### 市场部功能分析员工表 {#market-市场部功能分析员工表}

**字段数**: 9 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部功能分析员工表... | - |
| 2 | year | varchar(10) | ✗ | - | 年份 |
| 3 | category | varchar(50) | ✗ | - | 类别：中层/网推/网聊/AI研发 |
| 4 | employee_key | varchar(100) | ✗ | - | 员工唯一标识 |
| 5 | employee_name | varchar(100) | ✗ | - | 员工姓名 |
| 6 | position | varchar(100) | ✗ | - | 职位（中层专用） |
| 7 | sort_order | int4(32,0) | ✗ | - | 排序顺序 |
| 8 | created_at | timestamp | ✗ | now() | - |
| 9 | updated_at | timestamp | ✗ | now() | - |

#### 索引

- idx_功能分析员工_年份 : (year) [btree]
- idx_功能分析员工_类别 : (category) [btree]

### 市场部口碑日度数据表 {#market-市场部口碑日度数据表}

**字段数**: 12 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部口碑日度数据表... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 日期 | date | ✗ | - | 日期（年月日） |
| 4 | 合作伙伴实际收入 | int4(32,0) | ✗ | - | - |
| 5 | 退费数 | int4(32,0) | ✗ | - | - |
| 6 | 净报名 | int4(32,0) | ✗ | - | - |
| 7 | 毛报总数 | int4(32,0) | ✗ | - | - |
| 8 | 订单数 | int4(32,0) | ✗ | - | - |
| 9 | 上门人数 | int4(32,0) | ✗ | - | - |
| 10 | 实际口碑咨询量 | int4(32,0) | ✗ | - | - |
| 11 | 创建时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |
| 12 | 更新时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |

#### 唯一约束

- uq_市场部口碑日度数据表_校区_日期: ({, 校, 区, ,, 日, 期, })

#### 索引

- idx_市场部口碑日度数据表_日期 : (日期) [btree]
- idx_市场部口碑日度数据表_校区 : (校区) [btree]
- idx_市场部口碑日度数据表_校区_日期 : (校区, 日期) [btree]
- uq_市场部口碑日度数据表_校区_日期 [唯一]: (校区, 日期) [btree]

### 市场部口碑月度计划表 {#market-市场部口碑月度计划表}

**字段数**: 10 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部口碑月度计划表... | 主键ID |
| 2 | year | varchar(4) | ✗ | - | 年份，格式YYYY |
| 3 | month | int4(32,0) | ✗ | - | 月份，1-12 |
| 4 | campus | varchar(50) | ✗ | - | 校区名称 |
| 5 | plan_income | numeric(14,2) | ✓ | - | 计划收入 |
| 6 | plan_enrollment | int4(32,0) | ✓ | - | 计划报名 |
| 7 | plan_consult_volume | int4(32,0) | ✓ | - | 计划咨询量 |
| 8 | plan_cost | numeric(14,2) | ✓ | - | 计划消费 |
| 9 | created_at | timestamp | ✓ | - | 创建时间 |
| 10 | updated_at | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_reputation_plan_year_month_campus: ({, y, e, a, r, ,, m, o, n, t, h, ,, c, a, m, p, u, s, })

#### 索引

- idx_reputation_plan_campus : (campus) [btree]
- idx_reputation_plan_year : (year) [btree]
- uq_reputation_plan_year_month_campus [唯一]: (year, month, campus) [btree]

### 市场部各校新媒体账号舆情登记表 {#market-市场部各校新媒体账号舆情登记表}

**字段数**: 11 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部各校新媒体账号... | - |
| 2 | campus_name | varchar(100) | ✗ | - | - |
| 3 | inchargeInside | varchar(100) | ✗ | - | - |
| 4 | inchargeOutside | varchar(100) | ✗ | - | - |
| 5 | platform | varchar(100) | ✗ | - | - |
| 6 | accountId | varchar(100) | ✗ | - | - |
| 7 | nickname | varchar(200) | ✗ | - | - |
| 8 | avatar | text | ✗ | - | - |
| 9 | remark | text | ✗ | - | - |
| 10 | created_at | timestamp | ✗ | now() | - |
| 11 | updated_at | timestamp | ✗ | now() | - |

#### 索引

- idx_市场部新媒体账号舆情_校区 : (campus_name) [btree]

### 市场部合作方联系信息 {#market-市场部合作方联系信息}

**字段数**: 16 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部合作方联系信息... | - |
| 2 | campus | varchar(100) | ✗ | - | - |
| 3 | partner_name | varchar(200) | ✗ | - | - |
| 4 | official_website | varchar(300) | ✗ | - | - |
| 5 | partner_address | varchar(500) | ✗ | - | - |
| 6 | landline | varchar(50) | ✗ | - | - |
| 7 | contact_person | varchar(100) | ✗ | - | - |
| 8 | phone | varchar(50) | ✗ | - | - |
| 9 | wechat | varchar(100) | ✗ | - | - |
| 10 | contract_signer | varchar(100) | ✗ | - | - |
| 11 | contract_sign_date | varchar(10) | ✗ | - | - |
| 12 | contract_expire_date | varchar(10) | ✗ | - | - |
| 13 | negotiation_key_points | text | ✗ | - | - |
| 14 | notes | text | ✗ | - | - |
| 15 | created_at | timestamp | ✗ | now() | - |
| 16 | updated_at | timestamp | ✗ | now() | - |

#### 索引

- idx_市场部合作方联系信息_campus : (campus) [btree]
- ix_market_市场部合作方联系信息_campus : (campus) [btree]

### 市场部员工访谈记录表 {#market-市场部员工访谈记录表}

**字段数**: 30 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部员工访谈记录表... | - |
| 2 | year | int4(32,0) | ✗ | - | - |
| 3 | interview_date | varchar(10) | ✓ | - | - |
| 4 | interviewee | varchar(100) | ✗ | - | - |
| 5 | jan_interviewer | varchar(100) | ✗ | - | - |
| 6 | jan_content | text | ✗ | - | - |
| 7 | feb_interviewer | varchar(100) | ✗ | - | - |
| 8 | feb_content | text | ✗ | - | - |
| 9 | mar_interviewer | varchar(100) | ✗ | - | - |
| 10 | mar_content | text | ✗ | - | - |
| 11 | apr_interviewer | varchar(100) | ✗ | - | - |
| 12 | apr_content | text | ✗ | - | - |
| 13 | may_interviewer | varchar(100) | ✗ | - | - |
| 14 | may_content | text | ✗ | - | - |
| 15 | jun_interviewer | varchar(100) | ✗ | - | - |
| 16 | jun_content | text | ✗ | - | - |
| 17 | jul_interviewer | varchar(100) | ✗ | - | - |
| 18 | jul_content | text | ✗ | - | - |
| 19 | aug_interviewer | varchar(100) | ✗ | - | - |
| 20 | aug_content | text | ✗ | - | - |
| 21 | sep_interviewer | varchar(100) | ✗ | - | - |
| 22 | sep_content | text | ✗ | - | - |
| 23 | oct_interviewer | varchar(100) | ✗ | - | - |
| 24 | oct_content | text | ✗ | - | - |
| 25 | nov_interviewer | varchar(100) | ✗ | - | - |
| 26 | nov_content | text | ✗ | - | - |
| 27 | dec_interviewer | varchar(100) | ✗ | - | - |
| 28 | dec_content | text | ✗ | - | - |
| 29 | created_at | timestamp | ✗ | now() | - |
| 30 | updated_at | timestamp | ✗ | now() | - |

#### 索引

- idx_市场部员工访谈记录表_year : (year) [btree]
- ix_market_市场部员工访谈记录表_year : (year) [btree]

### 市场部培训周度表 {#market-市场部培训周度表}

**字段数**: 15 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部培训周度表_i... | - |
| 2 | year_month | varchar(7) | ✗ | - | 年月，格式 YYYY-MM |
| 3 | row_index | int4(32,0) | ✗ | - | 序号 |
| 4 | position | varchar(50) | ✗ | - | 岗位 |
| 5 | training_time | varchar(10) | ✗ | - | 培训时间，格式 YYYY-MM-DD |
| 6 | training_project | varchar(100) | ✗ | - | 培训项目 |
| 7 | main_content | text | ✗ | - | 主要内容 |
| 8 | training_method | varchar(50) | ✗ | - | 培训方式 |
| 9 | organizer | varchar(100) | ✗ | - | 组织负责人 |
| 10 | trainee_count | int4(32,0) | ✗ | - | 培训人次 |
| 11 | qualified_count | int4(32,0) | ✗ | - | 合格人数 |
| 12 | pass_rate | float8(53) | ✗ | - | 考试合格率(%) |
| 13 | avg_score | float8(53) | ✗ | - | 平均成绩 |
| 14 | created_at | timestamp | ✗ | now() | - |
| 15 | updated_at | timestamp | ✗ | now() | - |

#### 索引

- idx_市场部培训周度表_position : (position) [btree]
- idx_市场部培训周度表_year_month : (year_month) [btree]
- ix_market_市场部培训周度表_year_month : (year_month) [btree]

### 市场部培训月度表 {#market-市场部培训月度表}

**字段数**: 7 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部培训月度表_i... | - |
| 2 | year | varchar(4) | ✗ | - | 年份，格式 YYYY |
| 3 | month | int4(32,0) | ✗ | - | 月份，1-12，0表示汇总行 |
| 4 | position | varchar(50) | ✗ | - | 岗位 |
| 5 | remarks | text | ✗ | - | 备注 |
| 6 | created_at | timestamp | ✗ | now() | - |
| 7 | updated_at | timestamp | ✗ | now() | - |

#### 索引

- idx_市场部培训月度表_year_month_position [唯一]: (year, month, position) [btree]
- ix_market_市场部培训月度表_position : (position) [btree]
- ix_market_市场部培训月度表_year : (year) [btree]

### 市场部培训汇总表 {#market-市场部培训汇总表}

**字段数**: 6 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部培训汇总表_i... | - |
| 2 | year | varchar(4) | ✗ | - | 年份，格式 YYYY |
| 3 | position | varchar(50) | ✗ | - | 岗位，空字符串表示合计行 |
| 4 | remarks | text | ✗ | - | 备注 |
| 5 | created_at | timestamp | ✗ | now() | - |
| 6 | updated_at | timestamp | ✗ | now() | - |

#### 索引

- idx_市场部培训汇总表_year_position [唯一]: (year, position) [btree]
- ix_market_市场部培训汇总表_position : (position) [btree]
- ix_market_市场部培训汇总表_year : (year) [btree]

### 市场部小红书日度数据表 {#market-市场部小红书日度数据表}

**字段数**: 18 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部小红书日度数据... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 日期 | date | ✗ | - | 日期（年月日） |
| 4 | 小红书实际收入 | numeric(10,2) | ✗ | - | 小红书实际收入 |
| 5 | 退费数 | int4(32,0) | ✗ | - | 退费数 |
| 6 | 净报名 | int4(32,0) | ✗ | - | 净报名 |
| 7 | 毛报总数 | int4(32,0) | ✗ | - | 毛报总数 |
| 8 | 订座数 | int4(32,0) | ✗ | - | 订座数 |
| 9 | 上门人数 | int4(32,0) | ✗ | - | 上门人数 |
| 10 | 小红书总量 | int4(32,0) | ✗ | - | 小红书总量 |
| 11 | 小红书消费 | numeric(10,2) | ✗ | - | 小红书消费 |
| 12 | 展现量 | int4(32,0) | ✗ | - | 展现量 |
| 13 | 点击量 | int4(32,0) | ✗ | - | 点击量 |
| 14 | 表单 | int4(32,0) | ✗ | - | 表单 |
| 15 | 私信留资数 | int4(32,0) | ✗ | - | 私信留资数 |
| 16 | 有效咨询量 | int4(32,0) | ✗ | - | 有效咨询量 |
| 17 | 创建时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |
| 18 | 更新时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |

#### 唯一约束

- uq_市场部小红书日度数据表_校区_日期: ({, 校, 区, ,, 日, 期, })

#### 索引

- idx_市场部小红书日度数据表_日期 : (日期) [btree]
- idx_市场部小红书日度数据表_校区 : (校区) [btree]
- idx_市场部小红书日度数据表_校区_日期 : (校区, 日期) [btree]
- uq_市场部小红书日度数据表_校区_日期 [唯一]: (校区, 日期) [btree]

### 市场部微信视频号日度数据表 {#market-市场部微信视频号日度数据表}

**字段数**: 18 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部微信视频号日度... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 日期 | date | ✗ | - | 日期（年月日） |
| 4 | 微信视频号实际收入 | numeric(10,2) | ✗ | - | 微信视频号实际收入 |
| 5 | 退费数 | int4(32,0) | ✗ | - | 退费数 |
| 6 | 净报名 | int4(32,0) | ✗ | - | 净报名 |
| 7 | 毛报总数 | int4(32,0) | ✗ | - | 毛报总数 |
| 8 | 订座数 | int4(32,0) | ✗ | - | 订座数 |
| 9 | 上门人数 | int4(32,0) | ✗ | - | 上门人数 |
| 10 | 微信视频号总量 | int4(32,0) | ✗ | - | 微信视频号总量 |
| 11 | 微信视频号消费 | numeric(10,2) | ✗ | - | 微信视频号消费 |
| 12 | 曝光次数 | int4(32,0) | ✗ | - | 曝光次数 |
| 13 | 点击次数 | int4(32,0) | ✗ | - | 点击次数 |
| 14 | 目标转化量 | int4(32,0) | ✗ | - | 目标转化量 |
| 15 | 表单 | int4(32,0) | ✗ | - | 表单 |
| 16 | 有效咨询量 | int4(32,0) | ✗ | - | 有效咨询量 |
| 17 | 创建时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |
| 18 | 更新时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |

#### 唯一约束

- uq_市场部微信视频号日度数据表_校区_日期: ({, 校, 区, ,, 日, 期, })

#### 索引

- idx_市场部微信视频号日度数据表_日期 : (日期) [btree]
- idx_市场部微信视频号日度数据表_校区 : (校区) [btree]
- idx_市场部微信视频号日度数据表_校区_日期 : (校区, 日期) [btree]
- uq_市场部微信视频号日度数据表_校区_日期 [唯一]: (校区, 日期) [btree]

### 市场部快手日度数据表 {#market-市场部快手日度数据表}

**字段数**: 21 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部快手日度数据表... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 日期 | date | ✗ | - | 日期（年月日） |
| 4 | 快手实际收入 | numeric(10,2) | ✗ | - | 快手实际收入 |
| 5 | 退费数 | int4(32,0) | ✗ | - | 退费数 |
| 6 | 净报名 | int4(32,0) | ✗ | - | 净报名 |
| 7 | 毛报总数 | int4(32,0) | ✗ | - | 毛报总数 |
| 8 | 订座数 | int4(32,0) | ✗ | - | 订座数 |
| 9 | 上门人数 | int4(32,0) | ✗ | - | 上门人数 |
| 10 | 快手咨询量 | int4(32,0) | ✗ | - | 快手咨询量 |
| 11 | 快手花费 | numeric(10,2) | ✗ | - | 快手花费 |
| 12 | 封面曝光数 | int4(32,0) | ✗ | - | 封面曝光数 |
| 13 | 封面点击数 | int4(32,0) | ✗ | - | 封面点击数 |
| 14 | 素材曝光数 | int4(32,0) | ✗ | - | 素材曝光数 |
| 15 | 行为数 | int4(32,0) | ✗ | - | 行为数 |
| 16 | 素材点击率 | numeric(10,2) | ✗ | - | 素材点击率 |
| 17 | 转化数 | int4(32,0) | ✗ | - | 转化数 |
| 18 | 表单 | int4(32,0) | ✗ | - | 表单 |
| 19 | 有效咨询量 | int4(32,0) | ✗ | - | 有效咨询量 |
| 20 | 创建时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |
| 21 | 更新时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |

#### 唯一约束

- uq_市场部快手日度数据表_校区_日期: ({, 校, 区, ,, 日, 期, })

#### 索引

- idx_市场部快手日度数据表_日期 : (日期) [btree]
- idx_市场部快手日度数据表_校区 : (校区) [btree]
- idx_市场部快手日度数据表_校区_日期 : (校区, 日期) [btree]
- uq_市场部快手日度数据表_校区_日期 [唯一]: (校区, 日期) [btree]

### 市场部抖音日度数据表 {#market-市场部抖音日度数据表}

**字段数**: 23 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部抖音日度数据表... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 日期 | date | ✗ | - | 日期（年月日） |
| 4 | 抖音实际收入 | numeric(10,2) | ✗ | - | 抖音实际收入 |
| 5 | 退费数 | int4(32,0) | ✗ | - | 退费数 |
| 6 | 净报名 | int4(32,0) | ✗ | - | 净报名 |
| 7 | 毛报总数 | int4(32,0) | ✗ | - | 毛报总数 |
| 8 | 订座数 | int4(32,0) | ✗ | - | 订座数 |
| 9 | 上门人数 | int4(32,0) | ✗ | - | 上门人数 |
| 10 | 抖音咨询量 | int4(32,0) | ✗ | - | 抖音咨询量 |
| 11 | 抖音花费 | numeric(10,2) | ✗ | - | 抖音花费 |
| 12 | 展示次数 | int4(32,0) | ✗ | - | 展示次数 |
| 13 | 点击次数 | int4(32,0) | ✗ | - | 点击次数 |
| 14 | 转化数 | int4(32,0) | ✗ | - | 转化数 |
| 15 | 表单提交数 | int4(32,0) | ✗ | - | 表单提交数 |
| 16 | 私信咨询数 | int4(32,0) | ✗ | - | 私信咨询数 |
| 17 | 电话拨打数 | int4(32,0) | ✗ | - | 电话拨打数 |
| 18 | 在线咨询数 | int4(32,0) | ✗ | - | 在线咨询数 |
| 19 | 卡券领取数 | int4(32,0) | ✗ | - | 卡券领取数 |
| 20 | 智能电话数 | int4(32,0) | ✗ | - | 智能电话数 |
| 21 | 有效咨询量 | int4(32,0) | ✗ | - | 有效咨询量 |
| 22 | 创建时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |
| 23 | 更新时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |

#### 唯一约束

- uq_市场部抖音日度数据表_校区_日期: ({, 校, 区, ,, 日, 期, })

#### 索引

- idx_市场部抖音日度数据表_日期 : (日期) [btree]
- idx_市场部抖音日度数据表_校区 : (校区) [btree]
- idx_市场部抖音日度数据表_校区_日期 : (校区, 日期) [btree]
- uq_市场部抖音日度数据表_校区_日期 [唯一]: (校区, 日期) [btree]

### 市场部新媒体月度计划表 {#market-市场部新媒体月度计划表}

**字段数**: 11 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部新媒体月度计划... | 主键ID |
| 2 | year | varchar(4) | ✗ | - | 年份，格式YYYY |
| 3 | month | int4(32,0) | ✗ | - | 月份，1-12 |
| 4 | campus | varchar(50) | ✗ | - | 校区名称 |
| 5 | platform | varchar(50) | ✗ | - | 平台名称，如抖音、快手、B站等 |
| 6 | plan_income | numeric(14,2) | ✓ | - | 计划收入 |
| 7 | plan_enrollment | int4(32,0) | ✓ | - | 计划报名 |
| 8 | plan_consult_volume | int4(32,0) | ✓ | - | 计划咨询量 |
| 9 | plan_cost | numeric(14,2) | ✓ | - | 计划消费 |
| 10 | created_at | timestamp | ✓ | - | 创建时间 |
| 11 | updated_at | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_newmedia_plan_year_month_campus_platform: ({, y, e, a, r, ,, m, o, n, t, h, ,, c, a, m, p, u, s, ,, p, l, a, t, f, o, r, m, })

#### 索引

- idx_newmedia_plan_campus : (campus) [btree]
- idx_newmedia_plan_platform : (platform) [btree]
- idx_newmedia_plan_year : (year) [btree]
- uq_newmedia_plan_year_month_campus_platform [唯一]: (year, month, campus, platform) [btree]

### 市场部月度SEM推广分解表 {#market-市场部月度SEM推广分解表}

**字段数**: 36 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部月度SEM推广... | - |
| 2 | year | int4(32,0) | ✗ | - | 年份 |
| 3 | month | int4(32,0) | ✗ | - | 月份 |
| 4 | campus | varchar(50) | ✗ | - | 校区名称 |
| 5 | baidu_plan_consult | int4(32,0) | ✓ | - | 百度计划咨询量 |
| 6 | baidu_deadline_consult | int4(32,0) | ✓ | - | 百度截止30日应完成 |
| 7 | baidu_actual_consult | int4(32,0) | ✓ | - | 百度实际咨询量 |
| 8 | baidu_plan_cost | int4(32,0) | ✓ | - | 百度计划消费 |
| 9 | baidu_actual_cost | int4(32,0) | ✓ | - | 百度实际消费 |
| 10 | baidu_consult_cost | int4(32,0) | ✓ | - | 百度咨询成本 |
| 11 | so360_plan_consult | int4(32,0) | ✓ | - | 360计划咨询量 |
| 12 | so360_deadline_consult | int4(32,0) | ✓ | - | 360截止30日应完成 |
| 13 | so360_actual_consult | int4(32,0) | ✓ | - | 360实际咨询量 |
| 14 | so360_plan_cost | int4(32,0) | ✓ | - | 360计划消费 |
| 15 | so360_actual_cost | int4(32,0) | ✓ | - | 360实际消费 |
| 16 | so360_consult_cost | int4(32,0) | ✓ | - | 360咨询成本 |
| 17 | sogou_plan_consult | int4(32,0) | ✓ | - | 搜狗计划咨询量 |
| 18 | sogou_deadline_consult | int4(32,0) | ✓ | - | 搜狗截止30日应完成 |
| 19 | sogou_actual_consult | int4(32,0) | ✓ | - | 搜狗实际咨询量 |
| 20 | sogou_plan_cost | int4(32,0) | ✓ | - | 搜狗计划消费 |
| 21 | sogou_actual_cost | int4(32,0) | ✓ | - | 搜狗实际消费 |
| 22 | sogou_consult_cost | int4(32,0) | ✓ | - | 搜狗咨询成本 |
| 23 | shenma_plan_consult | int4(32,0) | ✓ | - | 神马计划咨询量 |
| 24 | shenma_deadline_consult | int4(32,0) | ✓ | - | 神马截止30日应完成 |
| 25 | shenma_actual_consult | int4(32,0) | ✓ | - | 神马实际咨询量 |
| 26 | shenma_plan_cost | int4(32,0) | ✓ | - | 神马计划消费 |
| 27 | shenma_actual_cost | int4(32,0) | ✓ | - | 神马实际消费 |
| 28 | shenma_consult_cost | int4(32,0) | ✓ | - | 神马咨询成本 |
| 29 | total_plan_consult | int4(32,0) | ✓ | - | 合计计划咨询量 |
| 30 | total_deadline_consult | int4(32,0) | ✓ | - | 合计截止30日应完成 |
| 31 | total_actual_consult | int4(32,0) | ✓ | - | 合计实际咨询量 |
| 32 | total_plan_cost | int4(32,0) | ✓ | - | 合计计划消费 |
| 33 | total_actual_cost | int4(32,0) | ✓ | - | 合计实际消费 |
| 34 | total_consult_cost | int4(32,0) | ✓ | - | 合计咨询成本 |
| 35 | created_at | timestamp | ✓ | now() | 创建时间 |
| 36 | updated_at | timestamp | ✓ | now() | 更新时间 |

#### 索引

- idx_月度SEM分解_年月校区 : (year, month, campus) [btree]

### 市场部月拍摄明细表 {#market-市场部月拍摄明细表}

**字段数**: 17 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部月拍摄明细表_... | 主键ID |
| 2 | year | int4(32,0) | ✗ | - | 年份 |
| 3 | month | int4(32,0) | ✗ | - | 月份 |
| 4 | sequence | int4(32,0) | ✗ | - | 序号 |
| 5 | shooting_date | varchar(50) | ✓ | - | 拍摄日期 |
| 6 | shooting_campus | varchar(100) | ✓ | - | 拍摄校区 |
| 7 | appearing_teacher | varchar(100) | ✓ | - | 出镜老师 |
| 8 | appearing_reward_standard | varchar(50) | ✓ | - | 出镜奖励标准 |
| 9 | appearing_reward_amount | int4(32,0) | ✓ | - | 出镜奖励金额 |
| 10 | assisting_teacher | varchar(100) | ✓ | - | 配合拍摄老师 |
| 11 | responsible_campus | varchar(100) | ✓ | - | 承担校区 |
| 12 | assisting_reward_standard | varchar(50) | ✓ | - | 陪同奖励标准 |
| 13 | assisting_reward_amount | int4(32,0) | ✓ | - | 陪同奖励金额 |
| 14 | total_reward_amount | int4(32,0) | ✓ | - | 出镜+陪同总金额 |
| 15 | remark | text | ✓ | - | 备注 |
| 16 | created_at | date | ✗ | CURRENT_DATE | 创建时间 |
| 17 | updated_at | date | ✗ | CURRENT_DATE | 更新时间 |

### 市场部网推功能分析表 {#market-市场部网推功能分析表}

**字段数**: 7 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部网推功能分析表... | - |
| 2 | year | varchar(10) | ✗ | - | 年份 |
| 3 | employee_key | varchar(100) | ✗ | - | 员工唯一标识 |
| 4 | row_id | int4(32,0) | ✗ | - | 评分项序号(1-18) |
| 5 | score | float8(53) | ✗ | - | 得分 |
| 6 | created_at | timestamp | ✗ | now() | - |
| 7 | updated_at | timestamp | ✗ | now() | - |

#### 索引

- idx_网推功能分析_员工 : (employee_key) [btree]
- idx_网推功能分析_年份 : (year) [btree]

### 市场部网络合作伙伴日度数据表 {#market-市场部网络合作伙伴日度数据表}

**字段数**: 14 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部网络合作伙伴日... | - |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 合作伙伴 | varchar(50) | ✗ | - | 合作伙伴名称 |
| 4 | 日期 | date | ✗ | - | 日期（年月日） |
| 5 | 合作伙伴实际收入 | numeric(10,2) | ✗ | - | 合作伙伴实际收入 |
| 6 | 退费数 | int4(32,0) | ✗ | - | 退费数 |
| 7 | 净报名 | int4(32,0) | ✗ | - | 净报名 |
| 8 | 毛报总数 | int4(32,0) | ✗ | - | 毛报总数 |
| 9 | 订单数 | int4(32,0) | ✗ | - | 订单数 |
| 10 | 上门人数 | int4(32,0) | ✗ | - | 上门人数 |
| 11 | 实际总咨询量 | int4(32,0) | ✗ | - | 实际总咨询量 |
| 12 | 合作伙伴消费 | numeric(10,2) | ✗ | - | 合作伙伴消费 |
| 13 | 创建时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |
| 14 | 更新时间 | timestamp | ✓ | CURRENT_TIMESTAMP | - |

#### 唯一约束

- uq_市场部网络合作伙伴日度数据表_校区_合作伙: ({, 校, 区, ,, 合, 作, 伙, 伴, ,, 日, 期, })

#### 索引

- idx_市场部网络合作伙伴日度数据表_合作伙伴 : (合作伙伴) [btree]
- idx_市场部网络合作伙伴日度数据表_日期 : (日期) [btree]
- idx_市场部网络合作伙伴日度数据表_校区 : (校区) [btree]
- idx_市场部网络合作伙伴日度数据表_校区_合作伙 : (校区, 合作伙伴, 日期) [btree]
- uq_市场部网络合作伙伴日度数据表_校区_合作伙 [唯一]: (校区, 合作伙伴, 日期) [btree]

### 市场部网络合作伙伴月度计划表 {#market-市场部网络合作伙伴月度计划表}

**字段数**: 11 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部网络合作伙伴月... | 主键ID |
| 2 | year | varchar(4) | ✗ | - | 年份，格式YYYY |
| 3 | month | int4(32,0) | ✗ | - | 月份，1-12 |
| 4 | campus | varchar(50) | ✗ | - | 校区名称 |
| 5 | partner | varchar(50) | ✗ | - | 合作伙伴名称，如知了好学、坦途网等 |
| 6 | plan_income | numeric(14,2) | ✓ | - | 计划收入 |
| 7 | plan_enrollment | int4(32,0) | ✓ | - | 计划报名 |
| 8 | plan_consult_volume | int4(32,0) | ✓ | - | 计划咨询量 |
| 9 | plan_cost | numeric(14,2) | ✓ | - | 计划消费 |
| 10 | created_at | timestamp | ✓ | - | 创建时间 |
| 11 | updated_at | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_network_partner_plan_year_month_campus_partner: ({, y, e, a, r, ,, m, o, n, t, h, ,, c, a, m, p, u, s, ,, p, a, r, t, n, e, r, })

#### 索引

- idx_network_partner_plan_campus : (campus) [btree]
- idx_network_partner_plan_partner : (partner) [btree]
- idx_network_partner_plan_year : (year) [btree]
- uq_network_partner_plan_year_month_campus_partner [唯一]: (year, month, campus, partner) [btree]

### 市场部网络计划表 {#market-市场部网络计划表}

**字段数**: 21 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部网络计划表_i... | 主键ID |
| 2 | year | varchar(4) | ✗ | - | 年份，格式YYYY |
| 3 | month | int4(32,0) | ✗ | - | 月份，0=总计，1-12=各月 |
| 4 | campus | varchar(50) | ✗ | - | 校区名称，空字符串表示总计划 |
| 5 | network_plan_income | numeric(14,2) | ✗ | - | 网络计划收入 |
| 6 | sem_plan_income | numeric(14,2) | ✗ | - | SEM计划收入 |
| 7 | newmedia_plan_income | numeric(14,2) | ✗ | - | 新媒体计划收入 |
| 8 | network_plan_signup | int4(32,0) | ✗ | - | 网络计划报名 |
| 9 | sem_plan_signup | int4(32,0) | ✗ | - | SEM计划报名 |
| 10 | newmedia_plan_signup | int4(32,0) | ✗ | - | 新媒体计划报名 |
| 11 | conversion_rate | numeric(6,4) | ✗ | - | 转化率指标 |
| 12 | network_plan_total | int4(32,0) | ✗ | - | 网络计划总量 |
| 13 | newmedia_plan_consult | int4(32,0) | ✗ | - | 新媒体计划咨询量 |
| 14 | sem_plan_consult | int4(32,0) | ✗ | - | SEM计划咨询量 |
| 15 | consult_cost | numeric(10,2) | ✗ | - | 咨询量成本 |
| 16 | network_plan_cost | numeric(14,2) | ✗ | - | 网络计划消费 |
| 17 | newmedia_plan_cost | numeric(14,2) | ✗ | - | 新媒体计划消费 |
| 18 | sem_plan_cost | numeric(14,2) | ✗ | - | SEM计划消费 |
| 19 | actual_enrollment_cost | numeric(10,2) | ✗ | - | 招生实际成本 |
| 20 | created_at | timestamp | ✓ | - | 创建时间 |
| 21 | updated_at | timestamp | ✓ | - | 更新时间 |

#### 唯一约束

- uq_market_network_plan_year_month_campus: ({, y, e, a, r, ,, m, o, n, t, h, ,, c, a, m, p, u, s, })

#### 索引

- idx_market_network_plan_campus : (campus) [btree]
- idx_market_network_plan_year : (year) [btree]
- uq_market_network_plan_year_month_campus [唯一]: (year, month, campus) [btree]

### 市场部网聊功能分析表 {#market-市场部网聊功能分析表}

**字段数**: 7 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部网聊功能分析表... | - |
| 2 | year | varchar(10) | ✗ | - | 年份 |
| 3 | employee_key | varchar(100) | ✗ | - | 员工唯一标识 |
| 4 | row_id | int4(32,0) | ✗ | - | 评分项序号(1-18) |
| 5 | score | float8(53) | ✗ | - | 得分 |
| 6 | created_at | timestamp | ✗ | now() | - |
| 7 | updated_at | timestamp | ✗ | now() | - |

#### 索引

- idx_网聊功能分析_员工 : (employee_key) [btree]
- idx_网聊功能分析_年份 : (year) [btree]

### 市场部视频制作明细表 {#market-市场部视频制作明细表}

**字段数**: 14 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."市场部视频制作明细表... | - |
| 2 | year | int4(32,0) | ✗ | - | 年份 |
| 3 | month | int4(32,0) | ✗ | - | 月份 |
| 4 | sequence | int4(32,0) | ✓ | - | 序号 |
| 5 | copywriting_date | varchar(50) | ✓ | - | 文案日期 |
| 6 | theme | varchar(200) | ✓ | - | 主题 |
| 7 | target_audience | varchar(50) | ✓ | - | 针对人群 |
| 8 | campus | varchar(50) | ✓ | - | 校区 |
| 9 | actual_shooting_date | varchar(200) | ✓ | - | 实际拍摄日期 |
| 10 | video_name | varchar(200) | ✓ | - | 短视频名称 |
| 11 | duration | int4(32,0) | ✓ | - | 时长(秒) |
| 12 | remark_link | text | ✓ | - | 备注链接 |
| 13 | created_at | timestamp | ✗ | now() | - |
| 14 | updated_at | timestamp | ✗ | now() | - |

#### 索引

- idx_视频制作_年月 : (year, month) [btree]

### 投放明细表 {#market-投放明细表}

**字段数**: 13 | **估计行数**: 0

**主键**: 明细ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 明细ID | int4(32,0) | ✗ | nextval('market."投放明细表_明细ID... | 明细ID |
| 2 | 日期 | date | ✗ | - | 日期(年月日) |
| 3 | 媒体来源 | varchar(10) | ✗ | - | 媒体来源 |
| 4 | 消费金额 | numeric(10,2) | ✗ | - | 消费金额(元) |
| 5 | 展现量 | int4(32,0) | ✗ | - | 展现量 |
| 6 | 点击量 | int4(32,0) | ✗ | - | 点击量 |
| 7 | IP | int4(32,0) | ✗ | - | IP |
| 8 | PV | int4(32,0) | ✗ | - | PV |
| 9 | 对话量 | int4(32,0) | ✗ | - | 对话量 |
| 10 | 有效对话 | int4(32,0) | ✗ | - | 有效对话 |
| 11 | 咨询量 | int4(32,0) | ✗ | - | 咨询量 |
| 12 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 13 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_媒体来源 : (媒体来源) [btree]
- idx_日期 : (日期) [btree]

### 新媒体平台计划表 {#market-新媒体平台计划表}

**字段数**: 11 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."新媒体平台计划表_i... | 主键ID |
| 2 | 校区 | varchar(50) | ✗ | - | 校区名称 |
| 3 | 平台类型 | varchar(20) | ✗ | - | 平台类型：抖音、快手、小红书、视频号、B站 |
| 4 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 5 | 月份 | int4(32,0) | ✗ | - | 月份（1-12） |
| 6 | 计划消费 | numeric(12,2) | ✗ | - | 计划消费金额（元） |
| 7 | 计划收入 | numeric(12,2) | ✗ | - | 计划收入金额（元） |
| 8 | 创建时间 | timestamp | ✓ | CURRENT_TIMESTAMP | 创建时间 |
| 9 | 更新时间 | timestamp | ✓ | CURRENT_TIMESTAMP | 更新时间 |
| 10 | 创建人 | varchar(50) | ✓ | - | 创建人 |
| 11 | 更新人 | varchar(50) | ✓ | - | 更新人 |

#### 唯一约束

- uq_新媒体平台计划_校区_平台_年月: ({, 校, 区, ,, 平, 台, 类, 型, ,, 年, 份, ,, 月, 份, })

#### 索引

- idx_新媒体平台计划_平台类型 : (平台类型) [btree]
- idx_新媒体平台计划_年份月份 : (年份, 月份) [btree]
- idx_新媒体平台计划_校区 : (校区) [btree]
- idx_新媒体平台计划_校区_平台_年月 : (校区, 平台类型, 年份, 月份) [btree]
- uq_新媒体平台计划_校区_平台_年月 [唯一]: (校区, 平台类型, 年份, 月份) [btree]

### 晋美投放明细表 {#market-晋美投放明细表}

**字段数**: 13 | **估计行数**: 0

**主键**: 明细ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 明细ID | int4(32,0) | ✗ | nextval('market."晋美投放明细表_明细... | 明细ID |
| 2 | 日期 | date | ✗ | - | 日期(年月日) |
| 3 | 媒体来源 | varchar(10) | ✗ | - | 媒体来源 |
| 4 | 消费金额 | numeric(10,2) | ✗ | - | 消费金额(元) |
| 5 | 展现量 | int4(32,0) | ✗ | - | 展现量 |
| 6 | 点击量 | int4(32,0) | ✗ | - | 点击量 |
| 7 | IP | int4(32,0) | ✗ | - | IP |
| 8 | PV | int4(32,0) | ✗ | - | PV |
| 9 | 对话量 | int4(32,0) | ✗ | - | 对话量 |
| 10 | 有效对话 | int4(32,0) | ✗ | - | 有效对话 |
| 11 | 咨询量 | int4(32,0) | ✗ | - | 咨询量 |
| 12 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 13 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_晋美投放明细表_媒体来源 : (媒体来源) [btree]
- idx_晋美投放明细表_日期 : (日期) [btree]

### 校区核心年度数据表 {#market-校区核心年度数据表}

**字段数**: 26 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."校区核心年度数据表_... | - |
| 2 | year | int4(32,0) | ✗ | - | 年份 |
| 3 | month | int4(32,0) | ✗ | - | 月份(1-12) |
| 4 | campus | varchar(50) | ✗ | - | 校区名称 |
| 5 | plan_income | numeric(12,2) | ✓ | - | 网络中心计划收入 |
| 6 | actual_income | numeric(12,2) | ✓ | - | 网络中心实际收入 |
| 7 | investment_ratio | varchar(20) | ✓ | - | 投产比 |
| 8 | enrollment_conversion_rate | varchar(20) | ✓ | - | 报名转化率 |
| 9 | refund_count | int4(32,0) | ✓ | - | 退费数 |
| 10 | refund_rate | varchar(20) | ✓ | - | 退费率 |
| 11 | plan_enrollment | int4(32,0) | ✓ | - | 网络中心计划报名 |
| 12 | gross_enrollment | int4(32,0) | ✓ | - | 毛报总数 |
| 13 | net_enrollment | int4(32,0) | ✓ | - | 净报名 |
| 14 | order_count | int4(32,0) | ✓ | - | 订座数 |
| 15 | enrollment_progress | varchar(20) | ✓ | - | 报名进度 |
| 16 | net_cost | numeric(12,2) | ✓ | - | 净成本 |
| 17 | visit_count | int4(32,0) | ✓ | - | 上门人数 |
| 18 | visit_rate | varchar(20) | ✓ | - | 上门率 |
| 19 | plan_consult_volume | int4(32,0) | ✓ | - | 网络中心计划咨询量 |
| 20 | actual_consult_volume | int4(32,0) | ✓ | - | 实际总量 |
| 21 | consult_completion_progress | varchar(20) | ✓ | - | 咨询量完成进度 |
| 22 | consult_cost | numeric(12,2) | ✓ | - | 咨询量成本 |
| 23 | plan_cost | numeric(12,2) | ✓ | - | 网络中心计划消费 |
| 24 | actual_cost | numeric(12,2) | ✓ | - | 实际消费 |
| 25 | created_at | timestamp | ✓ | now() | 创建时间 |
| 26 | updated_at | timestamp | ✓ | now() | 更新时间 |

#### 索引

- idx_核心年度_年月校区 : (year, month, campus) [btree]

### 桂美投放明细表 {#market-桂美投放明细表}

**字段数**: 13 | **估计行数**: 0

**主键**: 明细ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 明细ID | int4(32,0) | ✗ | nextval('market."桂美投放明细表_明细... | 明细ID |
| 2 | 日期 | date | ✗ | - | 日期(年月日) |
| 3 | 媒体来源 | varchar(10) | ✗ | - | 媒体来源 |
| 4 | 消费金额 | numeric(10,2) | ✗ | - | 消费金额(元) |
| 5 | 展现量 | int4(32,0) | ✗ | - | 展现量 |
| 6 | 点击量 | int4(32,0) | ✗ | - | 点击量 |
| 7 | IP | int4(32,0) | ✗ | - | IP |
| 8 | PV | int4(32,0) | ✗ | - | PV |
| 9 | 对话量 | int4(32,0) | ✗ | - | 对话量 |
| 10 | 有效对话 | int4(32,0) | ✗ | - | 有效对话 |
| 11 | 咨询量 | int4(32,0) | ✗ | - | 咨询量 |
| 12 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 13 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_桂美投放明细表_媒体来源 : (媒体来源) [btree]
- idx_桂美投放明细表_日期 : (日期) [btree]

### 盛邦投放明细表 {#market-盛邦投放明细表}

**字段数**: 13 | **估计行数**: 0

**主键**: 明细ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 明细ID | int4(32,0) | ✗ | nextval('market."盛邦投放明细表_明细... | 明细ID |
| 2 | 日期 | date | ✗ | - | 日期(年月日) |
| 3 | 媒体来源 | varchar(10) | ✗ | - | 媒体来源 |
| 4 | 消费金额 | numeric(10,2) | ✗ | - | 消费金额(元) |
| 5 | 展现量 | int4(32,0) | ✗ | - | 展现量 |
| 6 | 点击量 | int4(32,0) | ✗ | - | 点击量 |
| 7 | IP | int4(32,0) | ✗ | - | IP |
| 8 | PV | int4(32,0) | ✗ | - | PV |
| 9 | 对话量 | int4(32,0) | ✗ | - | 对话量 |
| 10 | 有效对话 | int4(32,0) | ✗ | - | 有效对话 |
| 11 | 咨询量 | int4(32,0) | ✗ | - | 咨询量 |
| 12 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 13 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_盛邦投放明细表_媒体来源 : (媒体来源) [btree]
- idx_盛邦投放明细表_日期 : (日期) [btree]

### 石美投放明细表 {#market-石美投放明细表}

**字段数**: 13 | **估计行数**: 0

**主键**: 明细ID


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | 明细ID | int4(32,0) | ✗ | nextval('market."石美投放明细表_明细... | 明细ID |
| 2 | 日期 | date | ✗ | - | 日期(年月日) |
| 3 | 媒体来源 | varchar(10) | ✗ | - | 媒体来源 |
| 4 | 消费金额 | numeric(10,2) | ✗ | - | 消费金额(元) |
| 5 | 展现量 | int4(32,0) | ✗ | - | 展现量 |
| 6 | 点击量 | int4(32,0) | ✗ | - | 点击量 |
| 7 | IP | int4(32,0) | ✗ | - | IP |
| 8 | PV | int4(32,0) | ✗ | - | PV |
| 9 | 对话量 | int4(32,0) | ✗ | - | 对话量 |
| 10 | 有效对话 | int4(32,0) | ✗ | - | 有效对话 |
| 11 | 咨询量 | int4(32,0) | ✗ | - | 咨询量 |
| 12 | 创建时间 | timestamp | ✓ | - | 创建时间 |
| 13 | 更新时间 | timestamp | ✓ | - | 更新时间 |

#### 索引

- idx_石美投放明细表_媒体来源 : (媒体来源) [btree]
- idx_石美投放明细表_日期 : (日期) [btree]

### 网络咨询师A组聊出率表 {#market-网络咨询师A组聊出率表}

**字段数**: 19 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."网络咨询师A组聊出率... | 主键ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | 月份 | int4(32,0) | ✗ | - | 月份 |
| 4 | 日期 | date | ✗ | - | 日期（年月日） |
| 5 | 星期 | varchar(20) | ✓ | - | 星期几 |
| 6 | 班次 | varchar(20) | ✓ | - | 班次（早班/晚班/全体） |
| 7 | 网聊姓名 | varchar(50) | ✗ | - | 网聊咨询师姓名 |
| 8 | 进线量 | int4(32,0) | ✗ | - | 进线量 |
| 9 | 总对话 | int4(32,0) | ✗ | - | 总对话数 |
| 10 | 无效对话量 | int4(32,0) | ✗ | - | 无效对话量 |
| 11 | 有效对话量 | int4(32,0) | ✗ | - | 有效对话量（总对话-无效对话） |
| 12 | 有效对话率 | numeric(5,2) | ✓ | - | 有效对话率（%） |
| 13 | 有效干预对话量 | int4(32,0) | ✗ | - | 有效干预对话量 |
| 14 | 干预对话率 | numeric(5,2) | ✓ | - | 干预对话率（%） |
| 15 | 聊出量 | int4(32,0) | ✗ | - | 聊出量 |
| 16 | 聊出率 | numeric(5,2) | ✓ | - | 聊出率（%） |
| 17 | 是否汇总 | int4(32,0) | ✗ | - | 是否为汇总行（0-否，1-是） |
| 18 | 创建时间 | timestamp | ✓ | CURRENT_TIMESTAMP | 创建时间 |
| 19 | 更新时间 | timestamp | ✓ | CURRENT_TIMESTAMP | 更新时间 |

#### 唯一约束

- uq_网络咨询师A组_年月日姓名班次: ({, 年, 份, ,, 月, 份, ,, 日, 期, ,, 网, 聊, 姓, 名, ,, 班, 次, })

#### 索引

- idx_网络咨询师A组_姓名 : (网聊姓名) [btree]
- idx_网络咨询师A组_年份月份 : (年份, 月份) [btree]
- idx_网络咨询师A组_日期 : (日期) [btree]
- idx_网络咨询师A组_是否汇总 : (是否汇总) [btree]
- uq_网络咨询师A组_年月日姓名班次 [唯一]: (年份, 月份, 日期, 网聊姓名, 班次) [btree]

### 网络咨询师B组聊出率表 {#market-网络咨询师B组聊出率表}

**字段数**: 19 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."网络咨询师B组聊出率... | 主键ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | 月份 | int4(32,0) | ✗ | - | 月份 |
| 4 | 日期 | date | ✗ | - | 日期（年月日） |
| 5 | 星期 | varchar(20) | ✓ | - | 星期几 |
| 6 | 班次 | varchar(20) | ✓ | - | 班次（早班/晚班/全体） |
| 7 | 网聊姓名 | varchar(50) | ✗ | - | 网聊咨询师姓名 |
| 8 | 进线量 | int4(32,0) | ✗ | - | 进线量 |
| 9 | 总对话 | int4(32,0) | ✗ | - | 总对话数 |
| 10 | 无效对话量 | int4(32,0) | ✗ | - | 无效对话量 |
| 11 | 有效对话量 | int4(32,0) | ✗ | - | 有效对话量（总对话-无效对话） |
| 12 | 有效对话率 | numeric(5,2) | ✓ | - | 有效对话率（%） |
| 13 | 有效干预对话量 | int4(32,0) | ✗ | - | 有效干预对话量 |
| 14 | 干预对话率 | numeric(5,2) | ✓ | - | 干预对话率（%） |
| 15 | 聊出量 | int4(32,0) | ✗ | - | 聊出量 |
| 16 | 聊出率 | numeric(5,2) | ✓ | - | 聊出率（%） |
| 17 | 是否汇总 | int4(32,0) | ✗ | - | 是否为汇总行（0-否，1-是） |
| 18 | 创建时间 | timestamp | ✓ | CURRENT_TIMESTAMP | 创建时间 |
| 19 | 更新时间 | timestamp | ✓ | CURRENT_TIMESTAMP | 更新时间 |

#### 唯一约束

- uq_网络咨询师B组_年月日姓名班次: ({, 年, 份, ,, 月, 份, ,, 日, 期, ,, 网, 聊, 姓, 名, ,, 班, 次, })

#### 索引

- idx_网络咨询师B组_姓名 : (网聊姓名) [btree]
- idx_网络咨询师B组_年份月份 : (年份, 月份) [btree]
- idx_网络咨询师B组_日期 : (日期) [btree]
- idx_网络咨询师B组_是否汇总 : (是否汇总) [btree]
- uq_网络咨询师B组_年月日姓名班次 [唯一]: (年份, 月份, 日期, 网聊姓名, 班次) [btree]

### 网络咨询师组别人员配置表 {#market-网络咨询师组别人员配置表}

**字段数**: 8 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('market."网络咨询师组别人员配... | 主键ID |
| 2 | 年份 | int4(32,0) | ✗ | - | 年份 |
| 3 | 月份 | int4(32,0) | ✗ | - | 月份 |
| 4 | 组别 | varchar(10) | ✗ | - | 组别（A组/B组） |
| 5 | 员工姓名 | varchar(50) | ✗ | - | 员工姓名 |
| 6 | 排序序号 | int4(32,0) | ✗ | - | 排序序号 |
| 7 | 创建时间 | timestamp | ✓ | CURRENT_TIMESTAMP | 创建时间 |
| 8 | 更新时间 | timestamp | ✓ | CURRENT_TIMESTAMP | 更新时间 |

#### 唯一约束

- uq_网络咨询师配置_年月组别姓名: ({, 年, 份, ,, 月, 份, ,, 组, 别, ,, 员, 工, 姓, 名, })

#### 索引

- idx_网络咨询师配置_年份月份组别 : (年份, 月份, 组别) [btree]
- uq_网络咨询师配置_年月组别姓名 [唯一]: (年份, 月份, 组别, 员工姓名) [btree]

---

## config

**表数量**: 12


### campuses {#config-campuses}

**字段数**: 10 | **估计行数**: 13

**主键**: name


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | name | varchar(100) | ✗ | - | 校区名称，唯一主键 |
| 2 | code | varchar(32) | ✓ | - | 校区编码（可选，用于显示） |
| 3 | short_name | varchar(50) | ✓ | - | 校区简称 |
| 4 | city | varchar(50) | ✓ | - | 所在城市 |
| 5 | address | varchar(200) | ✓ | - | 详细地址 |
| 6 | contact_name | varchar(50) | ✓ | - | 联系人 |
| 7 | contact_phone | varchar(50) | ✓ | - | 联系人电话 |
| 8 | is_active | bool | ✗ | - | 是否启用 |
| 9 | created_at | timestamp | ✗ | now() | 创建时间 |
| 10 | updated_at | timestamp | ✗ | now() | 更新时间 |

### classes {#config-classes}

**字段数**: 17 | **估计行数**: 51

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('config.classes_id_... | 班级ID |
| 2 | class_code | varchar(50) | ✓ | - | 班级编码（可选，用于显示） |
| 3 | class_name | varchar(100) | ✗ | - | 班级名称 |
| 4 | campus_name | varchar(100) | ✗ | - | 所属校区名称 |
| 5 | major_id | int4(32,0) | ✓ | - | 所属专业ID |
| 6 | major_name | varchar(100) | ✓ | - | 专业名称 |
| 7 | status | varchar(50) | ✓ | - | 班级状态（在读/结业等） |
| 8 | homeroom_teacher_id | int4(32,0) | ✓ | - | 班主任ID |
| 9 | homeroom_teacher_name | varchar(50) | ✓ | - | 班主任姓名 |
| 10 | program_length | varchar(50) | ✓ | - | 学制（如：1年、1.5年、两年制） |
| 11 | start_date | date | ✓ | - | 开班日期 |
| 12 | end_date | date | ✓ | - | 结课日期 |
| 13 | student_capacity | int4(32,0) | ✓ | - | 计划人数/学生人数 |
| 14 | is_active | bool | ✗ | - | 是否启用 |
| 15 | notes | varchar(500) | ✓ | - | 备注 |
| 16 | created_at | timestamp | ✗ | now() | 创建时间 |
| 17 | updated_at | timestamp | ✗ | now() | 更新时间 |

#### 外键关系

- `campus_name` → `config.campuses.name`
- `homeroom_teacher_id` → `config.homeroom_teachers.id`
- `major_id` → `config.majors.id`

#### 唯一约束

- uq_classes_campus_name: ({, c, a, m, p, u, s, _, n, a, m, e, ,, c, l, a, s, s, _, n, a, m, e, })

#### 索引

- idx_classes_campus_name : (campus_name) [btree]
- idx_classes_major : (major_id) [btree]
- uq_classes_campus_name [唯一]: (campus_name, class_name) [btree]

### courses {#config-courses}

**字段数**: 8 | **估计行数**: 80

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('config.courses_id_... | 课程ID |
| 2 | campus_name | varchar(100) | ✗ | - | 所属校区名称 |
| 3 | major_id | int4(32,0) | ✓ | - | 关联专业ID |
| 4 | course_name | varchar(100) | ✗ | - | 课程名称 |
| 5 | description | varchar(500) | ✓ | - | 课程描述 |
| 6 | is_active | bool | ✗ | - | 是否启用 |
| 7 | created_at | timestamp | ✗ | now() | 创建时间 |
| 8 | updated_at | timestamp | ✗ | now() | 更新时间 |

#### 外键关系

- `campus_name` → `config.campuses.name`
- `major_id` → `config.majors.id`

#### 唯一约束

- uq_courses_campus_name_course: ({, c, a, m, p, u, s, _, n, a, m, e, ,, c, o, u, r, s, e, _, n, a, m, e, })

#### 索引

- idx_courses_campus_name : (campus_name) [btree]
- idx_courses_major : (major_id) [btree]
- uq_courses_campus_name_course [唯一]: (campus_name, course_name) [btree]

### employees {#config-employees}

**字段数**: 10 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('config.employees_i... | 员工ID |
| 2 | user_id | int4(32,0) | ✓ | - | 关联用户ID |
| 3 | name | varchar(100) | ✗ | - | 员工姓名 |
| 4 | department | varchar(100) | ✗ | - | 部门 |
| 5 | position | varchar(100) | ✗ | - | 职位 |
| 6 | contact | varchar(100) | ✗ | - | 联系方式 |
| 7 | campus_name | varchar(100) | ✓ | - | 所属校区名称 |
| 8 | is_active | bool | ✗ | - | 是否在职 |
| 9 | created_at | timestamp | ✗ | now() | 创建时间 |
| 10 | updated_at | timestamp | ✗ | now() | 更新时间 |

#### 外键关系

- `campus_name` → `config.campuses.name`

#### 唯一约束

- employees_user_id_key: ({, u, s, e, r, _, i, d, })

#### 索引

- employees_user_id_key [唯一]: (user_id) [btree]
- idx_employees_campus_name : (campus_name) [btree]
- idx_employees_department : (department) [btree]
- idx_employees_user_id : (user_id) [btree]

### homeroom_teachers {#config-homeroom_teachers}

**字段数**: 13 | **估计行数**: 46

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('config.homeroom_te... | 班主任ID |
| 2 | teacher_code | varchar(50) | ✓ | - | 班主任编码/工号（可选） |
| 3 | name | varchar(100) | ✗ | - | 班主任姓名 |
| 4 | campus_name | varchar(100) | ✗ | - | 所属校区名称 |
| 5 | title | varchar(100) | ✓ | - | 职位/职称 |
| 6 | phone | varchar(50) | ✓ | - | 联系方式 |
| 7 | email | varchar(100) | ✓ | - | 邮箱 |
| 8 | specialty | varchar(100) | ✓ | - | 专业方向 |
| 9 | is_active | bool | ✗ | - | 是否在职 |
| 10 | participate_kpi | bool | ✗ | - | 是否参与KPI考核 |
| 11 | notes | varchar(500) | ✓ | - | 备注 |
| 12 | created_at | timestamp | ✗ | now() | 创建时间 |
| 13 | updated_at | timestamp | ✗ | now() | 更新时间 |

#### 外键关系

- `campus_name` → `config.campuses.name`

#### 索引

- idx_homeroom_teachers_campus_name : (campus_name) [btree]

### majors {#config-majors}

**字段数**: 7 | **估计行数**: 27

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('config.majors_id_s... | 主键 |
| 2 | campus_name | varchar(100) | ✗ | - | 所属校区名称 |
| 3 | name | varchar(100) | ✗ | - | 专业名称 |
| 4 | description | varchar(500) | ✓ | - | 专业说明 |
| 5 | is_active | bool | ✗ | - | 是否启用 |
| 6 | created_at | timestamp | ✗ | now() | 创建时间 |
| 7 | updated_at | timestamp | ✗ | now() | 更新时间 |

#### 外键关系

- `campus_name` → `config.campuses.name`

#### 唯一约束

- uq_majors_campus_name: ({, c, a, m, p, u, s, _, n, a, m, e, ,, n, a, m, e, })

#### 索引

- idx_majors_campus_name : (campus_name) [btree]
- uq_majors_campus_name [唯一]: (campus_name, name) [btree]

### media_categories {#config-media_categories}

**字段数**: 7 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('config.media_categ... | 主键ID |
| 2 | name | varchar(100) | ✗ | - | 量来源名称 |
| 3 | description | varchar(500) | ✓ | - | 描述说明 |
| 4 | sort_order | int4(32,0) | ✗ | - | 排序序号 |
| 5 | is_active | bool | ✗ | - | 是否启用 |
| 6 | created_at | timestamp | ✗ | now() | 创建时间 |
| 7 | updated_at | timestamp | ✗ | now() | 更新时间 |

#### 唯一约束

- uq_media_categories_name: ({, n, a, m, e, })

#### 索引

- uq_media_categories_name [唯一]: (name) [btree]

### media_details {#config-media_details}

**字段数**: 9 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('config.media_detai... | 主键ID |
| 2 | media_source_id | int4(32,0) | ✗ | - | 所属媒体来源ID |
| 3 | name | varchar(100) | ✗ | - | 细分媒体名称 |
| 4 | description | varchar(500) | ✓ | - | 描述说明 |
| 5 | sort_order | int4(32,0) | ✗ | - | 排序序号 |
| 6 | is_active | bool | ✗ | - | 是否启用 |
| 7 | created_at | timestamp | ✗ | now() | 创建时间 |
| 8 | updated_at | timestamp | ✗ | now() | 更新时间 |
| 9 | is_important | bool | ✗ | false | 是否重要来源（在统计表中单独显示列） |

#### 外键关系

- `media_source_id` → `config.media_sources.id`

#### 唯一约束

- uq_media_details_source_name: ({, m, e, d, i, a, _, s, o, u, r, c, e, _, i, d, ,, n, a, m, e, })

#### 索引

- idx_media_details_media_source_id : (media_source_id) [btree]
- uq_media_details_source_name [唯一]: (media_source_id, name) [btree]

### media_sources {#config-media_sources}

**字段数**: 9 | **估计行数**: 10

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('config.media_sourc... | 主键ID |
| 2 | media_category_id | int4(32,0) | ✗ | - | 所属量来源ID |
| 3 | name | varchar(100) | ✗ | - | 媒体来源名称 |
| 4 | description | varchar(500) | ✓ | - | 描述说明 |
| 5 | sort_order | int4(32,0) | ✗ | - | 排序序号 |
| 6 | is_active | bool | ✗ | - | 是否启用 |
| 7 | created_at | timestamp | ✗ | now() | 创建时间 |
| 8 | updated_at | timestamp | ✗ | now() | 更新时间 |
| 9 | is_important | bool | ✗ | false | 是否重要来源（在统计表中单独显示列） |

#### 外键关系

- `media_category_id` → `config.media_categories.id`

#### 唯一约束

- uq_media_sources_category_name: ({, m, e, d, i, a, _, c, a, t, e, g, o, r, y, _, i, d, ,, n, a, m, e, })

#### 索引

- idx_media_sources_category_id : (media_category_id) [btree]
- uq_media_sources_category_name [唯一]: (media_category_id, name) [btree]

### teacher_class_assignments {#config-teacher_class_assignments}

**字段数**: 10 | **估计行数**: 0

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('config.teacher_cla... | 关联ID |
| 2 | teacher_id | int4(32,0) | ✗ | - | 教员ID |
| 3 | class_id | int4(32,0) | ✗ | - | 班级ID |
| 4 | role | varchar(50) | ✗ | - | 角色/职责 |
| 5 | start_date | date | ✓ | - | 开始日期 |
| 6 | end_date | date | ✓ | - | 结束日期 |
| 7 | is_primary | bool | ✗ | - | 是否负责强化 |
| 8 | notes | varchar(500) | ✓ | - | 备注 |
| 9 | created_at | timestamp | ✗ | now() | 创建时间 |
| 10 | updated_at | timestamp | ✗ | now() | 更新时间 |

#### 外键关系

- `class_id` → `config.classes.id`
- `teacher_id` → `config.teacher_profiles.id`

#### 唯一约束

- uq_teacher_class_role: ({, t, e, a, c, h, e, r, _, i, d, ,, c, l, a, s, s, _, i, d, ,, r, o, l, e, })

#### 索引

- idx_teacher_class_class : (class_id) [btree]
- idx_teacher_class_teacher : (teacher_id) [btree]
- uq_teacher_class_role [唯一]: (teacher_id, class_id, role) [btree]

### teacher_kpi_templates {#config-teacher_kpi_templates}

**字段数**: 10 | **估计行数**: 16

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('config.teacher_kpi... | 模板ID |
| 2 | role | varchar(50) | ✗ | - | 适用角色 |
| 3 | indicator | varchar(200) | ✗ | - | KPI 指标 |
| 4 | formula | varchar(500) | ✓ | - | 计算细则 |
| 5 | data_source | varchar(100) | ✓ | - | 数据来源/考核人 |
| 6 | default_weight | numeric(6,2) | ✓ | - | 默认权重 |
| 7 | order_index | int4(32,0) | ✗ | - | 排序 |
| 8 | is_active | bool | ✗ | - | 是否启用 |
| 9 | created_at | timestamp | ✓ | now() | 创建时间 |
| 10 | updated_at | timestamp | ✓ | now() | 更新时间 |

### teacher_profiles {#config-teacher_profiles}

**字段数**: 14 | **估计行数**: 63

**主键**: id


#### 字段列表

| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |
|------|--------|------|------|--------|------|
| 1 | id | int4(32,0) | ✗ | nextval('config.teacher_pro... | 教员ID |
| 2 | user_id | int4(32,0) | ✓ | - | 关联用户ID |
| 3 | teacher_code | varchar(50) | ✓ | - | 教员编码/工号（可选） |
| 4 | name | varchar(100) | ✗ | - | 教员姓名 |
| 5 | campus_name | varchar(100) | ✗ | - | 所属校区名称 |
| 6 | title | varchar(100) | ✓ | - | 职位/职称 |
| 7 | phone | varchar(50) | ✓ | - | 联系方式 |
| 8 | email | varchar(100) | ✓ | - | 邮箱 |
| 9 | specialty | varchar(100) | ✓ | - | 专业方向 |
| 10 | is_active | bool | ✗ | - | 是否在职 |
| 11 | participate_kpi | bool | ✗ | - | 是否参与KPI考核 |
| 12 | notes | varchar(500) | ✓ | - | 备注 |
| 13 | created_at | timestamp | ✗ | now() | 创建时间 |
| 14 | updated_at | timestamp | ✗ | now() | 更新时间 |

#### 外键关系

- `campus_name` → `config.campuses.name`

#### 唯一约束

- uq_teacher_profiles_code: ({, t, e, a, c, h, e, r, _, c, o, d, e, })
- uq_teacher_profiles_user_id: ({, u, s, e, r, _, i, d, })

#### 索引

- idx_teacher_profiles_campus_name : (campus_name) [btree]
- uq_teacher_profiles_code [唯一]: (teacher_code) [btree]
- uq_teacher_profiles_user_id [唯一]: (user_id) [btree]