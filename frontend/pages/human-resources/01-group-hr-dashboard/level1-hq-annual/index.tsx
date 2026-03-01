// 管理中心人资部年度核心数据看板 - 年度汇总
import React from 'react';
import { Divider } from 'antd';
import AnnualCoreDataSummary from './1-annual-core-data-summary';
import StaffingAndStudentCount from './2-staffing-and-student-count';
import RecruitmentOnboarding from './3-recruitment-onboarding';
import HRPlanning from './4-hr-planning';
import TrainingStats from './5-traning-stats';
import CompensationBenefits from './6-compensation-benefits';
import SocialInsurance from './7-socialInsurance';
import Performance from './8-performance';

/**
 * 管理中心人资部年度核心数据看板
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
const AnnualHRDashboard: React.FC = () => {
  return (
    <div style={{ padding: 0 }}>
      {/* 1. 年度核心数据总表 */}
      <AnnualCoreDataSummary />
      <Divider />

      {/* 2. 职数和学生数 */}
      <StaffingAndStudentCount />
      <Divider />

      {/* 3. 招聘及入职 */}
      <RecruitmentOnboarding />
      <Divider />

      {/* 4. 人力资源规划 */}
      <HRPlanning />
      <Divider />

      {/* 5. 培训 */}
      <TrainingStats />
      <Divider />

      {/* 6. 薪酬及福利 */}
      <CompensationBenefits />
      <Divider />

      {/* 7. 社保 */}
      <SocialInsurance />
      <Divider />

      {/* 8. 绩效 */}
      <Performance />
    </div>
  );
};

export default AnnualHRDashboard;

