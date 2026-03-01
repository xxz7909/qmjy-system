# Backend API List

This document is generated from source code and lists the exposed HTTP endpoints.

## App routes
- GET /
- GET /health

## Core API (/api/v1)

### /academic-daily-work-summary (academic_daily_work_summary.py)
- POST /api/v1/academic-daily-work-summary/
- GET /api/v1/academic-daily-work-summary/{campus}
- DELETE /api/v1/academic-daily-work-summary/{campus}/{day}
- GET /api/v1/academic-daily-work-summary/{campus}/{day}
- PUT /api/v1/academic-daily-work-summary/{campus}/{day}
- GET /api/v1/academic-daily-work-summary/{campus}/{day}/groups

### /academic-dashboard (academic_dashboard.py)
- DELETE /api/v1/academic-dashboard/class-employment-summary
- GET /api/v1/academic-dashboard/class-employment-summary
- PUT /api/v1/academic-dashboard/class-employment-summary
- GET /api/v1/academic-dashboard/core-summary
- PUT /api/v1/academic-dashboard/core-summary
- PUT /api/v1/academic-dashboard/core-summary/{campus}
- GET /api/v1/academic-dashboard/employment-goals
- GET /api/v1/academic-dashboard/employment-goals/aggregate
- DELETE /api/v1/academic-dashboard/employment-goals/{campus}
- PUT /api/v1/academic-dashboard/employment-goals/{campus}

### /academic-meeting-record (academic_meeting_record.py)
- POST /api/v1/academic-meeting-record/
- DELETE /api/v1/academic-meeting-record/{campus}/{year}
- GET /api/v1/academic-meeting-record/{campus}/{year}
- PUT /api/v1/academic-meeting-record/{campus}/{year}

### /academic-staff-interview (academic_staff_interview.py)
- POST /api/v1/academic-staff-interview/
- GET /api/v1/academic-staff-interview/{campus}/{year}/months
- DELETE /api/v1/academic-staff-interview/{campus}/{year}/{month}
- GET /api/v1/academic-staff-interview/{campus}/{year}/{month}
- PUT /api/v1/academic-staff-interview/{campus}/{year}/{month}

### /academic-standardization-check (academic_standardization_check.py)
- POST /api/v1/academic-standardization-check/
- GET /api/v1/academic-standardization-check/{campus}
- DELETE /api/v1/academic-standardization-check/{campus}/{day}
- GET /api/v1/academic-standardization-check/{campus}/{day}
- PUT /api/v1/academic-standardization-check/{campus}/{day}

### /assignment-stats (assignment_stats.py)
- GET /api/v1/assignment-stats/assignment-monthly

### /auth (auth.py)
- POST /api/v1/auth/admin/reset-admin-password
- POST /api/v1/auth/login
- POST /api/v1/auth/logout
- GET /api/v1/auth/me
- PUT /api/v1/auth/me/password
- POST /api/v1/auth/reset-password/{username}
- GET /api/v1/auth/users
- POST /api/v1/auth/users
- DELETE /api/v1/auth/users/{user_id}
- GET /api/v1/auth/users/{user_id}
- PUT /api/v1/auth/users/{user_id}

### /campus (campus_management.py)
- GET /api/v1/campus/campus-table-structure/{database_name}/{table_name}
- GET /api/v1/campus/campus-tables
- POST /api/v1/campus/campus-tables/init
- GET /api/v1/campus/campus-tables/{database_name}/{base_table_name}
- GET /api/v1/campus/supported-campuses

### /campus-core-data-summary (campus_core_data_summary.py)
- GET /api/v1/campus-core-data-summary/
- GET /api/v1/campus-core-data-summary/all-campuses
- GET /api/v1/campus-core-data-summary/all-campuses/history-total

### /campus-core-stats (campus_core_stats.py)
- GET /api/v1/campus-core-stats/all-stats
- GET /api/v1/campus-core-stats/average-salary
- POST /api/v1/campus-core-stats/db/batch-save
- GET /api/v1/campus-core-stats/db/get
- POST /api/v1/campus-core-stats/db/save
- PUT /api/v1/campus-core-stats/db/update-manual
- GET /api/v1/campus-core-stats/employment-rate
- GET /api/v1/campus-core-stats/enrolled-students
- GET /api/v1/campus-core-stats/graduate-count
- GET /api/v1/campus-core-stats/high-salary-count
- GET /api/v1/campus-core-stats/new-enrollment

### /campus-employment (campus_employment.py)
- GET /api/v1/campus-employment/
- POST /api/v1/campus-employment/
- GET /api/v1/campus-employment/class-summary/auto-calculate
- GET /api/v1/campus-employment/statistics/overview
- DELETE /api/v1/campus-employment/{id}
- GET /api/v1/campus-employment/{id}
- PUT /api/v1/campus-employment/{id}

### /campus-market (campus_market.py)
- GET /api/v1/campus-market/
- POST /api/v1/campus-market/
- GET /api/v1/campus-market/statistics/overview
- DELETE /api/v1/campus-market/{id}
- GET /api/v1/campus-market/{id}
- PUT /api/v1/campus-market/{id}

### /campus-project-plan (campus_project_plan.py)
- GET /api/v1/campus-project-plan/
- POST /api/v1/campus-project-plan/

### /class-assignment (class_assignment_grade.py)
- GET /api/v1/class-assignment/class-assignment-grades/
- POST /api/v1/class-assignment/class-assignment-grades/
- PUT /api/v1/class-assignment/class-assignment-grades/
- DELETE /api/v1/class-assignment/class-assignment-grades/{record_id}

### /class-course-schedule (class_course_schedule.py)
- GET /api/v1/class-course-schedule/
- POST /api/v1/class-course-schedule/
- DELETE /api/v1/class-course-schedule/{course_id}
- GET /api/v1/class-course-schedule/{course_id}
- PUT /api/v1/class-course-schedule/{course_id}

### /class-employment-summary (class_employment_summary.py)
- GET /api/v1/class-employment-summary/
- POST /api/v1/class-employment-summary/
- PUT /api/v1/class-employment-summary/
- DELETE /api/v1/class-employment-summary/by-key
- GET /api/v1/class-employment-summary/high-salary-stats
- GET /api/v1/class-employment-summary/high-salary-stats-by-campus
- DELETE /api/v1/class-employment-summary/{id}
- GET /api/v1/class-employment-summary/{id}
- PUT /api/v1/class-employment-summary/{id}

