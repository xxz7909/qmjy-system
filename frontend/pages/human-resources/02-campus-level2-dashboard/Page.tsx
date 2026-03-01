// 校区二级数据看板 - TAB页
import React from 'react';
import { Tabs } from 'antd';
import type { TabsProps } from 'antd';
import CampusLevel2DashboardSum from './sum';
import RecruitmentOnboardingPage from './1-recruitment-onboarding';
import HRPlanningPage from './2-hr-planning';
import TrainingManagementPage from './3-training-management';
import CompensationBenefitsPage from './4-compensation-benefits';
import SocialSecurityPage from './5-social-insurance';

/**
 * 校区二级数据看板
 * 包含以下TAB：
 * 1. 二级-总表
 * 2. 二级分表-招聘及入职
 * 3. 二级分表-人力资源规划
 * 4. 二级分表-培训管理
 * 5. 二级分表-薪酬福利
 * 6. 二级分表-社保
 */
const CampusLevel2DashboardPage: React.FC = () => {
  const items: TabsProps['items'] = [
    {
      key: 'sum',
      label: '二级-总表',
      children: <CampusLevel2DashboardSum />,
    },
    {
      key: 'recruitment',
      label: '二级分表-招聘及入职',
      children: <RecruitmentOnboardingPage />,
    },
    {
      key: 'hr-planning',
      label: '二级分表-人力资源规划',
      children: <HRPlanningPage />,
    },
    {
      key: 'training',
      label: '二级分表-培训管理',
      children: <TrainingManagementPage />,
    },
    {
      key: 'compensation',
      label: '二级分表-薪酬福利',
      children: <CompensationBenefitsPage />,
    },
    {
      key: 'social-insurance',
      label: '二级分表-社保',
      children: <SocialSecurityPage />,
    },
  ];

  return (
    <Tabs
      defaultActiveKey="sum"
      type="card"
      items={items}
      style={{ background: '#f5f5f0', padding: '16px' }}
    />
  );
};

export default CampusLevel2DashboardPage;

