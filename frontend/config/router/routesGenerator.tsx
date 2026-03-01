/**
 * 路由生成器
 * 从配置生成路由定义
 */
import React, { Suspense } from 'react'
import type { RouteObject } from 'react-router-dom'
import { STANDALONE_ROUTES } from './routes'
import { CoreDataPage, getRouteComponent } from './routeComponents'
import AppRouteError from '../../components/error/AppRouteError'
import AuthGuard from '../../components/auth/AuthGuard'
import PermissionGuard from '../../components/auth/PermissionGuard'
import MainLayout from '../../components/layout/MainLayout'
import MobileLayout from '../../components/layout/MobileLayout'
import { DesktopGuard, MobileGuard } from '../../components/layout/MobileRedirect'
import { lazyWithRetry } from '../../utils/lazyWithRetry'
import NotFoundPage from '../../pages/error/NotFoundPage'

// 加载中组件
const LoadingSpinner = () => {
  return (
    <div
      style={{
        display: 'flex',
        justifyContent: 'center',
        alignItems: 'center',
        height: '200px',
      }}
    >
      <div>加载中...</div>
    </div>
  )
}

// 懒加载页面组件
const Login = lazyWithRetry(() => import('../../pages/auth/Login'))
const CampusInfo = lazyWithRetry(() => import('../../pages/campus/CampusInfo'))

// 市场模块
const MarketDaily = lazyWithRetry(() => import('../../pages/market/MarketDaily'))
const MarketSummary = lazyWithRetry(() => import('../../pages/market/MarketSummary'))
const MarketStatistics = lazyWithRetry(() => import('../../pages/market/MarketStatistics'))
const PartnerManagement = lazyWithRetry(() => import('../../pages/market/PartnerManagement'))
const AccountSentimentPage = lazyWithRetry(
  () => import('../../pages/market/19-market-dept-campus-newmedia-account-sentiment-register'),
)
const MeetingRecordPage = lazyWithRetry(
  () => import('../../pages/market/18-market-dept-meeting-record'),
)

const MarketingMonthlyDataPage = lazyWithRetry(
  () => import('../../pages/market/2-market-monthly-data/TAB-index'),
)

const MarketYearlySummaryPage = lazyWithRetry(
  () => import('../../pages/market/1-market-yearly-summary/TAB-index'),
)


const ConsultingType = lazyWithRetry(() => import('../../pages/consult/004mgmt-data/014-phone-check/consulting/ConsultingType'))
const ConsultingStats = lazyWithRetry(() => import('../../pages/consult/004mgmt-data/014-phone-check/consulting/ConsultingStats'))

// 学术模块
const ManagementCenterPage = lazyWithRetry(() => import('../../pages/academic/management-center'))
import PositionAnalysisPage from '@/pages/academic/teaching-content/010-position-analysis'
import CoursewareWritingPage from '@/pages/academic/teaching-content/011-courseware-writing'
import QuestionBankWritingPage from '@/pages/academic/teaching-content/012-questionbank-writing'

// 教员管理模块
const TeacherManagement = lazyWithRetry(() => import('../../pages/academic/teacher/TeacherManagement'))
const ManagerEvaluationPage = lazyWithRetry(
  () => import('../../pages/academic/mgnt/14-manager-evaluation/index'),
)

// 教质模块
const TrainingPlanPerformancePage = lazyWithRetry(
  () => import('../../pages/teaching-quality/mgnt/campus-level/11-training-plan-performance'),
)

// 移动端页面
const MobileTypeCountSystem = lazyWithRetry(
  () => import('../../pages/consult/type-count-system/mobile/MobileIndex'),
)
const MobileHomePage = lazyWithRetry(
  () => import('../../pages/mobile/MobileHome'),
)
const MobileProfilePage = lazyWithRetry(
  () => import('../../pages/mobile/MobileProfile'),
)
const MobileStatsPage = lazyWithRetry(
  () => import('../../pages/mobile/MobileStats'),
)
const MobileStaffPage = lazyWithRetry(
  () => import('../../pages/mobile/MobileStaff'),
)
const MobileNotificationsPage = lazyWithRetry(
  () => import('../../pages/mobile/MobileNotifications'),
)
const MobileApprovalsPage = lazyWithRetry(
  () => import('../../pages/mobile/MobileApprovals'),
)
const MobileMyConsultationsPage = lazyWithRetry(
  () => import('../../pages/mobile/consult/MobileMyConsultations'),
)
const MobileConsultationRecordsPage = lazyWithRetry(
  () => import('../../pages/mobile/consult/MobileConsultationRecords'),
)
const MobileConsultationDetailPage = lazyWithRetry(
  () => import('../../pages/mobile/consult/MobileConsultationDetail'),
)
const MobileDailyConsultingSummaryPage = lazyWithRetry(
  () => import('../../pages/mobile/consult/MobileDailyConsultingSummary'),
)
const MobileConsultantDataSummaryPage = lazyWithRetry(
  () => import('../../pages/mobile/consult/MobileConsultantDataSummary'),
)
const MobileStaffInterviewPage = lazyWithRetry(
  () => import('../../pages/mobile/consult/MobileStaffInterview'),
)
const MobileMeetingRecordPage = lazyWithRetry(
  () => import('../../pages/mobile/consult/MobileMeetingRecord'),
)
const MobilePhoneCheckPage = lazyWithRetry(
  () => import('../../pages/mobile/consult/MobilePhoneCheck'),
)
const MobileFaceToFaceCheckPage = lazyWithRetry(
  () => import('../../pages/mobile/consult/MobileFaceToFaceCheck'),
)
const MobileEmploymentGoalsPage = lazyWithRetry(
  () => import('../../pages/mobile/employment/MobileEmploymentGoals'),
)
const MobileTeacherDailyWorkPage = lazyWithRetry(
  () => import('../../pages/mobile/academic/MobileTeacherDailyWork'),
)
const MobileHomeroomDailyWorkPage = lazyWithRetry(
  () => import('../../pages/mobile/teaching-quality/MobileHomeroomDailyWork'),
)
const MobileStudentMovementPage = lazyWithRetry(
  () => import('../../pages/mobile/teaching-quality/MobileStudentMovement'),
)
const MobileNewStudentStabilityPage = lazyWithRetry(
  () => import('../../pages/mobile/teaching-quality/MobileNewStudentStability'),
)
const MobileDormitoryStatsPage = lazyWithRetry(
  () => import('../../pages/mobile/teaching-quality/MobileDormitoryStats'),
)
const MobileEnrollmentStatsPage = lazyWithRetry(
  () => import('../../pages/mobile/teaching-quality/MobileEnrollmentStats'),
)
const MobileStudentInterviewsPage = lazyWithRetry(
  () => import('../../pages/mobile/teaching-quality/MobileStudentInterviews'),
)
const MobileStandardizationCheckPage = lazyWithRetry(
  () => import('../../pages/mobile/teaching-quality/MobileStandardizationCheck'),
)