### /class-exam-scores (class_exam_score.py)
- DELETE /api/v1/class-exam-scores/
- GET /api/v1/class-exam-scores/
- POST /api/v1/class-exam-scores/
- PUT /api/v1/class-exam-scores/

### /config (config_master.py)
- GET /api/v1/config/assignments
- POST /api/v1/config/assignments
- DELETE /api/v1/config/assignments/{assignment_id}
- PUT /api/v1/config/assignments/{assignment_id}
- GET /api/v1/config/campuses
- POST /api/v1/config/campuses
- DELETE /api/v1/config/campuses/{name}
- PUT /api/v1/config/campuses/{name}
- GET /api/v1/config/classes
- POST /api/v1/config/classes
- GET /api/v1/config/classes/from-database
- DELETE /api/v1/config/classes/{class_id}
- PUT /api/v1/config/classes/{class_id}
- GET /api/v1/config/courses
- POST /api/v1/config/courses
- DELETE /api/v1/config/courses/{course_id}
- PUT /api/v1/config/courses/{course_id}
- GET /api/v1/config/homeroom-teachers
- POST /api/v1/config/homeroom-teachers
- DELETE /api/v1/config/homeroom-teachers/{homeroom_id}
- PUT /api/v1/config/homeroom-teachers/{homeroom_id}
- GET /api/v1/config/majors
- POST /api/v1/config/majors
- DELETE /api/v1/config/majors/{major_id}
- PUT /api/v1/config/majors/{major_id}
- GET /api/v1/config/stats/summary
- GET /api/v1/config/teachers
- POST /api/v1/config/teachers
- DELETE /api/v1/config/teachers/{teacher_id}
- PUT /api/v1/config/teachers/{teacher_id}

### /courseware-writing-summary (courseware_writing_summary.py)
- GET /api/v1/courseware-writing-summary/
- POST /api/v1/courseware-writing-summary/
- GET /api/v1/courseware-writing-summary/by-year/{year}
- DELETE /api/v1/courseware-writing-summary/{record_id}
- PUT /api/v1/courseware-writing-summary/{record_id}
- POST /api/v1/courseware-writing-summary/{record_id}/columns
- DELETE /api/v1/courseware-writing-summary/{record_id}/columns/{key}

### /culture-exam (culture_exam.py)
- GET /api/v1/culture-exam/
- POST /api/v1/culture-exam/
- DELETE /api/v1/culture-exam/row/{plan_id}
- GET /api/v1/culture-exam/row/{plan_id}
- PUT /api/v1/culture-exam/row/{plan_id}
- DELETE /api/v1/culture-exam/{campus}/{year}/{month}
- GET /api/v1/culture-exam/{campus}/{year}/{month}
- PUT /api/v1/culture-exam/{campus}/{year}/{month}

### /culture-presentation (culture_presentation.py)
- GET /api/v1/culture-presentation/
- POST /api/v1/culture-presentation/
- DELETE /api/v1/culture-presentation/row/{plan_id}
- GET /api/v1/culture-presentation/row/{plan_id}
- PUT /api/v1/culture-presentation/row/{plan_id}
- DELETE /api/v1/culture-presentation/{campus}/{year}/{month}
- GET /api/v1/culture-presentation/{campus}/{year}/{month}
- PUT /api/v1/culture-presentation/{campus}/{year}/{month}

### /employment-stars (employment_star.py)
- GET /api/v1/employment-stars/
- GET /api/v1/employment-stars/auto-generate
- POST /api/v1/employment-stars/sync

### /enterprise-survey-summary (enterprise_survey_summary.py)
- GET /api/v1/enterprise-survey-summary/
- POST /api/v1/enterprise-survey-summary/
- GET /api/v1/enterprise-survey-summary/by-year/{year}
- DELETE /api/v1/enterprise-survey-summary/{record_id}
- PUT /api/v1/enterprise-survey-summary/{record_id}
- POST /api/v1/enterprise-survey-summary/{record_id}/columns
- DELETE /api/v1/enterprise-survey-summary/{record_id}/columns/{key}

### /exam-stats (exam_stats.py)
- GET /api/v1/exam-stats/exam-monthly

### /kpi-results (teacher_kpi.py)
- GET /api/v1/kpi-results/
- POST /api/v1/kpi-results/
- GET /api/v1/kpi-results/assessment
- POST /api/v1/kpi-results/assessment
- GET /api/v1/kpi-results/templates

### /kpi-teachers (kpi_teachers.py)
- GET /api/v1/kpi-teachers/
- POST /api/v1/kpi-teachers/

### /manager-function-evaluation (manager_function_evaluation.py)
- GET /api/v1/manager-function-evaluation/
- POST /api/v1/manager-function-evaluation/
- GET /api/v1/manager-function-evaluation/all
- DELETE /api/v1/manager-function-evaluation/{record_id}
- GET /api/v1/manager-function-evaluation/{record_id}
- PUT /api/v1/manager-function-evaluation/{record_id}

### /network-survey-summary (network_survey_summary.py)
- GET /api/v1/network-survey-summary/
- POST /api/v1/network-survey-summary/
- GET /api/v1/network-survey-summary/by-year/{year}
- DELETE /api/v1/network-survey-summary/{record_id}
- GET /api/v1/network-survey-summary/{record_id}
- PUT /api/v1/network-survey-summary/{record_id}
- POST /api/v1/network-survey-summary/{record_id}/cities
- DELETE /api/v1/network-survey-summary/{record_id}/cities/{city_key}
- POST /api/v1/network-survey-summary/{record_id}/platforms
- DELETE /api/v1/network-survey-summary/{record_id}/platforms/{platform_key}

### /new-student-arrangements (new_student_arrangement.py)
- DELETE /api/v1/new-student-arrangements/
- GET /api/v1/new-student-arrangements/
- POST /api/v1/new-student-arrangements/
- PUT /api/v1/new-student-arrangements/

### /onboarding-offboarding-summary (onboarding_offboarding_summary.py)
- GET /api/v1/onboarding-offboarding-summary/
- POST /api/v1/onboarding-offboarding-summary/
- GET /api/v1/onboarding-offboarding-summary/by-year/{year}
- DELETE /api/v1/onboarding-offboarding-summary/{record_id}
- PUT /api/v1/onboarding-offboarding-summary/{record_id}

### /position-analysis-summary (position_analysis_summary.py)
- GET /api/v1/position-analysis-summary/
- POST /api/v1/position-analysis-summary/
- GET /api/v1/position-analysis-summary/by-year/{year}
- DELETE /api/v1/position-analysis-summary/{record_id}
- PUT /api/v1/position-analysis-summary/{record_id}
- POST /api/v1/position-analysis-summary/{record_id}/columns
- DELETE /api/v1/position-analysis-summary/{record_id}/columns/{column_key}

