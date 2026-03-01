/**
 * 就业总结表（融合版）
 * 同时覆盖【学术部】与【教质部】统计口径
 * 
 * 字段说明：
 * - 需就业人数 = 档案人数 − 升学/自主创业/参军等
 * - 实际就业人数 = 已入职并可回访确认
 * - 教员和班主任从配置中心自动获取
 */

import React, { useState, useEffect, useCallback, useRef, useMemo } from 'react'
import {
  Card,
  Table,
  Input,
  InputNumber,
  Button,
  Space,
  message,
  Row,
  Col,
  Statistic,
} from 'antd'
import type { ColumnsType } from 'antd/es/table'
import { useCampusStore } from '@/stores/campusStore'
import { fetchClasses, fetchTeachers, fetchHomeroomTeachers, type ClassProfile, type TeacherProfile, type HomeroomTeacherProfile } from '@/services/configMaster'
import { FileExcelOutlined, SaveOutlined, ReloadOutlined } from '@ant-design/icons'
import dayjs from 'dayjs'
import * as XLSX from 'xlsx'

import type { EmploymentSummaryRow } from './types'
import { normalizeCampus, createEmptySummaryRow, calculateEmploymentRate, formatPercentage } from './utils'
import { saveEmploymentSummary, loadEmploymentSummary } from './services'

interface Props {
  selectedCampus?: string
}