// ===== 本次新增 - 咨询部移动端 =====
const MobilePopulationDataSummaryPage = lazyWithRetry(
  () => import('../../pages/mobile/consult/MobilePopulationDataSummary'),
)
const MobileDailyConsultingRegisterPage = lazyWithRetry(
  () => import('../../pages/mobile/consult/MobileDailyConsultingRegister'),
)
const MobileFinancialIncomePage = lazyWithRetry(
  () => import('../../pages/mobile/consult/MobileFinancialIncome'),
)
const MobileConsultHrBasicPage = lazyWithRetry(
  () => import('../../pages/mobile/consult/MobileConsultHrBasic'),
)
const MobileConsultStaffFunctionPage = lazyWithRetry(
  () => import('../../pages/mobile/consult/MobileConsultStaffFunction'),
)
const MobileExportApprovalPage = lazyWithRetry(
  () => import('../../pages/mobile/consult/MobileExportApproval'),
)
const MobileConsultTrainingPage = lazyWithRetry(
  () => import('../../pages/mobile/consult/MobileConsultTraining'),
)
const MobileMgntCenterDashboardPage = lazyWithRetry(
  () => import('../../pages/mobile/consult/MobileMgntCenterDashboard'),
)
const MobileCampusYearlyMediaPage = lazyWithRetry(
  () => import('../../pages/mobile/consult/MobileCampusYearlyMedia'),
)

// ===== 本次新增 - 学术部移动端 =====
const MobileClassEmploymentDetailPage = lazyWithRetry(
  () => import('../../pages/mobile/academic/MobileClassEmploymentDetail'),
)
const MobileProjectPlanPage = lazyWithRetry(
  () => import('../../pages/mobile/academic/MobileProjectPlan'),
)
const MobileCourseSchedulePage = lazyWithRetry(
  () => import('../../pages/mobile/academic/MobileCourseSchedule'),
)
const MobileSalaryEstimatePage = lazyWithRetry(
  () => import('../../pages/mobile/academic/MobileSalaryEstimate'),
)
const MobileScorePagesModule = {
  AssignmentScore: lazyWithRetry(() => import('../../pages/mobile/academic/MobileScorePages').then(m => ({ default: m.MobileAssignmentScore }))),
  ExamScore: lazyWithRetry(() => import('../../pages/mobile/academic/MobileScorePages').then(m => ({ default: m.MobileExamScore }))),
  ProjectScore: lazyWithRetry(() => import('../../pages/mobile/academic/MobileScorePages').then(m => ({ default: m.MobileProjectScore }))),
  PressureInterviewScore: lazyWithRetry(() => import('../../pages/mobile/academic/MobileScorePages').then(m => ({ default: m.MobilePressureInterviewScore }))),
  StudentSatisfaction: lazyWithRetry(() => import('../../pages/mobile/academic/MobileScorePages').then(m => ({ default: m.MobileStudentSatisfaction }))),
  LectureScore: lazyWithRetry(() => import('../../pages/mobile/academic/MobileScorePages').then(m => ({ default: m.MobileLectureScore }))),
}
const MobileReputationGoalsPage = lazyWithRetry(
  () => import('../../pages/mobile/academic/MobileReputationGoals'),
)
const MobileReputationSelfCheckPage = lazyWithRetry(
  () => import('../../pages/mobile/academic/MobileReputationSelfCheck'),
)
const MobileReputationKeyPointsPage = lazyWithRetry(
  () => import('../../pages/mobile/academic/MobileReputationKeyPoints'),
)
const MobileNewStudentSchedulePage = lazyWithRetry(
  () => import('../../pages/mobile/academic/MobileNewStudentSchedule'),
)
const MobileAcademicStaffInterviewPage = lazyWithRetry(
  () => import('../../pages/mobile/academic/MobileAcademicStaffInterview'),
)
const MobileAcademicMeetingRecordPage = lazyWithRetry(
  () => import('../../pages/mobile/academic/MobileAcademicMeetingRecord'),
)
const MobileKpiPlanPage = lazyWithRetry(
  () => import('../../pages/mobile/academic/MobileKpiPlan'),
)
const MobilePerformanceRewardPage = lazyWithRetry(
  () => import('../../pages/mobile/academic/MobilePerformanceReward'),
)
const MobileClassHourStatsPage = lazyWithRetry(
  () => import('../../pages/mobile/academic/MobileClassHourStats'),
)
const MobileTeacherFunctionAnalysisPage = lazyWithRetry(
  () => import('../../pages/mobile/academic/MobileTeacherFunctionAnalysis'),
)
const MobileCulturePresentationPage = lazyWithRetry(
  () => import('../../pages/mobile/academic/MobileCulturePresentation'),
)
const MobileCultureExamPage = lazyWithRetry(
  () => import('../../pages/mobile/academic/MobileCultureExam'),
)
const MobileAcademicCoreSummaryPage = lazyWithRetry(
  () => import('../../pages/mobile/academic/MobileAcademicCoreSummary'),
)