### /press-interview-scores (press_interview_score.py)
- DELETE /api/v1/press-interview-scores/
- GET /api/v1/press-interview-scores/
- POST /api/v1/press-interview-scores/
- PUT /api/v1/press-interview-scores/

### /project-grade-registers (project_grade_register.py)
- DELETE /api/v1/project-grade-registers/
- GET /api/v1/project-grade-registers/
- POST /api/v1/project-grade-registers/
- PUT /api/v1/project-grade-registers/

### /project-stats (project_stats.py)
- GET /api/v1/project-stats/project-monthly

### /questionbank-writing-summary (questionbank_writing_summary.py)
- GET /api/v1/questionbank-writing-summary/
- POST /api/v1/questionbank-writing-summary/
- GET /api/v1/questionbank-writing-summary/by-year/{year}
- DELETE /api/v1/questionbank-writing-summary/{record_id}
- PUT /api/v1/questionbank-writing-summary/{record_id}
- POST /api/v1/questionbank-writing-summary/{record_id}/columns
- DELETE /api/v1/questionbank-writing-summary/{record_id}/columns/{key}

### /reputation-aggregation (reputation_aggregation.py)
- POST /api/v1/reputation-aggregation/auto-fill
- POST /api/v1/reputation-aggregation/auto-fill-from-registration

### /reputation-campus-summary (reputation_campus_summary.py)
- GET /api/v1/reputation-campus-summary/
- POST /api/v1/reputation-campus-summary/
- GET /api/v1/reputation-campus-summary/all-campuses

### /reputation-key-points (reputation_key_point.py)
- GET /api/v1/reputation-key-points/
- POST /api/v1/reputation-key-points/

### /reputation-monthly-personal (reputation_monthly_personal.py)
- GET /api/v1/reputation-monthly-personal/
- POST /api/v1/reputation-monthly-personal/

### /reputation-personal (reputation_personal.py)
- GET /api/v1/reputation-personal/
- POST /api/v1/reputation-personal/

### /reputation-registration (reputation_registration.py)
- GET /api/v1/reputation-registration/
- POST /api/v1/reputation-registration/
- DELETE /api/v1/reputation-registration/{record_id}

### /reputation-self-check (reputation_self_check.py)
- GET /api/v1/reputation-self-check/
- POST /api/v1/reputation-self-check/

### /reputation-stats (reputation_stats.py)
- GET /api/v1/reputation-stats/monthly
- GET /api/v1/reputation-stats/new-students-monthly
- GET /api/v1/reputation-stats/refunds-monthly
- GET /api/v1/reputation-stats/summary

### /salary (salary_prediction.py)
- GET /api/v1/salary/salary-predictions/
- POST /api/v1/salary/salary-predictions/
- PUT /api/v1/salary/salary-predictions/
- GET /api/v1/salary/salary-predictions/auto-fill
- DELETE /api/v1/salary/salary-predictions/{record_id}

### /satisfaction-stats (satisfaction_stats.py)
- GET /api/v1/satisfaction-stats/satisfaction-monthly

### /staff-employment-stats (staff_employment_stats.py)
- GET /api/v1/staff-employment-stats/

### /staff-function-analysis (staff_function_analysis.py)
- GET /api/v1/staff-function-analysis/
- POST /api/v1/staff-function-analysis/
- DELETE /api/v1/staff-function-analysis/{record_id}
- PUT /api/v1/staff-function-analysis/{record_id}

### /staff-monthly-performance (staff_monthly_performance.py)
- DELETE /api/v1/staff-monthly-performance
- GET /api/v1/staff-monthly-performance
- POST /api/v1/staff-monthly-performance
- DELETE /api/v1/staff-monthly-performance/{record_id}
- PUT /api/v1/staff-monthly-performance/{record_id}

### /staff-performance-reward (staff_performance_reward.py)
- DELETE /api/v1/staff-performance-reward/
- GET /api/v1/staff-performance-reward/
- POST /api/v1/staff-performance-reward/
- GET /api/v1/staff-performance-reward/tabs
- DELETE /api/v1/staff-performance-reward/{record_id}
- GET /api/v1/staff-performance-reward/{record_id}
- PUT /api/v1/staff-performance-reward/{record_id}

### /student-interview-records (student_interview.py)
- GET /api/v1/student-interview-records/
- POST /api/v1/student-interview-records/

### /student-satisfaction (student_satisfaction_detail.py)
- GET /api/v1/student-satisfaction/student-satisfaction-details/
- POST /api/v1/student-satisfaction/student-satisfaction-details/
- PUT /api/v1/student-satisfaction/student-satisfaction-details/
- GET /api/v1/student-satisfaction/student-satisfaction-details/avg
- GET /api/v1/student-satisfaction/student-satisfaction-details/avg-computed
- DELETE /api/v1/student-satisfaction/student-satisfaction-details/{record_id}

### /student-satisfaction-summary (student_satisfaction_summary.py)
- GET /api/v1/student-satisfaction-summary/
- POST /api/v1/student-satisfaction-summary/
- DELETE /api/v1/student-satisfaction-summary/{campus}/{year}
- GET /api/v1/student-satisfaction-summary/{campus}/{year}
- PUT /api/v1/student-satisfaction-summary/{campus}/{year}

### /student-stability-monthly-summary (student_stability_monthly_summary.py)
- GET /api/v1/student-stability-monthly-summary/
- POST /api/v1/student-stability-monthly-summary/
- GET /api/v1/student-stability-monthly-summary/all-campuses
- GET /api/v1/student-stability-monthly-summary/stats/cumulative
- GET /api/v1/student-stability-monthly-summary/stats/yearly

### /student-stability-personal-monthly (student_stability_personal_monthly.py)
- GET /api/v1/student-stability-personal-monthly/
- POST /api/v1/student-stability-personal-monthly/

### /student-stability-personal-summary (student_stability_personal_summary.py)
- GET /api/v1/student-stability-personal-summary/
- POST /api/v1/student-stability-personal-summary/

### /teacher-class-exam-pass (teacher_class_exam_pass.py)
- POST /api/v1/teacher-class-exam-pass/
- DELETE /api/v1/teacher-class-exam-pass/{campus}/{year}
- GET /api/v1/teacher-class-exam-pass/{campus}/{year}
- PUT /api/v1/teacher-class-exam-pass/{campus}/{year}

