-- ==================== 添加数据库索引以优化查询性能 ====================
-- 执行日期: 2026-01-15

-- ==================== 用户表索引 (public.users) ====================
CREATE INDEX IF NOT EXISTS idx_users_username ON public.users(username);
CREATE INDEX IF NOT EXISTS idx_users_email ON public.users(email);
CREATE INDEX IF NOT EXISTS idx_users_campus ON public.users(campus);
CREATE INDEX IF NOT EXISTS idx_users_role ON public.users(role);
CREATE INDEX IF NOT EXISTS idx_users_department ON public.users(department);
CREATE INDEX IF NOT EXISTS idx_users_status ON public.users(status);

-- ==================== 配置表索引 (config schema) ====================
-- 教师表索引
CREATE INDEX IF NOT EXISTS idx_teachers_campus ON config.teachers(campus_name);
CREATE INDEX IF NOT EXISTS idx_teachers_name ON config.teachers(name);
CREATE INDEX IF NOT EXISTS idx_teachers_code ON config.teachers(teacher_code);

-- 班级表索引
CREATE INDEX IF NOT EXISTS idx_classes_campus ON config.classes(campus_name);
CREATE INDEX IF NOT EXISTS idx_classes_name ON config.classes(class_name);

-- 课程表索引
CREATE INDEX IF NOT EXISTS idx_courses_campus ON config.courses(campus_name);
CREATE INDEX IF NOT EXISTS idx_courses_name ON config.courses(course_name);

-- ==================== 学术表索引 (academic schema) ====================
-- 学生就业表索引
CREATE INDEX IF NOT EXISTS idx_employment_campus ON academic.班级就业明细表(校区名称);
CREATE INDEX IF NOT EXISTS idx_employment_class ON academic.班级就业明细表(班级名称);
CREATE INDEX IF NOT EXISTS idx_employment_date ON academic.班级就业明细表(就业日期);

-- 学生满意度表索引
CREATE INDEX IF NOT EXISTS idx_satisfaction_campus ON academic.学员满意度汇总表(校区名称);
CREATE INDEX IF NOT EXISTS idx_satisfaction_year ON academic.学员满意度汇总表(年份);
CREATE INDEX IF NOT EXISTS idx_satisfaction_teacher ON academic.学员满意度汇总表(教员姓名);

-- 教员功能分析表索引
CREATE INDEX IF NOT EXISTS idx_teacher_analysis_campus ON academic.教员功能分析总表(校区名称);
CREATE INDEX IF NOT EXISTS idx_teacher_analysis_name ON academic.教员功能分析总表(教员姓名);
CREATE INDEX IF NOT EXISTS idx_teacher_analysis_date ON academic.教员功能分析总表(日期);

-- 口碑报名表索引
CREATE INDEX IF NOT EXISTS idx_reputation_campus ON academic.口碑报名明细表(校区名称);
CREATE INDEX IF NOT EXISTS idx_reputation_date ON academic.口碑报名明细表(报名日期);

-- ==================== 教学质量表索引 (teaching_quality schema) ====================
-- 班级列表索引
CREATE INDEX IF NOT EXISTS idx_tq_class_campus ON teaching_quality.班级列表(校区名称);
CREATE INDEX IF NOT EXISTS idx_tq_class_name ON teaching_quality.班级列表(班级名称);

-- 班级考勤索引
CREATE INDEX IF NOT EXISTS idx_tq_attendance_class ON teaching_quality.班级考勤表(班级名称);
CREATE INDEX IF NOT EXISTS idx_tq_attendance_date ON teaching_quality.班级考勤表(日期);

-- 作业表索引
CREATE INDEX IF NOT EXISTS idx_tq_homework_class ON teaching_quality.作业表(班级名称);
CREATE INDEX IF NOT EXISTS idx_tq_homework_date ON teaching_quality.作业表(布置日期);

-- ==================== 市场表索引 (market schema) ====================
-- 市场部会议记录索引
CREATE INDEX IF NOT EXISTS idx_market_meeting_campus ON market.市场部会议记录表(校区名称);
CREATE INDEX IF NOT EXISTS idx_market_meeting_date ON market.市场部会议记录表(会议日期);

-- 合作方联系信息索引
CREATE INDEX IF NOT EXISTS idx_partner_campus ON market.市场部合作方联系信息(校区名称);
CREATE INDEX IF NOT EXISTS idx_partner_name ON market.市场部合作方联系信息(合作方名称);

-- ==================== 验证索引创建 ====================
-- 查看所有新创建的索引
SELECT
    schemaname,
    tablename,
    indexname,
    indexdef
FROM pg_indexes
WHERE indexname LIKE 'idx_%'
ORDER BY schemaname, tablename, indexname;