// ===== 本次新增 - 教质部移动端 =====
const MobileTQCoreSummaryPage = lazyWithRetry(
  () => import('../../pages/mobile/teaching-quality/MobileTQCoreSummary'),
)
const MobileClassEmploymentSummaryPage = lazyWithRetry(
  () => import('../../pages/mobile/teaching-quality/MobileClassEmploymentSummary'),
)
const MobileEmploymentStarPage = lazyWithRetry(
  () => import('../../pages/mobile/teaching-quality/MobileEmploymentStar'),
)
const MobileTQGenericPagesModule = {
  ClassEmploymentInfo: lazyWithRetry(() => import('../../pages/mobile/teaching-quality/MobileTQGenericPages').then(m => ({ default: m.MobileTQClassEmploymentInfo }))),
  ClassEmploymentDetail: lazyWithRetry(() => import('../../pages/mobile/teaching-quality/MobileTQGenericPages').then(m => ({ default: m.MobileTQClassEmploymentDetail }))),
  EmploymentPeriodPlan: lazyWithRetry(() => import('../../pages/mobile/teaching-quality/MobileTQGenericPages').then(m => ({ default: m.MobileEmploymentPeriodPlan }))),
  IntensifyPeriodPlan: lazyWithRetry(() => import('../../pages/mobile/teaching-quality/MobileTQGenericPages').then(m => ({ default: m.MobileIntensifyPeriodPlan }))),
  SalaryEstimate: lazyWithRetry(() => import('../../pages/mobile/teaching-quality/MobileTQGenericPages').then(m => ({ default: m.MobileTQSalaryEstimate }))),
  ClassFileRecord: lazyWithRetry(() => import('../../pages/mobile/teaching-quality/MobileTQGenericPages').then(m => ({ default: m.MobileClassFileRecord }))),
  ThousandScore: lazyWithRetry(() => import('../../pages/mobile/teaching-quality/MobileTQGenericPages').then(m => ({ default: m.MobileThousandScore }))),
  ClassStatusSummary: lazyWithRetry(() => import('../../pages/mobile/teaching-quality/MobileTQGenericPages').then(m => ({ default: m.MobileClassStatusSummary }))),
  PressureInterview: lazyWithRetry(() => import('../../pages/mobile/teaching-quality/MobileTQGenericPages').then(m => ({ default: m.MobileTQPressureInterview }))),
  PressureInterviewRating: lazyWithRetry(() => import('../../pages/mobile/teaching-quality/MobileTQGenericPages').then(m => ({ default: m.MobilePressureInterviewRating }))),
}
const MobileTQReputationPlanPage = lazyWithRetry(
  () => import('../../pages/mobile/teaching-quality/MobileTQReputationPlan'),
)
const MobileTQReputationKeyPointsPage = lazyWithRetry(
  () => import('../../pages/mobile/teaching-quality/MobileTQReputationKeyPoints'),
)
const MobileActivityPlanPage = lazyWithRetry(
  () => import('../../pages/mobile/teaching-quality/MobileActivityPlan'),
)
const MobileTQNewStudentSchedulePage = lazyWithRetry(
  () => import('../../pages/mobile/teaching-quality/MobileTQNewStudentSchedule'),
)
const MobilePromotionPlanPage = lazyWithRetry(
  () => import('../../pages/mobile/teaching-quality/MobilePromotionPlan'),
)
const MobileStudentMovementApplicationPage = lazyWithRetry(
  () => import('../../pages/mobile/teaching-quality/MobileStudentMovementApplication'),
)
const MobileDormFeeNoticePage = lazyWithRetry(
  () => import('../../pages/mobile/teaching-quality/MobileDormFeeNotice'),
)
const MobileTQManagementModule = {
  EmployeeFunction: lazyWithRetry(() => import('../../pages/mobile/teaching-quality/MobileTQManagementPages').then(m => ({ default: m.MobileTQEmployeeFunctionAnalysis }))),
  EmployeeKpi: lazyWithRetry(() => import('../../pages/mobile/teaching-quality/MobileTQManagementPages').then(m => ({ default: m.MobileTQEmployeeKpiPlan }))),
  EmployeeInterview: lazyWithRetry(() => import('../../pages/mobile/teaching-quality/MobileTQManagementPages').then(m => ({ default: m.MobileTQEmployeeInterview }))),
  MeetingRecord: lazyWithRetry(() => import('../../pages/mobile/teaching-quality/MobileTQManagementPages').then(m => ({ default: m.MobileTQMeetingRecord }))),
  TrainingPlanScore: lazyWithRetry(() => import('../../pages/mobile/teaching-quality/MobileTQManagementPages').then(m => ({ default: m.MobileTQTrainingPlanScore }))),
}
const MobileTQCultureModule = {
  Presentation: lazyWithRetry(() => import('../../pages/mobile/teaching-quality/MobileTQCulturePages').then(m => ({ default: m.MobileTQCulturePresentation }))),
  Exam: lazyWithRetry(() => import('../../pages/mobile/teaching-quality/MobileTQCulturePages').then(m => ({ default: m.MobileTQCultureExam }))),
}
const MobileHandoverListPage = lazyWithRetry(
  () => import('../../pages/mobile/teaching-quality/MobileHandoverList'),
)

