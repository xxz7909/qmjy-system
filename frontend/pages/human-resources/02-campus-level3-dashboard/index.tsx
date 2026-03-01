// 校区三级数据看板
import React from 'react';
import { Divider } from 'antd';
import CampusAnnualSatisfactionSummary from '../03-campus-level3-training/1-campus-annual-satisfaction-summary.tsx.tsx';
import CampusDepartmentExamScoreSummary from '../03-campus-level3-training/2-campus-department-exam-score-summary';
import CampusHRPlanningDetail from '../04-campus-level3-hr-planning';
import CampusCompensationDetail from '../05-campus-level3-compensation';
import CampusRecruitmentDetail from '../06-campus-level3-recruitment';

/**
 * 校区三级数据看板
 * 包含5个模块：
 * 1. 年度满意度汇总表
 * 2. 部门考试成绩汇总表
 * 3. 人力资源规划（详细）
 * 4. 薪酬及福利（详细）
 * 5. 招聘及入职（详细）
 */
const CampusLevel3Dashboard: React.FC = () => {
  return (
    <div style={{ padding: 0 }}>
      {/* 1. 年度满意度汇总表 */}
      <CampusAnnualSatisfactionSummary />
      <Divider />

      {/* 2. 部门考试成绩汇总表 */}
      <CampusDepartmentExamScoreSummary />
      <Divider />

      {/* 3. 人力资源规划（详细） */}
      <CampusHRPlanningDetail />
      <Divider />

      {/* 4. 薪酬及福利（详细） */}
      <CampusCompensationDetail />
      <Divider />

      {/* 5. 招聘及入职（详细） */}
      <CampusRecruitmentDetail />
    </div>
  );
};

export default CampusLevel3Dashboard;