### /teacher-employment-summary (teacher_employment_summary.py)
- GET /api/v1/teacher-employment-summary/
- POST /api/v1/teacher-employment-summary/
- POST /api/v1/teacher-employment-summary/auto-fill
- POST /api/v1/teacher-employment-summary/auto-generate
- GET /api/v1/teacher-employment-summary/auto-statistics
- DELETE /api/v1/teacher-employment-summary/{id}
- GET /api/v1/teacher-employment-summary/{id}
- PUT /api/v1/teacher-employment-summary/{id}

### /teacher-function-analysis (teacher_function_analysis.py)
- GET /api/v1/teacher-function-analysis/
- POST /api/v1/teacher-function-analysis/
- DELETE /api/v1/teacher-function-analysis/{campus}/{year}/{month}
- GET /api/v1/teacher-function-analysis/{campus}/{year}/{month}
- PUT /api/v1/teacher-function-analysis/{campus}/{year}/{month}

### /teacher-function-subtable (teacher_function_subtable.py)
- GET /api/v1/teacher-function-subtable/
- POST /api/v1/teacher-function-subtable/
- DELETE /api/v1/teacher-function-subtable/{table_type}/{campus}/{year}
- GET /api/v1/teacher-function-subtable/{table_type}/{campus}/{year}
- PUT /api/v1/teacher-function-subtable/{table_type}/{campus}/{year}

### /teacher-hour-stats (teacher_hour_stats.py)
- GET /api/v1/teacher-hour-stats/
- POST /api/v1/teacher-hour-stats/

### /teacher-lecture-score (teacher_lecture_score_sheet.py)
- GET /api/v1/teacher-lecture-score/teacher-lecture-scores/
- POST /api/v1/teacher-lecture-score/teacher-lecture-scores/
- PUT /api/v1/teacher-lecture-score/teacher-lecture-scores/
- DELETE /api/v1/teacher-lecture-score/teacher-lecture-scores/{record_id}
- GET /api/v1/teacher-lecture-score/teacher-lecture-scores/{record_id}

### /teacher-project-pass (teacher_project_pass.py)
- POST /api/v1/teacher-project-pass/
- DELETE /api/v1/teacher-project-pass/{campus}/{year}
- GET /api/v1/teacher-project-pass/{campus}/{year}
- PUT /api/v1/teacher-project-pass/{campus}/{year}

### /teacher-project-submission (teacher_project_submission.py)
- POST /api/v1/teacher-project-submission/
- DELETE /api/v1/teacher-project-submission/{campus}/{year}
- GET /api/v1/teacher-project-submission/{campus}/{year}
- PUT /api/v1/teacher-project-submission/{campus}/{year}

### /teacher-staffing-ratio (teacher_staffing_ratio.py)
- GET /api/v1/teacher-staffing-ratio/
- POST /api/v1/teacher-staffing-ratio/
- DELETE /api/v1/teacher-staffing-ratio/{record_id}
- PUT /api/v1/teacher-staffing-ratio/{record_id}

### /teacher-superior-audit (teacher_superior_audit.py)
- GET /api/v1/teacher-superior-audit/
- POST /api/v1/teacher-superior-audit/
- DELETE /api/v1/teacher-superior-audit/{campus}/{year}
- GET /api/v1/teacher-superior-audit/{campus}/{year}
- PUT /api/v1/teacher-superior-audit/{campus}/{year}

### /teacher-teacher-exam-pass (teacher_teacher_exam_pass.py)
- POST /api/v1/teacher-teacher-exam-pass/
- DELETE /api/v1/teacher-teacher-exam-pass/{campus}/{year}
- GET /api/v1/teacher-teacher-exam-pass/{campus}/{year}
- PUT /api/v1/teacher-teacher-exam-pass/{campus}/{year}

### /teacher-violation (teacher_violation.py)
- GET /api/v1/teacher-violation/
- POST /api/v1/teacher-violation/
- DELETE /api/v1/teacher-violation/{campus}/{year}
- GET /api/v1/teacher-violation/{campus}/{year}
- PUT /api/v1/teacher-violation/{campus}/{year}

### /teacher-yearly-lecture-score (teacher_yearly_lecture_score.py)
- GET /api/v1/teacher-yearly-lecture-score/teacher-yearly-lecture-scores/
- POST /api/v1/teacher-yearly-lecture-score/teacher-yearly-lecture-scores/
- PUT /api/v1/teacher-yearly-lecture-score/teacher-yearly-lecture-scores/
- DELETE /api/v1/teacher-yearly-lecture-score/teacher-yearly-lecture-scores/{record_id}
- GET /api/v1/teacher-yearly-lecture-score/teacher-yearly-lecture-scores/{record_id}

### /teacher-yearly-lecture-score (teacher_yearly_lecture_score_summary.py)
- GET /api/v1/teacher-yearly-lecture-score/teacher-yearly-lecture-score-summaries/
- POST /api/v1/teacher-yearly-lecture-score/teacher-yearly-lecture-score-summaries/
- PUT /api/v1/teacher-yearly-lecture-score/teacher-yearly-lecture-score-summaries/
- POST /api/v1/teacher-yearly-lecture-score/teacher-yearly-lecture-score-summaries/upsert-by-year
- GET /api/v1/teacher-yearly-lecture-score/teacher-yearly-lecture-score-summaries/year/{year}
- DELETE /api/v1/teacher-yearly-lecture-score/teacher-yearly-lecture-score-summaries/{record_id}
- GET /api/v1/teacher-yearly-lecture-score/teacher-yearly-lecture-score-summaries/{record_id}

### /teaching-quality (teaching_quality.py)
- (no routes found)

### /training-plan-summary (training_plan_summary.py)
- GET /api/v1/training-plan-summary/
- POST /api/v1/training-plan-summary/
- POST /api/v1/training-plan-summary/batch
- DELETE /api/v1/training-plan-summary/{record_id}
- PUT /api/v1/training-plan-summary/{record_id}

### /violation-stats (violation_stats.py)
- GET /api/v1/violation-stats/violation-monthly

## Teaching Quality API (/api/v1/teaching-quality)