// ===== 本次新增 - 市场部移动端 =====
const MobileMarketSemDailyPage = lazyWithRetry(
  () => import('../../pages/mobile/market/MobileMarketSemDaily'),
)
const MobileMarketReputationDailyPage = lazyWithRetry(
  () => import('../../pages/mobile/market/MobileMarketReputationDaily'),
)
const MobileMarketMonthlyProgressPage = lazyWithRetry(
  () => import('../../pages/mobile/market/MobileMarketMonthlyProgress'),
)
const MobileMarketPartnerContactsPage = lazyWithRetry(
  () => import('../../pages/mobile/market/MobileMarketPartnerContacts'),
)
const MobileMarketOnlinePartnerDailyPage = lazyWithRetry(
  () => import('../../pages/mobile/market/MobileMarketOnlinePartnerDaily'),
)
const MobileMarketStaffFunctionPage = lazyWithRetry(
  () => import('../../pages/mobile/market/MobileMarketStaffFunction'),
)
const MobileMarketMonthlyPlanPage = lazyWithRetry(
  () => import('../../pages/mobile/market/MobileMarketMonthlyPlan'),
)
const MobileMarketGenericModule = {
  NewMediaSummary: lazyWithRetry(() => import('../../pages/mobile/market/MobileMarketGenericPages').then(m => ({ default: m.MobileMarketNewMediaSummary }))),
  NewMediaPlatformDetail: lazyWithRetry(() => import('../../pages/mobile/market/MobileMarketGenericPages').then(m => ({ default: m.MobileMarketNewMediaPlatformDetail }))),
  NetworkSummary: lazyWithRetry(() => import('../../pages/mobile/market/MobileMarketGenericPages').then(m => ({ default: m.MobileMarketNetworkSummary }))),
  NetworkPartnerMonthly: lazyWithRetry(() => import('../../pages/mobile/market/MobileMarketGenericPages').then(m => ({ default: m.MobileMarketNetworkPartnerMonthly }))),
  NetworkPartnerAnnual: lazyWithRetry(() => import('../../pages/mobile/market/MobileMarketGenericPages').then(m => ({ default: m.MobileMarketNetworkPartnerAnnual }))),
  ChannelExpense: lazyWithRetry(() => import('../../pages/mobile/market/MobileMarketGenericPages').then(m => ({ default: m.MobileMarketChannelExpense }))),
  ChannelConsultant: lazyWithRetry(() => import('../../pages/mobile/market/MobileMarketGenericPages').then(m => ({ default: m.MobileMarketChannelConsultant }))),
  SemPlan: lazyWithRetry(() => import('../../pages/mobile/market/MobileMarketGenericPages').then(m => ({ default: m.MobileMarketSemPlan }))),
  SemMonthly: lazyWithRetry(() => import('../../pages/mobile/market/MobileMarketGenericPages').then(m => ({ default: m.MobileMarketSemMonthly }))),
  SemAnnual: lazyWithRetry(() => import('../../pages/mobile/market/MobileMarketGenericPages').then(m => ({ default: m.MobileMarketSemAnnual }))),
  TrainingSummary: lazyWithRetry(() => import('../../pages/mobile/market/MobileMarketGenericPages').then(m => ({ default: m.MobileMarketTrainingSummary }))),
  MeetingRecord: lazyWithRetry(() => import('../../pages/mobile/market/MobileMarketGenericPages').then(m => ({ default: m.MobileMarketMeetingRecord }))),
  CoreSummary: lazyWithRetry(() => import('../../pages/mobile/market/MobileMarketGenericPages').then(m => ({ default: m.MobileMarketCoreSummary }))),
}

// ===== 本次新增 - 系统日志移动端 =====
const MobileAuditLogPage = lazyWithRetry(
  () => import('../../pages/mobile/system/MobileAuditLog'),
)
const MobileFunctionsPage = lazyWithRetry(
  () => import('../../pages/mobile/MobileFunctions'),
)

// 校区模块（保留非配置中的路由组件导入）
const CampusContractGoalsResultsPage = lazyWithRetry(
  () => import('../../pages/teaching-quality/mgnt/campus-level/3-contract-goals-results'),
)
const CampusNewStudentStabilityPage = lazyWithRetry(
  () => import('../../pages/teaching-quality/mgnt/campus-level/5-new-student-stability'),
)
const CampusOutstandingFeesDetailPage = lazyWithRetry(
  () => import('../../pages/campus/outstanding-fees-detail'),
)
const CampusNewStudentStabilityPersonalPage = lazyWithRetry(
  () => import('../../pages/campus/new-student-stability-personal'),
)
const CampusNewStudentStabilityMonthlyPersonalPage = lazyWithRetry(
  () => import('../../pages/campus/new-student-stability-monthly-personal'),
)
const CampusPromotionPlanPage = lazyWithRetry(
  () => import('../../pages/teaching-quality/mgnt/campus-level/6-promotion-plan'),
)
const CampusPersonalPromotionTargetPage = lazyWithRetry(
  () => import('../../pages/campus/personal-promotion-target'),
)
const CampusMonthlyPersonalPromotionTargetPage = lazyWithRetry(
  () => import('../../pages/campus/monthly-personal-promotion-target'),
)
const CampusMonthlyClassPromotionTargetPage = lazyWithRetry(
  () => import('../../pages/campus/monthly-class-promotion-target'),
)
const CampusPersonalStudentFluctuationPage = lazyWithRetry(
  () => import('../../pages/campus/personal-student-fluctuation'),
)
const CampusMonthlyPersonalStudentFluctuationPage = lazyWithRetry(
  () => import('../../pages/campus/monthly-personal-student-fluctuation'),
)
const CampusDormitoryStatisticsPage = lazyWithRetry(
  () => import('../../pages/teaching-quality/mgnt/campus-level/8-dormitory-statistics'),
)
const CampusPersonalDormitoryManagementPage = lazyWithRetry(
  () => import('../../pages/campus/personal-dormitory-management'),
)
const CampusStudentFluctuationPage = lazyWithRetry(
  () => import('../../pages/teaching-quality/mgnt/campus-level/7-student-fluctuation'),
)
const CampusDormitoryManagementPage = lazyWithRetry(
  () => import('../../pages/teaching-quality/mgnt/campus-level/8-dormitory-statistics'),
)
const CampusStudentStatusPage = lazyWithRetry(() => import('../../pages/campus/student-status'))
const CampusManagerAnalysisPage = lazyWithRetry(
  () => import('../../pages/teaching-quality/mgnt/campus-level/10-manager-analysis'),
)
const CampusTrainingPlanPage = lazyWithRetry(() => import('../../pages/campus/training-plan'))
const CampusTeacherRatioPage = lazyWithRetry(
  () => import('../../pages/teaching-quality/mgnt/campus-level/12-teacher-ratio'),
)
const CampusRecruitmentSummaryPage = lazyWithRetry(
  () => import('../../pages/teaching-quality/mgnt/campus-level/13-recruitment-summary'),
)
const CampusTeacherEmploymentSummaryPage = lazyWithRetry(
  () =>
    import(
      '../../pages/teaching-quality/campus/1-core-data/2-student-employment/TAB1class-employment-summary/3-teacher-employment-summary'
    ),
)
const CampusContractSigningSummaryPage = lazyWithRetry(
  () => import('../../pages/campus/contract-signing-summary'),
)
const CampusPersonalContractSigningPage = lazyWithRetry(
  () => import('../../pages/campus/personal-contract-signing'),
)
const CampusTeacherContractSigningPage = lazyWithRetry(
  () => import('../../pages/campus/teacher-contract-signing'),
)
// 修复路径：原路径指向不存在的 `campus-level/reputation-enrollment`
// 实际文件为 `campus-level/3-reputation-enrollment-goals-results/index.tsx`
const CampusReputationEnrollmentPage = lazyWithRetry(
  () => import('../../pages/academic/mgnt/campus-level/3-reputation-enrollment-goals-results'),
)
const CampusPersonalReputationEnrollmentPage = lazyWithRetry(
  () => import('../../pages/campus/personal-reputation-enrollment'),
)
const CampusMonthlyPersonalReputationEnrollmentPage = lazyWithRetry(
  () => import('../../pages/campus/monthly-personal-reputation-enrollment'),
)

