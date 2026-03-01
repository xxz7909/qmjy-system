import React from 'react'
import { Tabs } from 'antd'
import AnnualHRDashboard from './01-group-hr-dashboard/level1-hq-annual'
import CampusAnnualHRDashboard from './01-group-hr-dashboard/level2-campus'

/**
 * 集团人力资源数据看板
 * 管理中心 -> 人资部
 * 
 * 路由路径: /human-resources/group-dashboard
 * 菜单项: 管理中心 -> 人资部 -> 集团人力资源数据看板
 */
const GroupDashboard: React.FC = () => {
  const tabItems = [
    {
      key: '1',
      label: '一级-管理中心人资部核心数据看板（年度）',
      children: <AnnualHRDashboard />,
    },
    {
      key: '2',
      label: '二级-校区',
      children: <CampusAnnualHRDashboard />,
    },
  ]

  return (
    <div style={{ padding: 24 }}>
      <Tabs defaultActiveKey="1" type="card" size="large" items={tabItems} />
    </div>
  )
}

export default GroupDashboard

