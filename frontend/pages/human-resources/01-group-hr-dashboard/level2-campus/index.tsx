// 校区人资部年度核心数据看板 - 年度汇总
import React from 'react';
import { Divider } from 'antd';
import CampusHRAnnualCoreDataSummary from './1-campus-hr-annual-core-data-summary';
import CampusStaffingAndStudentCount from './2-campus-staffing-and-student-count';
import CampusRecruitmentOnboarding from './3-campus-recruitment-onboarding';
import CampusHRPlanning from './4-campus-hr-planning';
import CampusTrainingStats from './5-campus-traning-stats';
import CampusCompensationBenefits from './6-campus-compensation-benefits';
import CampusSocialInsurance from './7-campus-socialInsurance';
import CampusPerformance from './8-campus-performance';

/**
 * 校区人资部年度核心数据看板
 * 包含8张子表：
 * 1. 年度核心数据总表
 * 2. 职数和学生数
 * 3. 招聘及入职
 * 4. 人力资源规划
 * 5. 培训
 * 6. 薪酬及福利
 * 7. 社保
 * 8. 绩效
 */
const CampusAnnualHRDashboard: React.FC = () => {
  return (
    <div style={{ padding: 0 }}>
      {/* 1. 年度核心数据总表 */}
      <CampusHRAnnualCoreDataSummary />
      <Divider />

      {/* 2. 职数和学生数 */}
      <CampusStaffingAndStudentCount />
      <Divider />

      {/* 3. 招聘及入职 */}
      <CampusRecruitmentOnboarding />
      <Divider />

      {/* 4. 人力资源规划 */}
      <CampusHRPlanning />
      <Divider />

      {/* 5. 培训 */}
      <CampusTrainingStats />
      <Divider />

      {/* 6. 薪酬及福利 */}
      <CampusCompensationBenefits />
      <Divider />

      {/* 7. 社保 */}
      <CampusSocialInsurance />
      <Divider />

      {/* 8. 绩效 */}
      <CampusPerformance />
    </div>
  );
};

export default CampusAnnualHRDashboard;

