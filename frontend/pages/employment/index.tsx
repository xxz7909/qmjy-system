/**
 * 就业信息管理 - 页面入口（TAB 组织）
 * 
 * TAB1: 就业明细表 - 就业信息明细表（融合版）
 * TAB2: 就业总结 - 就业总结表（融合版）
 */

import React from 'react'
import { Card, Tabs } from 'antd'
import { TrophyOutlined } from '@ant-design/icons'
import { useCampusStore } from '@/stores/campusStore'

// TAB1 就业明细表
import EmploymentDetailTable from './EmploymentDetailTable'
// TAB2 就业总结
import EmploymentSummaryTable from './EmploymentSummaryTable'

const EmploymentTabs: React.FC = () => {
  const { currentCampus, setCampus, getAllCampuses } = useCampusStore()
  const campuses = getAllCampuses()
  const [selectedClass, setSelectedClass] = React.useState<string>('')

  // 初始化校区
  React.useEffect(() => {
    if (!currentCampus && campuses.length > 0) {
      setCampus(campuses[0].name)
    }
  }, [currentCampus, campuses, setCampus])

  if (!currentCampus) return null

  return (
    <div
      style={{
        padding: '24px',
        backgroundColor: '#f5f5f5',
        minHeight: '100vh',
        display: 'flex',
        flexDirection: 'column',
      }}
    >
      <Card
        style={{
          marginBottom: 24,
          backgroundColor: '#fff',
        }}
      >
        <h1
          style={{
            margin: 0,
            fontSize: '24px',
            fontWeight: 'bold',
            textAlign: 'center',
            marginBottom: 16,
          }}
        >
          <TrophyOutlined style={{ marginRight: 8 }} />
          {currentCampus} - 就业信息管理
        </h1>
        <p style={{ textAlign: 'center', color: '#666', marginBottom: 0 }}>
          融合版：适用于学术部和教质部，统一字段口径
        </p>
      </Card>

      <Tabs
        defaultActiveKey="employment-detail"
        items={[
          // TAB1：就业明细表
          {
            key: 'employment-detail',
            label: '就业明细表',
            children: (
              <div className="employment-table-wrapper">
                <EmploymentDetailTable 
                  selectedCampus={currentCampus} 
                  selectedClass={selectedClass} 
                  onClassChange={setSelectedClass} 
                />
              </div>
            ),
          },
          // TAB2：就业总结
          {
            key: 'employment-summary',
            label: '就业总结',
            children: (
              <div className="employment-table-wrapper">
                <EmploymentSummaryTable 
                  selectedCampus={currentCampus} 
                />
              </div>
            ),
          },
        ]}
      />
    </div>
  )
}

export default EmploymentTabs
