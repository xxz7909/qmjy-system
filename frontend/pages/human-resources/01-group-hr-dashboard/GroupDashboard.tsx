import React from 'react'
import { Tabs } from 'antd'
import AnnualHRDashboard from './level1-hq-annual'
import CampusAnnualHRDashboard from './level2-campus'

const { TabPane } = Tabs

/**
 * 集团人力资源数据看板
 * 管理中心 -> 人资部
 * 
 * 路由路径: /human-resources/group-dashboard
 * 菜单项: 管理中心 -> 人资部 -> 集团人力资源数据看板
 */
const GroupDashboard: React.FC = () => {
  return (
    <div style={{ padding: 24 }}>
      <Tabs defaultActiveKey="1" type="card" size="large">
        <TabPane tab="一级-管理中心人资部核心数据看板（年度）" key="1">
          <AnnualHRDashboard />
        </TabPane>
        <TabPane tab="二级-校区" key="2">
          <CampusAnnualHRDashboard />
        </TabPane>
      </Tabs>
    </div>
  )
}

export default GroupDashboard