### TQ_campus_recruitment_plan_summary_api (TQ_campus_recruitment_plan_summary_api.py)
- GET /api/v1/teaching-quality/campus-recruitment-plan
- POST /api/v1/teaching-quality/campus-recruitment-plan
- POST /api/v1/teaching-quality/campus-recruitment-plan/save
- GET /api/v1/teaching-quality/campus-recruitment-plan/statistics/summary
- DELETE /api/v1/teaching-quality/campus-recruitment-plan/{recruitment_id}
- GET /api/v1/teaching-quality/campus-recruitment-plan/{recruitment_id}
- PUT /api/v1/teaching-quality/campus-recruitment-plan/{recruitment_id}

### TQ_class_employment_summary_api (TQ_class_employment_summary_api.py)
- GET /api/v1/teaching-quality/qt-class-employment-summary
- POST /api/v1/teaching-quality/qt-class-employment-summary
- GET /api/v1/teaching-quality/qt-class-employment-summary/list
- GET /api/v1/teaching-quality/qt-class-employment-summary/years

### TQactivity_plan_arrangement_api (TQactivity_plan_arrangement_api.py)
- GET /api/v1/teaching-quality/campus-activity-plan
- POST /api/v1/teaching-quality/campus-activity-plan

### TQadult_exam_registration_roster_api (TQadult_exam_registration_roster_api.py)
- GET /api/v1/teaching-quality/adult-exam-registration-roster
- POST /api/v1/teaching-quality/adult-exam-registration-roster

### TQadult_exam_to_register_roster_api (TQadult_exam_to_register_roster_api.py)
- GET /api/v1/teaching-quality/adult-exam-to-register-roster
- POST /api/v1/teaching-quality/adult-exam-to-register-roster

### TQcampus_core_data_summary_api (TQcampus_core_data_summary_api.py)
- GET /api/v1/teaching-quality/

### TQcampus_dormitory_rent_payment_info_api (TQcampus_dormitory_rent_payment_info_api.py)
- GET /api/v1/teaching-quality/campus-dormitory-rent-payment-info
- POST /api/v1/teaching-quality/campus-dormitory-rent-payment-info

### TQcampus_dormitory_statistics_summary_api (TQcampus_dormitory_statistics_summary_api.py)
- GET /api/v1/teaching-quality/campus-dormitory-statistics-summary
- POST /api/v1/teaching-quality/campus-dormitory-statistics-summary
- GET /api/v1/teaching-quality/campus-manager-analysis
- POST /api/v1/teaching-quality/campus-manager-analysis
- PUT /api/v1/teaching-quality/campus-manager-analysis/{year}/{month}

### TQcampus_enrollment_statistics_api (TQcampus_enrollment_statistics_api.py)
- GET /api/v1/teaching-quality/campus-enrollment-statistics
- POST /api/v1/teaching-quality/campus-enrollment-statistics

### TQcampus_enterprise_contract_goal_api (TQcampus_enterprise_contract_goal_api.py)
- GET /api/v1/teaching-quality/campus-enterprise-contract-goals
- POST /api/v1/teaching-quality/campus-enterprise-contract-goals
- GET /api/v1/teaching-quality/campus-enterprise-contract-goals/detail

### TQcampus_female_dormitory_detail_api (TQcampus_female_dormitory_detail_api.py)
- GET /api/v1/teaching-quality/campus-female-dormitory-detail
- POST /api/v1/teaching-quality/campus-female-dormitory-detail

### TQcampus_long_absence_detail_api (TQcampus_long_absence_detail_api.py)
- GET /api/v1/teaching-quality/campus-long-absence-detail
- POST /api/v1/teaching-quality/campus-long-absence-detail

### TQcampus_long_leave_detail_api (TQcampus_long_leave_detail_api.py)
- GET /api/v1/teaching-quality/campus-long-leave-detail
- POST /api/v1/teaching-quality/campus-long-leave-detail

### TQcampus_male_dormitory_detail_api (TQcampus_male_dormitory_detail_api.py)
- GET /api/v1/teaching-quality/campus-male-dormitory-detail
- POST /api/v1/teaching-quality/campus-male-dormitory-detail

### TQcampus_manager_analysis_api (TQcampus_manager_analysis_api.py)
- GET /api/v1/teaching-quality/campus-manager-analysis
- POST /api/v1/teaching-quality/campus-manager-analysis
- PUT /api/v1/teaching-quality/campus-manager-analysis/{year}/{month}

### TQcampus_monthly_class_promotion_goals_results_api (TQcampus_monthly_class_promotion_goals_results_api.py)
- GET /api/v1/teaching-quality/campus-class-promotion-detail
- POST /api/v1/teaching-quality/campus-class-promotion-detail
- POST /api/v1/teaching-quality/campus-class-promotion-detail/
- GET /api/v1/teaching-quality/campus-monthly-class-promotion-goals-results
- POST /api/v1/teaching-quality/campus-monthly-class-promotion-goals-results
- POST /api/v1/teaching-quality/campus-monthly-class-promotion-goals-results/

### TQcampus_monthly_new_stu_stability_detail_api (TQcampus_monthly_new_stu_stability_detail_api.py)
- GET /api/v1/teaching-quality/campus-monthly-new-stu-stability-detail
- POST /api/v1/teaching-quality/campus-monthly-new-stu-stability-detail

### TQcampus_monthly_new_stu_stability_summary_api (TQcampus_monthly_new_stu_stability_summary_api.py)
- GET /api/v1/teaching-quality/campus-monthly-new-stu-stability-summary

### TQcampus_monthly_personal_dormitory_mgmt_api (TQcampus_monthly_personal_dormitory_mgmt_api.py)
- GET /api/v1/teaching-quality/campus-monthly-personal-dormitory-mgmt
- POST /api/v1/teaching-quality/campus-monthly-personal-dormitory-mgmt

### TQcampus_monthly_personal_new_stu_stability_api (TQcampus_monthly_personal_new_stu_stability_api.py)
- GET /api/v1/teaching-quality/campus-monthly-personal-new-stu-stability
- POST /api/v1/teaching-quality/campus-monthly-personal-new-stu-stability

### TQcampus_monthly_personal_promotion_goals_results_api (TQcampus_monthly_personal_promotion_goals_results_api.py)
- GET /api/v1/teaching-quality/campus-monthly-personal-promotion-goals-results
- POST /api/v1/teaching-quality/campus-monthly-personal-promotion-goals-results
- POST /api/v1/teaching-quality/campus-monthly-personal-promotion-goals-results/

### TQcampus_monthly_personal_reputation_enrollment_goals_results_api (TQcampus_monthly_personal_reputation_enrollment_goals_results_api.py)
- GET /api/v1/teaching-quality/campus-monthly-personal-reputation-enrollment-goals-results
- POST /api/v1/teaching-quality/campus-monthly-personal-reputation-enrollment-goals-results