const EmploymentSummaryTable: React.FC<Props> = ({ selectedCampus: propCampus }) => {
  const { currentCampus } = useCampusStore()
  const campus = propCampus || currentCampus || ''
  
  const [dataSource, setDataSource] = useState<EmploymentSummaryRow[]>([])
  const [availableClasses, setAvailableClasses] = useState<ClassProfile[]>([])
  const [teachers, setTeachers] = useState<TeacherProfile[]>([])
  const [homeroomTeachers, setHomeroomTeachers] = useState<HomeroomTeacherProfile[]>([])
  const [loading, setLoading] = useState(false)
  const [saving, setSaving] = useState(false)
  
  const autoSaveTimerRef = useRef<number | null>(null)

  // 清理定时器
  useEffect(() => {
    return () => {
      if (autoSaveTimerRef.current) {
        window.clearTimeout(autoSaveTimerRef.current)
      }
    }
  }, [])

  // 加载配置数据
  const loadConfigData = useCallback(async () => {
    if (!campus) return
    
    const normalizedCampus = normalizeCampus(campus)
    
    try {
      // 并行加载班级、教员、班主任数据
      const [classesData, teachersData, homeroomData] = await Promise.all([
        fetchClasses({ campus_name: normalizedCampus, active: true }),
        fetchTeachers({ campus_name: normalizedCampus, active: true }),
        fetchHomeroomTeachers({ campus_name: normalizedCampus, active: true }),
      ])
      
      setAvailableClasses(classesData)
      setTeachers(teachersData)
      setHomeroomTeachers(homeroomData)
      
      console.log('[就业总结] 配置数据:', {
        classes: classesData.length,
        teachers: teachersData.length,
        homeroom: homeroomData.length,
      })
    } catch (error) {
      console.error('加载配置数据失败:', error)
    }
  }, [campus])

  useEffect(() => {
    loadConfigData()
  }, [loadConfigData])

  // 根据班级自动获取教员和班主任
  const getTeacherInfo = useCallback((classInfo: ClassProfile) => {
    // 从班级配置中获取教员名称
    const teacherName = classInfo.instructor_name || ''
    
    // 从班级配置中获取班主任名称
    const homeroomName = classInfo.homeroom_teacher_name || ''
    
    return { teacherName, homeroomName }
  }, [])

  // 加载就业总结数据
  const loadData = useCallback(async () => {
    if (!campus) return
    
    setLoading(true)
    try {
      // 先从后端加载已保存的数据
      const savedData = await loadEmploymentSummary(campus)
      
      // 为每个班级创建/更新数据行
      const summaryRows: EmploymentSummaryRow[] = availableClasses.map(cls => {
        // 查找是否有已保存的数据
        const savedRow = savedData.find(r => r.className === cls.class_name)
        const { teacherName, homeroomName } = getTeacherInfo(cls)
        
        if (savedRow) {
          // 更新教员和班主任（总是从配置中心获取最新）
          return {
            ...savedRow,
            teacherName: teacherName || savedRow.teacherName,
            homeroomTeacherName: homeroomName || savedRow.homeroomTeacherName,
          }
        }
        
        // 创建新行
        const newRow = createEmptySummaryRow(cls.class_name)
        newRow.teacherName = teacherName
        newRow.homeroomTeacherName = homeroomName
        return newRow
      })
      
      setDataSource(summaryRows)
    } catch (error) {
      console.error('加载就业总结数据失败:', error)
    } finally {
      setLoading(false)
    }
  }, [campus, availableClasses, getTeacherInfo])

  useEffect(() => {
    if (availableClasses.length > 0) {
      loadData()
    }
  }, [loadData, availableClasses])

  // 单元格编辑处理
  const handleCellChange = useCallback((
    key: string,
    field: keyof EmploymentSummaryRow,
    value: any
  ) => {
    setDataSource(prev => {
      const newData = prev.map(row => {
        if (row.key !== key) return row
        
        const updatedRow = { ...row, [field]: value }
        
        // 自动计算就业率
        if (field === 'actualEmploymentCount' || field === 'archiveCount' || field === 'needEmploymentCount') {
          // 实际就业率 = 实际就业人数 / 档案人数
          updatedRow.actualEmploymentRate = calculateEmploymentRate(
            updatedRow.actualEmploymentCount,
            updatedRow.archiveCount
          )
          
          // 实际需就业率 = 实际就业人数 / 需就业人数
          updatedRow.actualNeedEmploymentRate = calculateEmploymentRate(
            updatedRow.actualEmploymentCount,
            updatedRow.needEmploymentCount
          )
        }
        
        if (field === 'targetEmploymentCount' || field === 'archiveCount' || field === 'needEmploymentCount') {
          // 目标就业率 = 目标就业人数 / 档案人数
          updatedRow.targetEmploymentRate = calculateEmploymentRate(
            updatedRow.targetEmploymentCount,
            updatedRow.archiveCount
          )
          
          // 目标需就业率 = 目标就业人数 / 需就业人数
          updatedRow.targetNeedEmploymentRate = calculateEmploymentRate(
            updatedRow.targetEmploymentCount,
            updatedRow.needEmploymentCount
          )
        }
        
        // 计算就业达标率 = 实际就业人数 / 目标就业人数
        if (field === 'actualEmploymentCount' || field === 'targetEmploymentCount') {
          updatedRow.employmentAchievementRate = calculateEmploymentRate(
            updatedRow.actualEmploymentCount,
            updatedRow.targetEmploymentCount
          )
        }
        
        return updatedRow
      })
      
      // 触发自动保存
      if (autoSaveTimerRef.current) {
        window.clearTimeout(autoSaveTimerRef.current)
      }
      autoSaveTimerRef.current = window.setTimeout(() => {
        handleSave(newData)
      }, 2000)
      
      return newData
    })
  }, [])

  // 保存数据
  const handleSave = async (data?: EmploymentSummaryRow[]) => {
    if (!campus) return
    
    setSaving(true)
    try {
      const success = await saveEmploymentSummary(campus, data || dataSource)
      if (success) {
        message.success('保存成功')
      }
    } catch (error) {
      console.error('保存失败:', error)
      message.error('保存失败')
    } finally {
      setSaving(false)
    }
  }

  // 刷新教员和班主任
  const handleRefreshTeachers = async () => {
    await loadConfigData()
    
    setDataSource(prev => prev.map(row => {
      const classInfo = availableClasses.find(c => c.class_name === row.className)
      if (!classInfo) return row
      
      const { teacherName, homeroomName } = getTeacherInfo(classInfo)
      return {
        ...row,
        teacherName: teacherName || row.teacherName,
        homeroomTeacherName: homeroomName || row.homeroomTeacherName,
      }
    }))
    
    message.success('已刷新教员和班主任信息')
  }

  // 导出 Excel
  const handleExportExcel = () => {
    const exportData = dataSource.map(row => ({
      '班级': row.className,
      '档案人数': row.archiveCount,
      '需就业人数': row.needEmploymentCount,
      '目标就业人数': row.targetEmploymentCount,
      '实际就业人数': row.actualEmploymentCount,
      '目标就业率': row.targetEmploymentRate ? `${row.targetEmploymentRate}%` : '',
      '实际就业率': row.actualEmploymentRate ? `${row.actualEmploymentRate}%` : '',
      '目标需就业率': row.targetNeedEmploymentRate ? `${row.targetNeedEmploymentRate}%` : '',
      '实际需就业率': row.actualNeedEmploymentRate ? `${row.actualNeedEmploymentRate}%` : '',
      '目标平均薪资': row.targetAvgSalary,
      '实际平均薪资': row.actualAvgSalary,
      '就业达标率': row.employmentAchievementRate ? `${row.employmentAchievementRate}%` : '',
      '教员': row.teacherName,
      '班主任': row.homeroomTeacherName,
      '备注': row.remark,
    }))
    
    const ws = XLSX.utils.json_to_sheet(exportData)
    const wb = XLSX.utils.book_new()
    XLSX.utils.book_append_sheet(wb, ws, '就业总结表')
    XLSX.writeFile(wb, `就业总结表_${campus}_${dayjs().format('YYYYMMDD')}.xlsx`)
  }

  // 汇总统计
  const totalStats = useMemo(() => {
    const validRows = dataSource.filter(r => r.archiveCount && r.archiveCount > 0)
    
    const totalArchive = validRows.reduce((sum, r) => sum + (r.archiveCount || 0), 0)
    const totalNeedEmployment = validRows.reduce((sum, r) => sum + (r.needEmploymentCount || 0), 0)
    const totalActualEmployment = validRows.reduce((sum, r) => sum + (r.actualEmploymentCount || 0), 0)
    const totalTargetEmployment = validRows.reduce((sum, r) => sum + (r.targetEmploymentCount || 0), 0)
    
    const salaries = validRows
      .filter(r => r.actualAvgSalary && r.actualAvgSalary > 0)
      .map(r => r.actualAvgSalary as number)
    const avgSalary = salaries.length > 0
      ? Math.round(salaries.reduce((a, b) => a + b, 0) / salaries.length)
      : 0
    
    return {
      totalArchive,
      totalNeedEmployment,
      totalActualEmployment,
      totalTargetEmployment,
      avgSalary,
      employmentRate: calculateEmploymentRate(totalActualEmployment, totalArchive),
      achievementRate: calculateEmploymentRate(totalActualEmployment, totalTargetEmployment),
    }
  }, [dataSource])

  // 表格列定义
  const columns: ColumnsType<EmploymentSummaryRow> = [
    {
      title: '班级',
      dataIndex: 'className',
      key: 'className',
      width: 120,
      fixed: 'left',
    },
    {
      title: '档案人数',
      dataIndex: 'archiveCount',
      key: 'archiveCount',
      width: 90,
      render: (value, record) => (
        <InputNumber
          value={value}
          onChange={v => handleCellChange(record.key, 'archiveCount', v)}
          size="small"
          style={{ width: '100%' }}
          min={0}
        />
      ),
    },
    {
      title: '需就业人数',
      dataIndex: 'needEmploymentCount',
      key: 'needEmploymentCount',
      width: 100,
      render: (value, record) => (
        <InputNumber
          value={value}
          onChange={v => handleCellChange(record.key, 'needEmploymentCount', v)}
          size="small"
          style={{ width: '100%' }}
          min={0}
        />
      ),
    },
    {
      title: '目标就业人数',
      dataIndex: 'targetEmploymentCount',
      key: 'targetEmploymentCount',
      width: 110,
      render: (value, record) => (
        <InputNumber
          value={value}
          onChange={v => handleCellChange(record.key, 'targetEmploymentCount', v)}
          size="small"
          style={{ width: '100%' }}
          min={0}
        />
      ),
    },
    {
      title: '实际就业人数',
      dataIndex: 'actualEmploymentCount',
      key: 'actualEmploymentCount',
      width: 110,
      render: (value, record) => (
        <InputNumber
          value={value}
          onChange={v => handleCellChange(record.key, 'actualEmploymentCount', v)}
          size="small"
          style={{ width: '100%' }}
          min={0}
        />
      ),
    },
    {
      title: '目标就业率',
      dataIndex: 'targetEmploymentRate',
      key: 'targetEmploymentRate',
      width: 100,
      render: value => formatPercentage(value),
    },
    {
      title: '实际就业率',
      dataIndex: 'actualEmploymentRate',
      key: 'actualEmploymentRate',
      width: 100,
      render: value => formatPercentage(value),
    },
    {
      title: '目标需就业率',
      dataIndex: 'targetNeedEmploymentRate',
      key: 'targetNeedEmploymentRate',
      width: 110,
      render: value => formatPercentage(value),
    },
    {
      title: '实际需就业率',
      dataIndex: 'actualNeedEmploymentRate',
      key: 'actualNeedEmploymentRate',
      width: 110,
      render: value => formatPercentage(value),
    },
    {
      title: '目标平均薪资',
      dataIndex: 'targetAvgSalary',
      key: 'targetAvgSalary',
      width: 110,
      render: (value, record) => (
        <InputNumber
          value={value}
          onChange={v => handleCellChange(record.key, 'targetAvgSalary', v)}
          size="small"
          style={{ width: '100%' }}
          min={0}
          formatter={v => v ? `${v}`.replace(/\B(?=(\d{3})+(?!\d))/g, ',') : ''}
          parser={v => v?.replace(/\$\s?|(,*)/g, '') as any}
        />
      ),
    },
    {
      title: '实际平均薪资',
      dataIndex: 'actualAvgSalary',
      key: 'actualAvgSalary',
      width: 110,
      render: (value, record) => (
        <InputNumber
          value={value}
          onChange={v => handleCellChange(record.key, 'actualAvgSalary', v)}
          size="small"
          style={{ width: '100%' }}
          min={0}
          formatter={v => v ? `${v}`.replace(/\B(?=(\d{3})+(?!\d))/g, ',') : ''}
          parser={v => v?.replace(/\$\s?|(,*)/g, '') as any}
        />
      ),
    },
    {
      title: '就业达标率',
      dataIndex: 'employmentAchievementRate',
      key: 'employmentAchievementRate',
      width: 100,
      render: value => formatPercentage(value),
    },
    {
      title: '教员',
      dataIndex: 'teacherName',
      key: 'teacherName',
      width: 100,
      render: (value, record) => (
        <Input
          value={value}
          onChange={e => handleCellChange(record.key, 'teacherName', e.target.value)}
          size="small"
          placeholder="自动获取"
        />
      ),
    },
    {
      title: '班主任',
      dataIndex: 'homeroomTeacherName',
      key: 'homeroomTeacherName',
      width: 100,
      render: (value, record) => (
        <Input
          value={value}
          onChange={e => handleCellChange(record.key, 'homeroomTeacherName', e.target.value)}
          size="small"
          placeholder="自动获取"
        />
      ),
    },
    {
      title: '备注',
      dataIndex: 'remark',
      key: 'remark',
      width: 150,
      render: (value, record) => (
        <Input
          value={value}
          onChange={e => handleCellChange(record.key, 'remark', e.target.value)}
          size="small"
        />
      ),
    },
  ]

  return (
    <div style={{ padding: 16 }}>
      {/* 顶部操作栏 */}
      <Card style={{ marginBottom: 16 }}>
        <Space wrap style={{ marginBottom: 16 }}>
          <Button
            icon={<ReloadOutlined />}
            onClick={handleRefreshTeachers}
          >
            刷新教员/班主任
          </Button>
          
          <Button
            icon={<SaveOutlined />}
            onClick={() => handleSave()}
            loading={saving}
          >
            保存
          </Button>
          
          <Button
            icon={<FileExcelOutlined />}
            onClick={handleExportExcel}
          >
            导出Excel
          </Button>
        </Space>
        
        {/* 汇总统计 */}
        <Row gutter={24}>
          <Col span={4}>
            <Statistic title="总档案人数" value={totalStats.totalArchive} suffix="人" />
          </Col>
          <Col span={4}>
            <Statistic title="需就业人数" value={totalStats.totalNeedEmployment} suffix="人" />
          </Col>
          <Col span={4}>
            <Statistic title="实际就业人数" value={totalStats.totalActualEmployment} suffix="人" />
          </Col>
          <Col span={4}>
            <Statistic 
              title="整体就业率" 
              value={totalStats.employmentRate || 0} 
              suffix="%" 
            />
          </Col>
          <Col span={4}>
            <Statistic 
              title="达标率" 
              value={totalStats.achievementRate || 0} 
              suffix="%" 
            />
          </Col>
          <Col span={4}>
            <Statistic title="平均薪资" value={totalStats.avgSalary} prefix="¥" />
          </Col>
        </Row>
      </Card>

      {/* 数据表格 */}
      <Card>
        <Table
          columns={columns}
          dataSource={dataSource}
          rowKey="key"
          loading={loading}
          scroll={{ x: 1800, y: 'calc(100vh - 400px)' }}
          pagination={false}
          size="small"
          bordered
        />
      </Card>
    </div>
  )
}

export default EmploymentSummaryTable
