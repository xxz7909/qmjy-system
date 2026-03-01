"""
将要访问的 URL 路径列表（每行一个）。
注意：这些是相对路径，会拼接到 http://localhost:5173 后面。
如需添加/删除路径，直接在这个三引号字符串中编辑即可。
"""
PATHS_TEXT = r"""
/A-teach-quality/A-campus/02-10manager-analysis
/A-teach-quality/A-campus/02-dormitory-summary
/A-teach-quality/A-campus/02-sheet3-contract-summary
/A-teach-quality/A-campus/03-01class-employment-summary
/A-teach-quality/A-campus/03-2employment-star
/A-teach-quality/A-campus/08-01-08dormitory-statistics
/A-teach-quality/A-campus/08-3monthly-personal-dormitory-management
/A-teach-quality/A-campus/10-class-employment-detail
/A-teach-quality/A-campus/13-class-archive
/A-teach-quality/A-campus/15-class-situation
/A-teach-quality/A-campus/20-activity-plan
/A-teach-quality/A-campus/XJ-003-class-pressure-interview
/A-teach-quality/A-campus/dormitory-statistics-monthly
/A-teach-quality/A-mgnt/02-01campus-core-data-summary
/A-teach-quality/A-mgnt/02-08-dormitory-management
/A-teach-quality/campus-dashboard
/A-teach-quality/enrollment-plan
/A-teach-quality/management-center
/A-teach-quality/mgnt/1-core-summary
/A-teach-quality/mgnt/10-manager-analysis
/A-teach-quality/mgnt/11-training-plan-performance
/A-teach-quality/mgnt/12-teacher-staffing-ratio
/A-teach-quality/mgnt/13-recruitment-summary
/A-teach-quality/mgnt/2-employment-summary
/A-teach-quality/mgnt/3-contract-signing-summary
/A-teach-quality/mgnt/4-reputation-enrollment-summary
/A-teach-quality/mgnt/5-new-student-stability
/A-teach-quality/mgnt/6-promotion-plan
/A-teach-quality/mgnt/7-student-fluctuation
/A-teach-quality/mgnt/8-dormitory-statistics
/A-teach-quality/mgnt/9-enrollment-statistics
/A-teach-quality/teaching-quality
/Dashboard
/academic/AcademicEmploymentOutcome
/academic/AcademicKPI
/academic/AcademicReputationStats
/academic/AcademicSchedule
/academic/AcademicSummaryTable
/academic/HomeworkPassRate
/academic/HomeworkSubmission
/academic/InstructorPerformance
/academic/academic-manager/1employment/2-class-project-plan
/academic/academic-manager/1employment/3-salary-prediction
/academic/academic-manager/1employment/class-employment-infoTable
/academic/academic-manager/2reputation/031-reputation-self-check
/academic/academic-manager/2reputation/032-reputation-summary
/academic/academic-manager/2reputation/3-reputation-details
/academic/academic-manager/3stability/05-1-new-student-outstanding-fees
/academic/academic-manager/3stability/05-4-new-student-monthly-stability-detail
/academic/academic-manager/4management-forms/1-teacher-kpi-assessment
/academic/academic-manager/4management-forms/2-teacher-kpi-result-table
/academic/academic-manager/4management-forms/3-employment-reward-amount
/academic/academic-manager/4management-forms/4-teacher-hour-stats
/academic/academic-manager/4management-forms/4-teacher-hour-summary
/academic/academic-manager/4management-forms/5-monthly-hour-stats
/academic/academic-manager/4management-forms/6-student-interview-table
/academic/academic-manager/4management-forms/7-daily-work-summary
/academic/academic-manager/4management-forms/8-teacher-exam-pass-rate
/academic/academic-manager/4management-forms/8-teacher-exam-tab
/academic/academic-manager/4management-forms/8-teacher-function-analysis
/academic/academic-manager/4management-forms/8-teacher-homework-tab
/academic/academic-manager/4management-forms/8-teacher-project-tab
/academic/academic-manager/4management-forms/8-teacher-satisfaction-tab
/academic/academic-manager/4management-forms/8-teacher-superior-audit-tab
/academic/academic-manager/4management-forms/8-teacher-violation-tab
/academic/campus/002-employment-summary
/academic/campus/campusClassEmploymentInfo
/academic/campus/reputation-registration
/academic/campus/summary/002-employment-summary
/academic/campus/summary/005-onboarding-offboarding/LegacyTable
/academic/campus/summary/005-onboarding-offboarding
/academic/campus/summary/1-core-data-summary
/academic/campus/summary/2
/academic/campus/summary/3
/academic/campus/summary/4
/academic/campus/summary/5
/academic/campus/summary/8-staff-function-analysis
/academic/campus/summary/A-campus-backend-employment-summary/class-summary
/academic/campus/summary/A-campus-backend-employment-summary/star-summary
/academic/campus/summary/A-campus-backend-employment-summary/teacher-summary
/academic/campus/summary/B-campus-reputaion-stats/1monthly-goals
/academic/campus/summary/B-campus-reputaion-stats/2personal-goals
/academic/campus/summary/B-campus-reputaion-stats/3monthly-personal
/academic/campus/summary/C-stu-stability/1-student-stability-monthly
/academic/campus/summary/C-stu-stability/2-student-stability-personal
/academic/campus/summary/C-stu-stability/3-student-stability-personal-monthly
/academic/campus/summary/D-staff-function-analysis/1-staff-function-analysis
/academic/campus/summary/D-staff-function-analysis/2-staff-performance-summary
/academic/campus/summary/D-staff-function-analysis/3-staff-monthly-performance
/academic/core-data/001-core-summary
/academic/core-data/001-core-summary
/academic/core-data/002-employment-summary
/academic/core-data/002-employment-summary
/academic/core-data/003-enrollment-summary/EnrollmentForm
/academic/core-data/003-enrollment-summary/EnrollmentTable
/academic/core-data/003-enrollment-summary
/academic/core-data/003-enrollment-summary
/academic/core-data/004-student-stability
/academic/core-data/004-student-stability
/academic/core-data/005-onboarding-offboarding
/academic/core-data/005-onboarding-offboarding
/academic/core-data/006-training-summary
/academic/core-data/006-training-summary
/academic/core-data/008-network-survey
/academic/core-data/008-network-survey
/academic/core-data/009-enterprise-survey
/academic/core-data/009-enterprise-survey
/academic/core-data/010-position-analysis
/academic/core-data/010-position-analysis
/academic/core-data/011-courseware-writing
/academic/core-data/011-courseware-writing
/academic/core-data/012-questionbank-writing
/academic/core-data/012-questionbank-writing
/academic/core-data/013-reputation-registration
/academic/core-data/013-teacher-staffing-ratio
/academic/core-data/014-manager-analysis
/academic/core-data/014-student-stability-monthly
/academic/core-data/015-student-stability-personal
/academic/core-data/016-class-employment-detail
/academic/core-data/017-class-employment-summary
/academic/core-data/018-class-project-plan
/academic/core-data/019-student-salary-estimation
/academic/core-data/020-course-schedule
/academic/core-data/021-assignment-grades
/academic/core-data/022-exam-scores
/academic/core-data/023-project-defense
/academic/core-data/024-interview-evaluation
/academic/core-data/025-satisfaction-scores
/academic/core-data/026-satisfaction-yearly-summary
/academic/core-data/027-satisfaction-survey
/academic/core-data/028-class-evaluation
/academic/core-data/029-class-evaluation-complete
/academic/core-data/030-class-evaluation-v16
/academic/core-data/031-reputation-self-check
/academic/core-data/032-reputation-summary
/academic/core-data/033-student-interview-table
/academic/core-data/034-teacher-kpi-plan
/academic/core-data/035-teacher-reward-punishment
/academic/core-data/036-student-interview-modal
/academic/core-data/037-teacher-class-hour-summary
/academic/core-data/038-monthly-class-hour-statistics
/academic/core-data/039-daily-work-summary
/academic/core-data/040-teacher-exam-pass-rate
/academic/core-data/ShortcutPage
/academic/core-data
/academic/core-data/shared/CampusSelector
/academic/core-data/staff-performance-summary
/academic/core-data/staffMonthlyPerformance
/academic/culture/1-culture-presentation-plan
/academic/culture/2-culture-exam-plan
/academic/management-center
/academic/mgnt/1-core-summary
/academic/mgnt/10-enterprise-survey
/academic/mgnt/11-position-analysis/details
/academic/mgnt/11-position-analysis
/academic/mgnt/12-courseware-writing
/academic/mgnt/13-questionbank-writing
/academic/mgnt/14-manager-evaluation
/academic/mgnt/2-employment-summary
/academic/mgnt/3-enrollment-summary
/academic/mgnt/4-student-stability
/academic/mgnt/5-teacher-staffing-ratio
/academic/mgnt/6-onboarding-offboarding
/academic/mgnt/7-training-summary
/academic/mgnt/8-manager-analysis
/academic/mgnt/9-network-survey
/academic/mgnt/campus-level/1-campus-core-summary
/academic/mgnt/campus-level/10-position-analysis
/academic/mgnt/campus-level/11-courseware-writing
/academic/mgnt/campus-level/12-questionbank-writing
/academic/mgnt/campus-level/2-employment-goals-results
/academic/mgnt/campus-level/3-reputation-enrollment-goals-results
/academic/mgnt/campus-level/4-student-stability
/academic/mgnt/campus-level/5-teacher-staffing-ratio/teacher-staffing-ratio
/academic/mgnt/campus-level/6-onboarding-offboarding
/academic/mgnt/campus-level/7-training-summary/training-summary
/academic/mgnt/campus-level/8-academic-network-survey-summary
/academic/mgnt/campus-level/9-enterprise-survey-summary
/academic/others/100-4-student-stability
/academic/others/100-enrollment-summary/EnrollmentForm
/academic/others/100-enrollment-summary/EnrollmentTable
/academic/others/100-enrollment-summary
/academic/others/1009-employment-class-summary
/academic/others/1010-employment-star-summary
/academic/others/1011-employment-teacher-summary
/academic/others/reputation-enrollment
/academic/teacher/1-homework-grade-register
/academic/teacher/2-exam-grade-register
/academic/teacher/3-project-grade-register
/academic/teacher/4-student-satisfaction
/academic/teacher/5-student-satisfaction-survey
/academic/teacher/6-lecture-observation-score
/academic/teacher/7-yearly-lecture-scores
/academic/teacher/8-lecture-monthly-score
/academic/teacher/9-stress-interview-scores
/academic/teacher/TeacherManagement
/academic/teacher/daily-work
/academic/teacher/employment-stars
/academic/teacher/employment-summaries
/academic/teacher/employment-tracking
/academic/teacher/faculty-ratio
/academic/teacher/function-analysis
/academic/teacher/kpi
/academic/teacher/manager-evaluation
/academic/teacher/meeting-record
/academic/teacher/project-scores-horizontal
/academic/teacher/staff-function-analysis
/academic/teacher/staff-monthly-stats
/academic/teacher/staff-performance-summary
/academic/teacher/standardization-check
/academic/teacher/student-interview
/academic/teacher/student-stability-tracking
/academic/teacher/teaching-activity-plan
/auth/Login
/campus/CampusInfo
/campus/academic
/campus/class-employment-info
/campus/class-promotion-detail
/campus/class-thousand-points
/campus/contract-goals-results
/campus/contract-signing-summary
/campus/corporate-culture
/campus/employment-goals-results
/campus/employment-goals-results
/campus/employment-period-plan
/campus/employment-summary
/campus/enrollment-statistics
/campus/enrollment-summary
/campus/fluctuation-summary
/campus/intensification-period-plan
/campus/interview-record
/campus/leave-of-absence-detail
/campus/management-data/employee-function-analysis
/campus/management-data/employee-interview
/campus/management-data/employee-kpi-plan
/campus/management-data/homeroom-teacher-daily-work
/campus/management-data/homeroom-teacher-standardization
/campus/management-data
/campus/management-data/meeting-record
/campus/monthly-class-promotion-target
/campus/monthly-new-student-stability-detail
/campus/monthly-personal-promotion-target
/campus/monthly-personal-reputation-enrollment
/campus/monthly-personal-student-fluctuation
/campus/new-student-stability
/campus/new-student-stability-main
/campus/new-student-stability-monthly-personal
/campus/new-student-stability-personal
/campus/outstanding-fees-detail
/campus/personal-contract-signing
/campus/personal-dormitory-management
/campus/personal-enrollment-statistics
/campus/personal-promotion-target
/campus/personal-reputation-enrollment
/campus/personal-student-fluctuation
/campus/promotion-education
/campus/promotion-plan
/campus/promotion-summary
/campus/recruitment-summary
/campus/refund-detail
/campus/reputation-enrollment
/campus/reputation-enrollment-goals-results
/campus/reputation-enrollment-key-points
/campus/reputation-enrollment-plan-statistics
/campus/reputation-enrollment-registration
/campus/reputation-summary
/campus/stability-summary
/campus/student-fluctuation
/campus/student-movement
/campus/student-status
/campus/teacher-contract-signing
/campus/teacher-employment-summary
/campus/teacher-ratio
/campus/teaching-quality-summary
/campus/training-plan
/consulting/ConsultingRegister
/consulting/ConsultingStats
/consulting/ConsultingType
/core-data-2/dormitory-statistics
/core-data-2/enrollment-statistics
/core-data-2/promotion-plan
/core-data-2/student-movement
/core-data-2/teaching-quality-employment-goals-results
/core-data-2/teaching-quality-new-student-stability
/core-data-2/teaching-quality-reputation-enrollment
/dormitory-management
/management-center/core-data-summary
/management-center/employment-summary
/management-center/teaching-quality
/manager-function-analysis
/market/MarketDaily
/market/MarketStatistics
/market/MarketSummary
/market/PartnerManagement
/quality/core-data/013-teacher-staffing-ratio
/quality/mgnt/013-teacher-staffing-ratio
/recruitment-plan-summary
/service/DailyWork
/service/DormitoryManagement
/service/EmployeeInterview
/service/EmploymentInfo
/service/EmploymentStar
/service/EmploymentStats
/service/EmploymentSummary
/service/EmploymentSummaryTable
/service/EnrollmentArchive
/service/MeetingRecord
/service/NewStudentArrangement
/service/SalaryEstimation
/service/StandardizationCheck
/service/StressInterview
/service/StudentProfile
/service/StudentProfileInput
/service/StudentStatus
/service/TeacherEmployment
/student-fluctuation
/student-status
/teacher-staffing-ratio
/teaching-quality/adult-education-registration
/teaching-quality/core-data/001-teaching-quality-summary
/teaching-quality/core-data/002-backend-employment-goals-results
/teaching-quality/core-data/003-enterprise-contract-goals-results
/teaching-quality/core-data/004-reputation-enrollment-goals-results
/teaching-quality/core-data/005-new-student-stability
/teaching-quality/core-data/006-enrollment-plan
/teaching-quality/core-data/007-student-fluctuation
/teaching-quality/core-data/008-dormitory-management
/teaching-quality/core-data/009-student-status
/teaching-quality/core-data/010-manager-function-analysis
/teaching-quality/core-data/011-training-plan-performance
/teaching-quality/core-data/012-teacher-staffing-ratio
/teaching-quality/core-data/013-recruitment-plan-summary
/teaching-quality/core-data
/teaching-quality/dormitory-rental-payment
/teaching-quality/female-dormitory-detail
/teaching-quality/holiday-student-detail
/teaching-quality
/teaching-quality/long-term-absence-detail
/teaching-quality/long-term-leave-detail
/teaching-quality/male-dormitory-detail
/teaching-quality/open-university-registration
/teaching-quality/other-higher-education-registration
/teaching-quality/other-secondary-education-registration
/teaching-quality/other-situation-detail
/teaching-quality/secondary-school-registration-one-year
/teaching-quality/secondary-school-registration
/training-plan-performance
"""