### TQcampus_monthly_personal_stu_movement_api (TQcampus_monthly_personal_stu_movement_api.py)
- GET /api/v1/teaching-quality/campus-monthly-personal-stu-movement
- POST /api/v1/teaching-quality/campus-monthly-personal-stu-movement

### TQcampus_new_stu_arrears_detail_api (TQcampus_new_stu_arrears_detail_api.py)
- GET /api/v1/teaching-quality/campus-new-stu-arrears-detail
- POST /api/v1/teaching-quality/campus-new-stu-arrears-detail

### TQcampus_other_situation_detail_api (TQcampus_other_situation_detail_api.py)
- GET /api/v1/teaching-quality/campus-other-situation-detail
- POST /api/v1/teaching-quality/campus-other-situation-detail

### TQcampus_personal_dormitory_mgmt_summary_api (TQcampus_personal_dormitory_mgmt_summary_api.py)
- GET /api/v1/teaching-quality/campus-personal-dormitory-mgmt-summary
- POST /api/v1/teaching-quality/campus-personal-dormitory-mgmt-summary

### TQcampus_personal_enrollment_statistics_api (TQcampus_personal_enrollment_statistics_api.py)
- GET /api/v1/teaching-quality/campus-personal-enrollment-statistics
- POST /api/v1/teaching-quality/campus-personal-enrollment-statistics

### TQcampus_personal_new_stu_stability_summary_api (TQcampus_personal_new_stu_stability_summary_api.py)
- GET /api/v1/teaching-quality/campus-personal-new-stu-stability-summary

### TQcampus_personal_promotion_goals_results_api (TQcampus_personal_promotion_goals_results_api.py)
- GET /api/v1/teaching-quality/campus-personal-promotion-goals-results

### TQcampus_personal_reputation_enrollment_goals_results_api (TQcampus_personal_reputation_enrollment_goals_results_api.py)
- GET /api/v1/teaching-quality/campus-personal-reputation-enrollment-goals-results
- POST /api/v1/teaching-quality/campus-personal-reputation-enrollment-goals-results/sync

### TQcampus_personal_stu_movement_api (TQcampus_personal_stu_movement_api.py)
- GET /api/v1/teaching-quality/campus-personal-stu-movement

### TQcampus_promotion_plan_summary_api (TQcampus_promotion_plan_summary_api.py)
- GET /api/v1/teaching-quality/campus-promotion-plan-summary

### TQcampus_refund_detail_api (TQcampus_refund_detail_api.py)
- GET /api/v1/teaching-quality/campus-refund-detail
- POST /api/v1/teaching-quality/campus-refund-detail
- GET /api/v1/teaching-quality/campus-refund-students

### TQcampus_reputation_enrollment_goals_results_api (TQcampus_reputation_enrollment_goals_results_api.py)
- GET /api/v1/teaching-quality/campus-reputation-enrollment-goals-results
- POST /api/v1/teaching-quality/campus-reputation-enrollment-goals-results

### TQcampus_stu_movement_summary_api (TQcampus_stu_movement_summary_api.py)
- GET /api/v1/teaching-quality/campus-stu-movement-summary

### TQcampus_suspension_detail_api (TQcampus_suspension_detail_api.py)
- GET /api/v1/teaching-quality/campus-suspension-detail
- POST /api/v1/teaching-quality/campus-suspension-detail

### TQcampus_teacher_ratio_api (TQcampus_teacher_ratio_api.py)
- GET /api/v1/teaching-quality/campus-manager-analysis
- POST /api/v1/teaching-quality/campus-manager-analysis
- PUT /api/v1/teaching-quality/campus-manager-analysis/{year}/{month}
- GET /api/v1/teaching-quality/campus-teacher-ratio
- POST /api/v1/teaching-quality/campus-teacher-ratio

### TQcampus_training_plan_performance_api (TQcampus_training_plan_performance_api.py)
- GET /api/v1/teaching-quality/campus-training-plan-performance
- POST /api/v1/teaching-quality/campus-training-plan-performance

### TQcampus_vacation_students_detail_api (TQcampus_vacation_students_detail_api.py)
- GET /api/v1/teaching-quality/campus-vacation-students-detail
- POST /api/v1/teaching-quality/campus-vacation-students-detail

### TQclass_activity_plan_api (TQclass_activity_plan_api.py)
- GET /api/v1/teaching-quality/class-activity-plan
- POST /api/v1/teaching-quality/class-activity-plan

### TQclass_attendance_api (TQclass_attendance_api.py)
- GET /api/v1/teaching-quality/class-attendance
- POST /api/v1/teaching-quality/class-attendance

### TQclass_committee_meeting_status_api (TQclass_committee_meeting_status_api.py)
- GET /api/v1/teaching-quality/class-committee-meeting-status
- POST /api/v1/teaching-quality/class-committee-meeting-status

### TQclass_employment_info_api (TQclass_employment_info_api.py)
- GET /api/v1/teaching-quality/qt-class-employment-info
- POST /api/v1/teaching-quality/qt-class-employment-info

### TQclass_employment_period_plan_supervision_api (TQclass_employment_period_plan_supervision_api.py)
- GET /api/v1/teaching-quality/class-employment-period-plan-supervision
- POST /api/v1/teaching-quality/class-employment-period-plan-supervision

### TQclass_file_record_api (TQclass_file_record_api.py)
- GET /api/v1/teaching-quality/class-file
- POST /api/v1/teaching-quality/class-file
- GET /api/v1/teaching-quality/class-file/search-students

### TQclass_intensify_plan_supervision_api (TQclass_intensify_plan_supervision_api.py)
- GET /api/v1/teaching-quality/class-intensify-plan-supervision
- POST /api/v1/teaching-quality/class-intensify-plan-supervision

### TQclass_list_api (TQclass_list_api.py)
- GET /api/v1/teaching-quality/class-list
- POST /api/v1/teaching-quality/class-list
- DELETE /api/v1/teaching-quality/class-list/{class_id}
- PUT /api/v1/teaching-quality/class-list/{class_id}

### TQclass_meeting_status_api (TQclass_meeting_status_api.py)
- GET /api/v1/teaching-quality/class-meeting-status
- POST /api/v1/teaching-quality/class-meeting-status

### TQclass_onboarding_plan_supervision_api (TQclass_onboarding_plan_supervision_api.py)
- GET /api/v1/teaching-quality/class-onboarding-plan-supervision
- POST /api/v1/teaching-quality/class-onboarding-plan-supervision

