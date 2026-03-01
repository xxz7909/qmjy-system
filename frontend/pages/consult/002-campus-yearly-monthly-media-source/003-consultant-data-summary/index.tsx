/**
 * 003校区各咨询师数据汇总
 * 包含三个视图：
 * 1. 月度咨询师数据看板（月+咨询师）
 * 2. 年度校区数据看板（咨询师年度）
 * 3. 逐月年度数据看板（逐月+年度）
 */
import React, { useState } from 'react'
import { Tabs } from 'antd'
import ConsultantYearlyDashboard from './ConsultantYearlyDashboard'
import ConsultantYearlyBoard from './ConsultantYearlyBoard'
import MonthlyYearlyBoard from './MonthlyYearlyBoard'

const ConsultantDataSummary: React.FC = () => {
  const [activeTab, setActiveTab] = useState<string>('monthly')

  return (
    <Tabs
      activeKey={activeTab}
      onChange={setActiveTab}
      items={[
        {
          key: 'monthly',
          label: '月度咨询师数据（月+咨询师+年）',
          children: <ConsultantYearlyDashboard />,
        },
        {
          key: 'yearly',
          label: '年度校区数据（咨询师年度）',
          children: <ConsultantYearlyBoard />,
        },
        {
          key: 'monthlyYearly',
          label: '逐月年度数据（逐月+年度）',
          children: <MonthlyYearlyBoard />,
        },
      ]}
    />
  )
}

export default ConsultantDataSummary