// 教学质量-学员服务模块
const EnrollmentArchive = lazyWithRetry(() => import('../../pages/service/EnrollmentArchive'))
const StudentProfile = lazyWithRetry(() => import('../../pages/service/StudentProfile'))
const StudentProfileInput = lazyWithRetry(() => import('../../pages/service/StudentProfileInput'))
const EmployeeInterview = lazyWithRetry(() => import('../../pages/service/EmployeeInterview'))
const NewStudentArrangement = lazyWithRetry(
  () =>
    import(
      '../../pages/academic/campus/04-stu-stability/18-new-student-schedule/NewStudentArrangement'
    ),
)
//TODO 移除无用的引用
const StressInterview = lazyWithRetry(() => import('../../pages/service/StressInterview'))
const DailyWork = lazyWithRetry(() => import('../../pages/service/DailyWork'))
const StandardizationCheck = lazyWithRetry(() => import('../../pages/service/StandardizationCheck'))
const MeetingRecord = lazyWithRetry(() => import('../../pages/service/MeetingRecord'))
const StudentStatus = lazyWithRetry(() => import('../../pages/service/StudentStatus'))
const EmploymentInfo = lazyWithRetry(() => import('../../pages/service/EmploymentInfo'))
const EmploymentStats = lazyWithRetry(() => import('../../pages/service/EmploymentStats'))
const EmploymentSummary = lazyWithRetry(() => import('../../pages/service/EmploymentSummary'))
const EmploymentSummaryTable = lazyWithRetry(() => import('../../pages/service/EmploymentSummaryTable'))
const EmploymentStar = lazyWithRetry(() => import('../../pages/service/EmploymentStar'))
const TeacherEmployment = lazyWithRetry(() => import('../../pages/service/TeacherEmployment'))
const DormitoryManagement = lazyWithRetry(() => import('../../pages/service/DormitoryManagement'))

/**
 * 生成所有路由配置
 */