### TQclass_pressure_interview_score_api (TQclass_pressure_interview_score_api.py)
- GET /api/v1/teaching-quality/class-pressure-interview-score
- POST /api/v1/teaching-quality/class-pressure-interview-score

### TQclass_thousand_score_api (TQclass_thousand_score_api.py)
- GET /api/v1/teaching-quality/thousand-score
- POST /api/v1/teaching-quality/thousand-score

### TQcot_exam_score_api (TQcot_exam_score_api.py)
- GET /api/v1/teaching-quality/cot-exam-score
- POST /api/v1/teaching-quality/cot-exam-score

### TQculture_exam_plan_api (TQculture_exam_plan_api.py)
- GET /api/v1/teaching-quality/culture-exam-plan
- POST /api/v1/teaching-quality/culture-exam-plan

### TQculture_presentation_plan_api (TQculture_presentation_plan_api.py)
- DELETE /api/v1/teaching-quality/culture-presentation-plan
- GET /api/v1/teaching-quality/culture-presentation-plan
- POST /api/v1/teaching-quality/culture-presentation-plan
- PUT /api/v1/teaching-quality/culture-presentation-plan

### TQdaily_new_student_schedule_api (TQdaily_new_student_schedule_api.py)
- GET /api/v1/teaching-quality/daily-new-student-schedule
- POST /api/v1/teaching-quality/daily-new-student-schedule

### TQdormitory_self_check_monthly_api (TQdormitory_self_check_monthly_api.py)
- GET /api/v1/teaching-quality/dormitory-self-check-monthly
- POST /api/v1/teaching-quality/dormitory-self-check-monthly

### TQemployee_function_analysis_api (TQemployee_function_analysis_api.py)
- GET /api/v1/teaching-quality/employee-function-ability
- POST /api/v1/teaching-quality/employee-function-ability
- GET /api/v1/teaching-quality/employee-function-business
- POST /api/v1/teaching-quality/employee-function-business

### TQemployee_interview_api (TQemployee_interview_api.py)
- GET /api/v1/teaching-quality/employee-interview
- POST /api/v1/teaching-quality/employee-interview

### TQemployment_star_api (TQemployment_star_api.py)
- GET /api/v1/teaching-quality/qt-employment-stars
- GET /api/v1/teaching-quality/qt-employment-stars/stats

### TQenterprise_contract_api (TQenterprise_contract_api.py)
- GET /api/v1/teaching-quality/campus-contracts-summary
- GET /api/v1/teaching-quality/homeroom-contracts
- POST /api/v1/teaching-quality/homeroom-contracts
- DELETE /api/v1/teaching-quality/homeroom-contracts/{record_id}
- GET /api/v1/teaching-quality/homeroom-contracts/{record_id}
- PUT /api/v1/teaching-quality/homeroom-contracts/{record_id}
- GET /api/v1/teaching-quality/personal-contracts-summary

### TQevening_self_study_attendance_api (TQevening_self_study_attendance_api.py)
- GET /api/v1/teaching-quality/evening-self-study-attendance
- POST /api/v1/teaching-quality/evening-self-study-attendance

### TQfee_reminder_api (TQfee_reminder_api.py)
- GET /api/v1/teaching-quality/fee-reminder
- POST /api/v1/teaching-quality/fee-reminder

### TQgraduate_interview_record_api (TQgraduate_interview_record_api.py)
- GET /api/v1/teaching-quality/graduate-interview-record
- POST /api/v1/teaching-quality/graduate-interview-record

### TQhomeroom_daily_work_api (TQhomeroom_daily_work_api.py)
- GET /api/v1/teaching-quality/homeroom-daily-work
- POST /api/v1/teaching-quality/homeroom-daily-work
- GET /api/v1/teaching-quality/homeroom-daily-work/group/{group_id}
- GET /api/v1/teaching-quality/homeroom-daily-work/remark
- POST /api/v1/teaching-quality/homeroom-daily-work/remark
- DELETE /api/v1/teaching-quality/homeroom-daily-work/{group_id}

### TQhomeroom_teacher_standardization_api (TQhomeroom_teacher_standardization_api.py)
- GET /api/v1/teaching-quality/homeroom-standardization
- POST /api/v1/teaching-quality/homeroom-standardization
- GET /api/v1/teaching-quality/homeroom-standardization/by-homeroom-and-date
- GET /api/v1/teaching-quality/homeroom-standardization/homeroom-teachers

### TQhomework_api (TQhomework_api.py)
- GET /api/v1/teaching-quality/homework
- POST /api/v1/teaching-quality/homework

### TQmajor_exam_score_api (TQmajor_exam_score_api.py)
- GET /api/v1/teaching-quality/major-exam-score
- POST /api/v1/teaching-quality/major-exam-score

### TQmanager_kpi_plan_api (TQmanager_kpi_plan_api.py)
- GET /api/v1/teaching-quality/manager-kpi
- POST /api/v1/teaching-quality/manager-kpi

### TQmeeting_record_api (TQmeeting_record_api.py)
- GET /api/v1/teaching-quality/meeting-record
- POST /api/v1/teaching-quality/meeting-record

### TQmgnt_contract_goals_results_api (TQmgnt_contract_goals_results_api.py)
- GET /api/v1/teaching-quality/mgnt-contract-goals-results

### TQmgnt_core_data_summary_api (TQmgnt_core_data_summary_api.py)
- GET /api/v1/teaching-quality/mgnt-core-data-summary

### TQmgnt_dormitory_statistics_api (TQmgnt_dormitory_statistics_api.py)
- GET /api/v1/teaching-quality/mgnt-dormitory-statistics

### TQmgnt_employment_goals_results_api (TQmgnt_employment_goals_results_api.py)
- GET /api/v1/teaching-quality/mgnt-employment-goals-results
- POST /api/v1/teaching-quality/mgnt-employment-goals-results

### TQmgnt_enrollment_statistics_api (TQmgnt_enrollment_statistics_api.py)
- GET /api/v1/teaching-quality/mgnt-enrollment-statistics

### TQmgnt_new_stu_stability_summary_api (TQmgnt_new_stu_stability_summary_api.py)
- GET /api/v1/teaching-quality/mgnt-new-stu-stability-summary

### TQmgnt_promotion_plan_api (TQmgnt_promotion_plan_api.py)
- GET /api/v1/teaching-quality/mgnt-promotion-plan