import sys
from typing import List, Tuple


BASE = "http://localhost:5173"
OUTPUT_FILE = "headlines.txt"
# 为避免查看器误判编码导致中文乱码（如显示成 "æ¸ç¾..."），
# 默认使用 UTF-8 带 BOM，可通过 --encoding 覆盖。
OUTPUT_ENCODING = "GBK"
# 当目标编码不支持某些字符（如 Emoji）时，如何处理：
#   - "strict": 遇到不可编码字符报错（当前你遇到的错误）
#   - "replace": 用问号/替代符替换不可编码字符（推荐在 GBK 下使用）
#   - "ignore": 直接丢弃不可编码字符
OUTPUT_ERRORS = "replace"


def parse_paths(text: str) -> List[str]:
    paths: List[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        # 允许用户未来在列表中加注释
        if line.startswith("#"):
            continue
        paths.append(line)
    return paths


def to_url(path: str) -> str:
    p = path.strip()
    if p.startswith("http://") or p.startswith("https://"):
        return p
    if p.startswith("/"):
        return f"{BASE}{p}"
    return f"{BASE}/{p}"


def extract_with_playwright(urls: List[str]) -> List[Tuple[str, str]]:
    from playwright.sync_api import sync_playwright

    results: List[Tuple[str, str]] = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        for url in urls:
            title = ""
            try:
                page.goto(url, wait_until="networkidle", timeout=30000)
                # 1) 优先抓取 Ant Design 卡片/页头标题
                #    .ant-card-head-title, .ant-page-header-heading-title
                try:
                    page.wait_for_selector(
                        ".ant-card-head-title, .ant-page-header-heading-title",
                        timeout=5000,
                    )
                except Exception:
                    pass

                handle = page.query_selector(
                    ".ant-card-head-title, .ant-page-header-heading-title"
                )
                if handle:
                    title = (handle.inner_text() or "").strip()

                # 2) 其次取 h1~h5 中第一个可见元素
                if not title:
                    handle = page.query_selector("h1, h2, h3, h4, h5")
                    if handle:
                        title = (handle.inner_text() or "").strip()
                # 兜底取 <title>
                if not title:
                    title = (page.title() or "").strip()
                if not title:
                    title = "(no h1–h5 or <title> found)"
            except Exception as e:
                title = f"(error: {e})"
            results.append((url, title))
        browser.close()
    return results


def extract_with_requests(urls: List[str]) -> List[Tuple[str, str]]:
    # 仅用于没有安装 playwright 的兜底；对需要 JS 渲染的页面可能抓不到标题
    import requests
    from bs4 import BeautifulSoup  # type: ignore

    results: List[Tuple[str, str]] = []
    for url in urls:
        title = ""
        try:
            r = requests.get(url, timeout=15)
            r.raise_for_status()
            soup = BeautifulSoup(r.text, "html.parser")
            # 1) 尝试 Ant Design 标题
            ant = soup.select_one(
                ".ant-card-head-title, .ant-page-header-heading-title"
            )
            if ant and ant.get_text(strip=True):
                title = ant.get_text(strip=True)
            # 2) 再尝试 h1~h5
            if not title:
                h = soup.find(["h1", "h2", "h3", "h4", "h5"])  # type: ignore
                if h and h.get_text(strip=True):
                    title = h.get_text(strip=True)
            if not title:
                t = soup.find("title")
                if t and t.get_text(strip=True):
                    title = t.get_text(strip=True)
            if not title:
                title = "(no h1–h5 or <title> found)"
        except Exception as e:
            title = f"(error: {e})"
        results.append((url, title))
    return results


def main() -> int:
    # 允许通过命令行覆盖输出路径与编码
    # 示例：python3 scripts/getHeadline.py --output scripts/headlines.txt --encoding utf-8
    out_file = OUTPUT_FILE
    out_encoding = OUTPUT_ENCODING
    out_errors = OUTPUT_ERRORS
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == "--output" and i + 1 < len(args):
            out_file = args[i + 1]
            i += 2
            continue
        if args[i] == "--encoding" and i + 1 < len(args):
            out_encoding = args[i + 1]
            i += 2
            continue
        if args[i] == "--errors" and i + 1 < len(args):
            out_errors = args[i + 1]
            i += 2
            continue
        i += 1
    raw_paths = parse_paths(PATHS_TEXT)
    urls = [to_url(p) for p in raw_paths]

    # 优先使用 Playwright 渲染页面获取标题
    try:
        results = extract_with_playwright(urls)
    except Exception:
        # 回退到 requests + BeautifulSoup
        try:
            results = extract_with_requests(urls)
        except Exception as e:
            sys.stderr.write(
                f"无法获取标题，缺少依赖或网络异常：{e}\n"
            )
            return 1

    # 写入输出文件：每条记录两行：URL 和 标题
    with open(out_file, "w", encoding=out_encoding, errors=out_errors, newline="\n") as f:
        for url, title in results:
            f.write(url + "\n")
            f.write(title + "\n")

    print(
        f"已写入 {len(results)} 条结果到 {out_file} (encoding={out_encoding}, errors={out_errors})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
