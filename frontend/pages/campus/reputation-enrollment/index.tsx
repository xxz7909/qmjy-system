/**
 * 校区教质部口碑招生目标与结果汇总表主页面
 */

import React, { useState, useEffect } from 'react'
import { Card, Space, message, Select } from 'antd'
import { useCampusStore } from '@/stores/campusStore'
import ReputationEnrollmentTable from './components/ReputationEnrollmentTable'
import type { ReputationEnrollmentRecord } from '@/types/reputation-enrollment'
import { reputationEnrollmentService } from '@/services/reputationEnrollment'

const ReputationEnrollmentPage: React.FC = () => {
  const { currentCampus, getAllCampuses, setCampus } = useCampusStore()
  const [selectedCampus, setSelectedCampus] = useState<string>(currentCampus || '')
  const [data, setData] = useState<ReputationEnrollmentRecord[]>([])
  const [loading, setLoading] = useState(false)

  // 校区列表
  const campuses = getAllCampuses().map((campus) => ({
    id: campus.name.replace('校区', ''),
    name: campus.name,
  }))

  // 获取数据
  const fetchData = async (campus: string) => {
    if (!campus) return

    setLoading(true)
    try {
      const result = await reputationEnrollmentService.getReputationEnrollmentData(campus)
      setData(result)
    } catch (error) {
      message.error('获取数据失败')
    } finally {
      setLoading(false)
    }
  }

  // 校区变化时重新获取数据
  useEffect(() => {
    if (selectedCampus) {
      fetchData(selectedCampus)
      setCampus(selectedCampus)
    } else {
      setData([])
    }
  }, [selectedCampus])

  // 初始化时使用全局校区
  useEffect(() => {
    if (currentCampus && !selectedCampus) {
      setSelectedCampus(currentCampus)
    }
  }, [currentCampus])

  // 刷新数据
  const handleRefresh = () => {
    if (selectedCampus) {
      fetchData(selectedCampus)
    }
  }

  // 导出数据
  const handleExport = () => {
    // 导出功能在表格组件中实现
  }

  return (
    <div style={{ padding: 24 }}>
      <Card style={{ marginBottom: 16 }}>
        <Space>
          <span style={{ fontWeight: 500 }}>选择校区：</span>
          <Select
            value={selectedCampus}
            onChange={setSelectedCampus}
            placeholder="请选择校区"
            style={{ width: 200 }}
            showSearch
            filterOption={(input, option) =>
              (option?.label ?? '').toLowerCase().includes(input.toLowerCase())
            }
            options={campuses.map((campus) => ({
              value: campus.id,
              label: campus.name,
            }))}
          />
        </Space>
      </Card>

      <ReputationEnrollmentTable
        campus={selectedCampus}
        data={data}
        loading={loading}
        onRefresh={handleRefresh}
        onExport={handleExport}
      />
    </div>
  )
}

export default ReputationEnrollmentPage