### TQmgnt_reputation_enrollment_goals_results_api (TQmgnt_reputation_enrollment_goals_results_api.py)
- GET /api/v1/teaching-quality/mgnt-reputation-enrollment-goals-results

### TQmgnt_student_fluctuation_api (TQmgnt_student_fluctuation_api.py)
- GET /api/v1/teaching-quality/mgnt-student-fluctuation

### TQopen_university_registration_roster_api (TQopen_university_registration_roster_api.py)
- GET /api/v1/teaching-quality/open-university-registration-roster
- POST /api/v1/teaching-quality/open-university-registration-roster

### TQopen_university_to_register_roster_api (TQopen_university_to_register_roster_api.py)
- GET /api/v1/teaching-quality/open-university-to-register-roster
- POST /api/v1/teaching-quality/open-university-to-register-roster

### TQother_higher_education_registration_roster_api (TQother_higher_education_registration_roster_api.py)
- GET /api/v1/teaching-quality/other-higher-education-registration-roster
- POST /api/v1/teaching-quality/other-higher-education-registration-roster

### TQother_higher_education_to_register_roster_api (TQother_higher_education_to_register_roster_api.py)
- GET /api/v1/teaching-quality/other-higher-education-to-register-roster
- POST /api/v1/teaching-quality/other-higher-education-to-register-roster

### TQother_secondary_registration_roster_api (TQother_secondary_registration_roster_api.py)
- GET /api/v1/teaching-quality/other-secondary-registration-roster
- POST /api/v1/teaching-quality/other-secondary-registration-roster

### TQother_secondary_to_register_roster_api (TQother_secondary_to_register_roster_api.py)
- GET /api/v1/teaching-quality/other-secondary-to-register-roster
- POST /api/v1/teaching-quality/other-secondary-to-register-roster

### TQparent_interview_record_api (TQparent_interview_record_api.py)
- GET /api/v1/teaching-quality/parent-interview-record
- POST /api/v1/teaching-quality/parent-interview-record

### TQpromotion_interview_api (TQpromotion_interview_api.py)
- GET /api/v1/teaching-quality/promotion-interview
- POST /api/v1/teaching-quality/promotion-interview

### TQpromotion_plan_api (TQpromotion_plan_api.py)
- GET /api/v1/teaching-quality/promotion-plan
- POST /api/v1/teaching-quality/promotion-plan

### TQpromotion_virtual_class_api (TQpromotion_virtual_class_api.py)
- GET /api/v1/teaching-quality/region-summary
- GET /api/v1/teaching-quality/virtual-classes
- POST /api/v1/teaching-quality/virtual-classes
- PUT /api/v1/teaching-quality/virtual-classes/{id}
- GET /api/v1/teaching-quality/virtual-classes/{id}/students
- POST /api/v1/teaching-quality/virtual-classes/{id}/students
- DELETE /api/v1/teaching-quality/virtual-classes/{id}/students/{studentKey}

### TQquality_training_api (TQquality_training_api.py)
- GET /api/v1/teaching-quality/quality-training
- POST /api/v1/teaching-quality/quality-training

### TQreputation_keypoint_summary_api (TQreputation_keypoint_summary_api.py)
- GET /api/v1/teaching-quality/reputation-keypoint-summary
- POST /api/v1/teaching-quality/reputation-keypoint-summary

### TQreputation_keypoint_yearly_api (TQreputation_keypoint_yearly_api.py)
- GET /api/v1/teaching-quality/reputation-keypoint-yearly
- POST /api/v1/teaching-quality/reputation-keypoint-yearly

### TQreputation_registration_detail_api (TQreputation_registration_detail_api.py)
- GET /api/v1/teaching-quality/reputation-registration-detail
- POST /api/v1/teaching-quality/reputation-registration-detail

### TQreputation_self_check_api (TQreputation_self_check_api.py)
- GET /api/v1/teaching-quality/reputation-self-check
- POST /api/v1/teaching-quality/reputation-self-check

### TQsalary_estimate_api (TQsalary_estimate_api.py)
- GET /api/v1/teaching-quality/qt-salary-estimate
- POST /api/v1/teaching-quality/qt-salary-estimate

### TQsecondary_1year_registration_roster_api (TQsecondary_1year_registration_roster_api.py)
- GET /api/v1/teaching-quality/secondary-1year-registration-roster
- POST /api/v1/teaching-quality/secondary-1year-registration-roster

### TQsecondary_1year_to_register_roster_api (TQsecondary_1year_to_register_roster_api.py)
- GET /api/v1/teaching-quality/secondary-1year-to-register-roster
- POST /api/v1/teaching-quality/secondary-1year-to-register-roster

### TQsecondary_3year_registration_roster_api (TQsecondary_3year_registration_roster_api.py)
- GET /api/v1/teaching-quality/secondary-3year-registration-roster
- POST /api/v1/teaching-quality/secondary-3year-registration-roster

### TQsecondary_3year_to_register_roster_api (TQsecondary_3year_to_register_roster_api.py)
- GET /api/v1/teaching-quality/secondary-3year-to-register-roster
- POST /api/v1/teaching-quality/secondary-3year-to-register-roster

### TQself_study_signin_api (TQself_study_signin_api.py)
- GET /api/v1/teaching-quality/self-study-signin
- POST /api/v1/teaching-quality/self-study-signin

### TQspeech_score_api (TQspeech_score_api.py)
- GET /api/v1/teaching-quality/speech-score
- POST /api/v1/teaching-quality/speech-score

### TQstudent_interview_record_api (TQstudent_interview_record_api.py)
- GET /api/v1/teaching-quality/student-interview-record
- POST /api/v1/teaching-quality/student-interview-record

### TQteacher_employment_summary_api (TQteacher_employment_summary_api.py)
- GET /api/v1/teaching-quality/qt-teacher-employment-summary
- GET /api/v1/teaching-quality/qt-teacher-employment-summary/stats

### TQteacher_kpi_plan_api (TQteacher_kpi_plan_api.py)
- GET /api/v1/teaching-quality/teacher-kpi
- POST /api/v1/teaching-quality/teacher-kpi

### TQtraining_plan_performance_mgnt_api (TQtraining_plan_performance_mgnt_api.py)
- GET /api/v1/teaching-quality/campus-manager-analysis
- POST /api/v1/teaching-quality/campus-manager-analysis
- PUT /api/v1/teaching-quality/campus-manager-analysis/{year}/{month}
- GET /api/v1/teaching-quality/training-plan-performance-mgnt
- POST /api/v1/teaching-quality/training-plan-performance-mgnt