export const generateRoutes = (): RouteObject[] => {
  // 从配置生成的独立路由
  const standaloneRouteObjects = STANDALONE_ROUTES.map((route) => {
    const Component = getRouteComponent(route.key)
    if (!Component) return null

    // 获取路由的权限要求
    const requiredPermission = route.meta?.permission

    // 创建路由元素，根据是否需要权限进行包装
    const element = requiredPermission ? (
      <Suspense fallback={<LoadingSpinner />}>
        <PermissionGuard permission={requiredPermission} routeKey={route.key}>
          {React.createElement(Component as React.ComponentType<any>)}
        </PermissionGuard>
      </Suspense>
    ) : (
      <Suspense fallback={<LoadingSpinner />}>
        {React.createElement(Component as React.ComponentType<any>)}
      </Suspense>
    )

    return {
      path: route.path.replace(/^\//, ''), // 移除前导斜杠
      element,
    }
  }).filter(Boolean) as RouteObject[]

  return [
    {
      path: '/login',
      element: (
        <Suspense fallback={<LoadingSpinner />}>
          <Login />
        </Suspense>
      ),
      errorElement: <AppRouteError />,
    },
    {
      path: '/',
      element: (
        <AuthGuard>
          <DesktopGuard>
            <MainLayout />
          </DesktopGuard>
        </AuthGuard>
      ),
      errorElement: <AppRouteError />,
      children: [
        {
          index: true,
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusInfo />
            </Suspense>
          ),
        },
        // 市场模块路由
        {
          path: 'market/daily',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MarketDaily />
            </Suspense>
          ),
        },
        {
          path: 'market/summary',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MarketSummary />
            </Suspense>
          ),
        },
        {
          path: 'market/statistics',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MarketStatistics />
            </Suspense>
          ),
        },
        {
          path: 'market/partner',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <PartnerManagement />
            </Suspense>
          ),
        },
        {
          path: 'market/account-sentiment',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <AccountSentimentPage />
            </Suspense>
          ),
        },
        {
          path: 'market/meeting-record',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MeetingRecordPage />
            </Suspense>
          ),
        },
        {
          path: 'market/monthly-data',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MarketingMonthlyDataPage />
            </Suspense>
          ),
        },
        {
          path: 'market/yearly-summary',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MarketYearlySummaryPage />
            </Suspense>
          ),
        },
        // 咨询模块路由
        {
          path: 'consulting/type',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <ConsultingType />
            </Suspense>
          ),
        },
        {
          path: 'consulting/stats',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <ConsultingStats />
            </Suspense>
          ),
        },
        // 学术模块路由
        {
          path: 'academic/management-center',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <ManagementCenterPage />
            </Suspense>
          ),
        },
        {
          path: 'academic/teaching-content',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CoreDataPage />
            </Suspense>
          ),
        },
        // 从配置生成的独立路由
        ...standaloneRouteObjects,
        {
          path: 'academic/teacher',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <TeacherManagement />
            </Suspense>
          ),
        },
        {
          path: 'academic/manager-evaluation',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <ManagerEvaluationPage />
            </Suspense>
          ),
        },
        {
          path: 'training-plan-performance',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <TrainingPlanPerformancePage />
            </Suspense>
          ),
        },
        // 校区模块路由（部分已迁移到配置，这里保留非配置的路由）
        {
          path: 'campus/contract-goals-results',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusContractGoalsResultsPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/new-student-stability',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusNewStudentStabilityPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/promotion-plan',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusPromotionPlanPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/student-fluctuation',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusStudentFluctuationPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/dormitory-management',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusDormitoryManagementPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/student-status',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusStudentStatusPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/manager-analysis',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusManagerAnalysisPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/training-plan',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusTrainingPlanPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/teacher-ratio',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusTeacherRatioPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/recruitment-summary',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusRecruitmentSummaryPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/teacher-employment-summary',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusTeacherEmploymentSummaryPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/contract-signing-summary',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusContractSigningSummaryPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/personal-contract-signing',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusPersonalContractSigningPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/teacher-contract-signing',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusTeacherContractSigningPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/personal-reputation-enrollment',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusPersonalReputationEnrollmentPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/monthly-personal-reputation-enrollment',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusMonthlyPersonalReputationEnrollmentPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/outstanding-fees-detail',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusOutstandingFeesDetailPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/new-student-stability-personal',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusNewStudentStabilityPersonalPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/new-student-stability-monthly-personal',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusNewStudentStabilityMonthlyPersonalPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/personal-promotion-target',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusPersonalPromotionTargetPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/monthly-personal-promotion-target',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusMonthlyPersonalPromotionTargetPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/monthly-class-promotion-target',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusMonthlyClassPromotionTargetPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/personal-student-fluctuation',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusPersonalStudentFluctuationPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/monthly-personal-student-fluctuation',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusMonthlyPersonalStudentFluctuationPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/dormitory-statistics',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusDormitoryStatisticsPage />
            </Suspense>
          ),
        },
        {
          path: 'campus/personal-dormitory-management',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <CampusPersonalDormitoryManagementPage />
            </Suspense>
          ),
        },
        // 教学质量-学员服务模块路由
        {
          path: 'service/enrollment',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <EnrollmentArchive />
            </Suspense>
          ),
        },
        {
          path: 'service/profile',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <StudentProfile />
            </Suspense>
          ),
        },
        {
          path: 'service/profile-input',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <StudentProfileInput />
            </Suspense>
          ),
        },
        {
          path: 'service/employee-interview',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <EmployeeInterview />
            </Suspense>
          ),
        },
        {
          path: 'service/new-student',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <NewStudentArrangement />
            </Suspense>
          ),
        },
        {
          path: 'service/stress-interview',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <StressInterview />
            </Suspense>
          ),
        },
        {
          path: 'service/daily-work',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <DailyWork />
            </Suspense>
          ),
        },
        {
          path: 'service/standardization-check',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <StandardizationCheck />
            </Suspense>
          ),
        },
        {
          path: 'service/meeting-record',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MeetingRecord />
            </Suspense>
          ),
        },
        {
          path: 'service/student-status',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <StudentStatus />
            </Suspense>
          ),
        },
        {
          path: 'service/employment-info',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <EmploymentInfo />
            </Suspense>
          ),
        },
        {
          path: 'service/employment-stats',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <EmploymentStats />
            </Suspense>
          ),
        },
        {
          path: 'service/employment-summary',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <EmploymentSummary />
            </Suspense>
          ),
        },
        {
          path: 'service/employment-summary-table',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <EmploymentSummaryTable />
            </Suspense>
          ),
        },
        {
          path: 'service/employment-star',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <EmploymentStar />
            </Suspense>
          ),
        },
        {
          path: 'service/teacher-employment',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <TeacherEmployment />
            </Suspense>
          ),
        },
        {
          path: 'service/dormitory-management',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <DormitoryManagement />
            </Suspense>
          ),
        },
      ],
    },
    // ===== 移动端路由 =====
    {
      path: '/m',
      element: (
        <AuthGuard>
          <MobileGuard>
            <MobileLayout />
          </MobileGuard>
        </AuthGuard>
      ),
      errorElement: <AppRouteError />,
      children: [
        {
          index: true,
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileHomePage />
            </Suspense>
          ),
        },
        {
          path: 'consult',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileTypeCountSystem />
            </Suspense>
          ),
        },
        {
          path: 'consult/my',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileMyConsultationsPage />
            </Suspense>
          ),
        },
        {
          path: 'consult/records',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileConsultationRecordsPage />
            </Suspense>
          ),
        },
        {
          path: 'consult/record/:id',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileConsultationDetailPage />
            </Suspense>
          ),
        },
        {
          path: 'consult/daily-summary',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileDailyConsultingSummaryPage />
            </Suspense>
          ),
        },
        {
          path: 'consult/data-summary',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileConsultantDataSummaryPage />
            </Suspense>
          ),
        },
        {
          path: 'consult/staff-interview',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileStaffInterviewPage />
            </Suspense>
          ),
        },
        {
          path: 'consult/meeting-record',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileMeetingRecordPage />
            </Suspense>
          ),
        },
        {
          path: 'consult/phone-check',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobilePhoneCheckPage />
            </Suspense>
          ),
        },
        {
          path: 'consult/face-to-face-check',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileFaceToFaceCheckPage />
            </Suspense>
          ),
        },
        {
          path: 'employment/goals',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileEmploymentGoalsPage />
            </Suspense>
          ),
        },
        {
          path: 'academic/teacher-daily-work',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileTeacherDailyWorkPage />
            </Suspense>
          ),
        },
        {
          path: 'teaching-quality/homeroom-daily-work',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileHomeroomDailyWorkPage />
            </Suspense>
          ),
        },
        {
          path: 'teaching-quality/student-movement',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileStudentMovementPage />
            </Suspense>
          ),
        },
        {
          path: 'teaching-quality/new-student-stability',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileNewStudentStabilityPage />
            </Suspense>
          ),
        },
        {
          path: 'teaching-quality/dormitory-stats',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileDormitoryStatsPage />
            </Suspense>
          ),
        },
        {
          path: 'teaching-quality/enrollment-stats',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileEnrollmentStatsPage />
            </Suspense>
          ),
        },
        {
          path: 'teaching-quality/student-interviews',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileStudentInterviewsPage />
            </Suspense>
          ),
        },
        {
          path: 'teaching-quality/standardization-check',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileStandardizationCheckPage />
            </Suspense>
          ),
        },
        // ===== 咨询部新增路由 =====
        { path: 'consult/population-summary', element: <Suspense fallback={<LoadingSpinner />}><MobilePopulationDataSummaryPage /></Suspense> },
        { path: 'consult/daily-register', element: <Suspense fallback={<LoadingSpinner />}><MobileDailyConsultingRegisterPage /></Suspense> },
        { path: 'consult/financial-income', element: <Suspense fallback={<LoadingSpinner />}><MobileFinancialIncomePage /></Suspense> },
        { path: 'consult/hr-basic', element: <Suspense fallback={<LoadingSpinner />}><MobileConsultHrBasicPage /></Suspense> },
        { path: 'consult/staff-function', element: <Suspense fallback={<LoadingSpinner />}><MobileConsultStaffFunctionPage /></Suspense> },
        { path: 'consult/export-approval', element: <Suspense fallback={<LoadingSpinner />}><MobileExportApprovalPage /></Suspense> },
        { path: 'consult/training', element: <Suspense fallback={<LoadingSpinner />}><MobileConsultTrainingPage /></Suspense> },
        { path: 'consult/mgnt-dashboard', element: <Suspense fallback={<LoadingSpinner />}><MobileMgntCenterDashboardPage /></Suspense> },
        { path: 'consult/yearly-media', element: <Suspense fallback={<LoadingSpinner />}><MobileCampusYearlyMediaPage /></Suspense> },
        // ===== 学术部新增路由 =====
        { path: 'academic/class-employment-detail', element: <Suspense fallback={<LoadingSpinner />}><MobileClassEmploymentDetailPage /></Suspense> },
        { path: 'academic/project-plan', element: <Suspense fallback={<LoadingSpinner />}><MobileProjectPlanPage /></Suspense> },
        { path: 'academic/course-schedule', element: <Suspense fallback={<LoadingSpinner />}><MobileCourseSchedulePage /></Suspense> },
        { path: 'academic/salary-estimate', element: <Suspense fallback={<LoadingSpinner />}><MobileSalaryEstimatePage /></Suspense> },
        { path: 'academic/assignment-score', element: <Suspense fallback={<LoadingSpinner />}><MobileScorePagesModule.AssignmentScore /></Suspense> },
        { path: 'academic/exam-score', element: <Suspense fallback={<LoadingSpinner />}><MobileScorePagesModule.ExamScore /></Suspense> },
        { path: 'academic/project-score', element: <Suspense fallback={<LoadingSpinner />}><MobileScorePagesModule.ProjectScore /></Suspense> },
        { path: 'academic/pressure-interview-score', element: <Suspense fallback={<LoadingSpinner />}><MobileScorePagesModule.PressureInterviewScore /></Suspense> },
        { path: 'academic/student-satisfaction', element: <Suspense fallback={<LoadingSpinner />}><MobileScorePagesModule.StudentSatisfaction /></Suspense> },
        { path: 'academic/lecture-score', element: <Suspense fallback={<LoadingSpinner />}><MobileScorePagesModule.LectureScore /></Suspense> },
        { path: 'academic/reputation-goals', element: <Suspense fallback={<LoadingSpinner />}><MobileReputationGoalsPage /></Suspense> },
        { path: 'academic/reputation-self-check', element: <Suspense fallback={<LoadingSpinner />}><MobileReputationSelfCheckPage /></Suspense> },
        { path: 'academic/reputation-key-points', element: <Suspense fallback={<LoadingSpinner />}><MobileReputationKeyPointsPage /></Suspense> },
        { path: 'academic/new-student-schedule', element: <Suspense fallback={<LoadingSpinner />}><MobileNewStudentSchedulePage /></Suspense> },
        { path: 'academic/staff-interview', element: <Suspense fallback={<LoadingSpinner />}><MobileAcademicStaffInterviewPage /></Suspense> },
        { path: 'academic/meeting-record', element: <Suspense fallback={<LoadingSpinner />}><MobileAcademicMeetingRecordPage /></Suspense> },
        { path: 'academic/kpi-plan', element: <Suspense fallback={<LoadingSpinner />}><MobileKpiPlanPage /></Suspense> },
        { path: 'academic/performance-reward', element: <Suspense fallback={<LoadingSpinner />}><MobilePerformanceRewardPage /></Suspense> },
        { path: 'academic/class-hour-stats', element: <Suspense fallback={<LoadingSpinner />}><MobileClassHourStatsPage /></Suspense> },
        { path: 'academic/teacher-function-analysis', element: <Suspense fallback={<LoadingSpinner />}><MobileTeacherFunctionAnalysisPage /></Suspense> },
        { path: 'academic/culture-presentation', element: <Suspense fallback={<LoadingSpinner />}><MobileCulturePresentationPage /></Suspense> },
        { path: 'academic/culture-exam', element: <Suspense fallback={<LoadingSpinner />}><MobileCultureExamPage /></Suspense> },
        { path: 'academic/core-summary', element: <Suspense fallback={<LoadingSpinner />}><MobileAcademicCoreSummaryPage /></Suspense> },
        // ===== 教质部新增路由 =====
        { path: 'teaching-quality/core-summary', element: <Suspense fallback={<LoadingSpinner />}><MobileTQCoreSummaryPage /></Suspense> },
        { path: 'teaching-quality/class-employment-summary', element: <Suspense fallback={<LoadingSpinner />}><MobileClassEmploymentSummaryPage /></Suspense> },
        { path: 'teaching-quality/employment-star', element: <Suspense fallback={<LoadingSpinner />}><MobileEmploymentStarPage /></Suspense> },
        { path: 'teaching-quality/class-employment-info', element: <Suspense fallback={<LoadingSpinner />}><MobileTQGenericPagesModule.ClassEmploymentInfo /></Suspense> },
        { path: 'teaching-quality/class-employment-detail', element: <Suspense fallback={<LoadingSpinner />}><MobileTQGenericPagesModule.ClassEmploymentDetail /></Suspense> },
        { path: 'teaching-quality/employment-period-plan', element: <Suspense fallback={<LoadingSpinner />}><MobileTQGenericPagesModule.EmploymentPeriodPlan /></Suspense> },
        { path: 'teaching-quality/intensify-period-plan', element: <Suspense fallback={<LoadingSpinner />}><MobileTQGenericPagesModule.IntensifyPeriodPlan /></Suspense> },
        { path: 'teaching-quality/salary-estimate', element: <Suspense fallback={<LoadingSpinner />}><MobileTQGenericPagesModule.SalaryEstimate /></Suspense> },
        { path: 'teaching-quality/class-file-record', element: <Suspense fallback={<LoadingSpinner />}><MobileTQGenericPagesModule.ClassFileRecord /></Suspense> },
        { path: 'teaching-quality/thousand-score', element: <Suspense fallback={<LoadingSpinner />}><MobileTQGenericPagesModule.ThousandScore /></Suspense> },
        { path: 'teaching-quality/class-status-summary', element: <Suspense fallback={<LoadingSpinner />}><MobileTQGenericPagesModule.ClassStatusSummary /></Suspense> },
        { path: 'teaching-quality/pressure-interview', element: <Suspense fallback={<LoadingSpinner />}><MobileTQGenericPagesModule.PressureInterview /></Suspense> },
        { path: 'teaching-quality/pressure-interview-rating', element: <Suspense fallback={<LoadingSpinner />}><MobileTQGenericPagesModule.PressureInterviewRating /></Suspense> },
        { path: 'teaching-quality/reputation-plan', element: <Suspense fallback={<LoadingSpinner />}><MobileTQReputationPlanPage /></Suspense> },
        { path: 'teaching-quality/reputation-key-points', element: <Suspense fallback={<LoadingSpinner />}><MobileTQReputationKeyPointsPage /></Suspense> },
        { path: 'teaching-quality/activity-plan', element: <Suspense fallback={<LoadingSpinner />}><MobileActivityPlanPage /></Suspense> },
        { path: 'teaching-quality/new-student-schedule', element: <Suspense fallback={<LoadingSpinner />}><MobileTQNewStudentSchedulePage /></Suspense> },
        { path: 'teaching-quality/promotion-plan', element: <Suspense fallback={<LoadingSpinner />}><MobilePromotionPlanPage /></Suspense> },
        { path: 'teaching-quality/student-movement-application', element: <Suspense fallback={<LoadingSpinner />}><MobileStudentMovementApplicationPage /></Suspense> },
        { path: 'teaching-quality/dorm-fee-notice', element: <Suspense fallback={<LoadingSpinner />}><MobileDormFeeNoticePage /></Suspense> },
        { path: 'teaching-quality/employee-function', element: <Suspense fallback={<LoadingSpinner />}><MobileTQManagementModule.EmployeeFunction /></Suspense> },
        { path: 'teaching-quality/employee-kpi', element: <Suspense fallback={<LoadingSpinner />}><MobileTQManagementModule.EmployeeKpi /></Suspense> },
        { path: 'teaching-quality/employee-interview', element: <Suspense fallback={<LoadingSpinner />}><MobileTQManagementModule.EmployeeInterview /></Suspense> },
        { path: 'teaching-quality/tq-meeting-record', element: <Suspense fallback={<LoadingSpinner />}><MobileTQManagementModule.MeetingRecord /></Suspense> },
        { path: 'teaching-quality/training-plan-score', element: <Suspense fallback={<LoadingSpinner />}><MobileTQManagementModule.TrainingPlanScore /></Suspense> },
        { path: 'teaching-quality/culture-presentation', element: <Suspense fallback={<LoadingSpinner />}><MobileTQCultureModule.Presentation /></Suspense> },
        { path: 'teaching-quality/culture-exam', element: <Suspense fallback={<LoadingSpinner />}><MobileTQCultureModule.Exam /></Suspense> },
        { path: 'teaching-quality/handover-list', element: <Suspense fallback={<LoadingSpinner />}><MobileHandoverListPage /></Suspense> },
        // ===== 市场部新增路由 =====
        { path: 'market/sem-daily', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketSemDailyPage /></Suspense> },
        { path: 'market/reputation-daily', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketReputationDailyPage /></Suspense> },
        { path: 'market/monthly-progress', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketMonthlyProgressPage /></Suspense> },
        { path: 'market/partner-contacts', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketPartnerContactsPage /></Suspense> },
        { path: 'market/online-partner-daily', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketOnlinePartnerDailyPage /></Suspense> },
        { path: 'market/staff-function', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketStaffFunctionPage /></Suspense> },
        { path: 'market/monthly-plan', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketMonthlyPlanPage /></Suspense> },
        { path: 'market/new-media-summary', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketGenericModule.NewMediaSummary /></Suspense> },
        { path: 'market/new-media-platform-detail', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketGenericModule.NewMediaPlatformDetail /></Suspense> },
        { path: 'market/network-summary', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketGenericModule.NetworkSummary /></Suspense> },
        { path: 'market/network-partner-monthly', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketGenericModule.NetworkPartnerMonthly /></Suspense> },
        { path: 'market/network-partner-annual', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketGenericModule.NetworkPartnerAnnual /></Suspense> },
        { path: 'market/channel-expense', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketGenericModule.ChannelExpense /></Suspense> },
        { path: 'market/channel-consultant', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketGenericModule.ChannelConsultant /></Suspense> },
        { path: 'market/sem-plan', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketGenericModule.SemPlan /></Suspense> },
        { path: 'market/sem-monthly', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketGenericModule.SemMonthly /></Suspense> },
        { path: 'market/sem-annual', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketGenericModule.SemAnnual /></Suspense> },
        { path: 'market/training-summary', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketGenericModule.TrainingSummary /></Suspense> },
        { path: 'market/meeting-record', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketGenericModule.MeetingRecord /></Suspense> },
        { path: 'market/core-summary', element: <Suspense fallback={<LoadingSpinner />}><MobileMarketGenericModule.CoreSummary /></Suspense> },
        // ===== 系统日志路由 =====
        { path: 'system/audit-log', element: <Suspense fallback={<LoadingSpinner />}><MobileAuditLogPage /></Suspense> },
        // ===== 功能导航路由 =====
        { path: 'functions', element: <Suspense fallback={<LoadingSpinner />}><MobileFunctionsPage /></Suspense> },
        {
          path: 'stats',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileStatsPage />
            </Suspense>
          ),
        },
        {
          path: 'staff',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileStaffPage />
            </Suspense>
          ),
        },
        {
          path: 'notifications',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileNotificationsPage />
            </Suspense>
          ),
        },
        {
          path: 'approvals',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileApprovalsPage />
            </Suspense>
          ),
        },
        {
          path: 'me',
          element: (
            <Suspense fallback={<LoadingSpinner />}>
              <MobileProfilePage />
            </Suspense>
          ),
        },
      ],
    },
    // ===== 404 兜底路由 =====
    {
      path: '*',
      element: (
        <AuthGuard>
          <MainLayout />
        </AuthGuard>
      ),
      errorElement: <AppRouteError />,
      children: [
        {
          path: '*',
          element: <NotFoundPage />,
        },
      ],
    },
  ]
}
