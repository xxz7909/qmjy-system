/**
 * 005校区每日咨询量汇总表
 * 严格按照Excel表格结构实现
 * 动态从配置中心获取分类规则
 * 
 * 功能：
 * 1. 按媒体来源分类汇总（网络-SEM+新媒体、常规网络-SEM、网络-新媒体、口碑、渠道等）
 * 2. 咨询师列表动态接入
 * 3. 日期DatePicker筛选
 * 4. 报名数据分类：短期、长期、学三、学二、学一
 */
import React, { useState, useEffect, useCallback, useMemo } from 'react'
import {
  Card,
  Table,
  DatePicker,
  Space,
  Typography,
  message,
  Tabs,
  Spin,
  Button,
  Row,
  Col,
  Select,
  Divider,
  Alert,
} from 'antd'

const { RangePicker } = DatePicker
import {
  ReloadOutlined,
  ExportOutlined,
  SettingOutlined,
} from '@ant-design/icons'
import type { ColumnsType } from 'antd/es/table'
import dayjs from 'dayjs'
import { useCampusStore } from '@/stores/campusStore'
import { NoCopyContainer } from '@/components/common'
import * as consultApi from '@/pages/consult/type-count-system/api'
import { getConsultantNames } from '@/services/consult/consultantList'
import type { ConsultationRecord, ConsultationQueryParams } from '@/pages/consult/type-count-system/types'
import { useMediaSourceConfig } from '@/hooks/useMediaSourceConfig'

const { Title, Text } = Typography
const { Option } = Select

// Tab类型定义 - 按Excel TAB顺序
type TabKey = 
  | 'network-sem-newmedia'  // 网络-SEM+新媒体
  | 'network-sem'           // 常规网络-SEM
  | 'network-newmedia'      // 网络-新媒体
  | 'reputation'            // 口碑
  | 'channel'               // 渠道
  | 'sem-newmedia-reputation-channel' // SEM+新媒体+口碑+渠道
  | 'total'                 // 汇总合计

// 报名统计数据
interface EnrollmentStats {
  短: number
  长: number
  学三: number
  学二: number
  学一: number
  total: number
}

// 咨询师汇总数据
interface ConsultantSummary {
  key: string
  consultant: string       // 分析顾问师
  dailyConsult: number     // 日咨询量
  dailyVisit: number       // 日上门量
  dailyEnroll: number      // 日报名
  monthConsult: number     // 月总咨询量
  monthVisit: number       // 月总上门量
  monthEnrollCount: number // 月总报名
  monthVisitRate: number   // 月上门率
  monthEnrollRate: number  // 月总转化率
  monthFaceEnrollRate: number // 月当面转化率
  enrolled: number         // 订座
}

// 来源分组汇总数据
interface SourceGroupSummary {
  key: string
  sourceName: string
  dailyConsult: number
  dailyVisit: number
  dailyEnroll: number
  monthConsult: number
  monthVisit: number
  monthEnrollCount: number
  monthVisitRate: number
  monthFaceEnrollRate: number
  enrolled: number
}

// Tab配置接口（保留类型定义供后续使用）
interface TabConfigItem {
  key: TabKey
  label: string
  description: string
}

// 默认Tab配置（动态配置加载失败时使用）
const DEFAULT_TAB_CONFIG: TabConfigItem[] = [
  { key: 'network-sem-newmedia', label: '网络-SEM+新媒体', description: '网络渠道的SEM和新媒体汇总' },
  { key: 'network-sem', label: '常规网络-SEM', description: '常规网络SEM渠道' },
  { key: 'network-newmedia', label: '网络-新媒体', description: '网络新媒体渠道' },
  { key: 'reputation', label: '口碑', description: '口碑渠道' },
  { key: 'channel', label: '渠道', description: '渠道来源' },
  { key: 'sem-newmedia-reputation-channel', label: 'SEM+新媒体+口碑+渠道', description: '所有主要渠道汇总' },
  { key: 'total', label: '汇总合计', description: '所有数据汇总' },
]

const DailyConsultingSummary: React.FC = () => {
  // 从配置中心动态获取分类规则
  const { 
    新媒体平台列表,
    SEM平台列表,
    classification,
    loading: configLoading,
    error: configError,
    reload: reloadConfig,
    fullConfigTree,
  } = useMediaSourceConfig()

  // 动态生成TAB配置（按配置中心sort_order排序）
  const TAB_CONFIG = useMemo((): TabConfigItem[] => {
    const items: TabConfigItem[] = []
    
    // 网络相关tabs（需要展开为多个子tab）
    const networkCategory = fullConfigTree.categories.find(c => c.name === '网络')
    if (networkCategory && networkCategory.sources.length > 0) {
      // 网络-SEM+新媒体（组合tab）
      items.push({ key: 'network-sem-newmedia', label: '网络-SEM+新媒体', description: '网络渠道的SEM和新媒体汇总' })
      
      // 按配置中心顺序添加网络子类别
      networkCategory.sources.forEach(source => {
        if (source.name.includes('SEM')) {
          items.push({ key: 'network-sem', label: '常规网络-SEM', description: '常规网络SEM渠道' })
        } else if (source.name.includes('新媒体')) {
          items.push({ key: 'network-newmedia', label: '网络-新媒体', description: '网络新媒体渠道' })
        }
      })
    }
    
    // 其他量来源类别
    fullConfigTree.categories.forEach(category => {
      if (category.name === '网络') return // 已处理
      
      let tabKey: TabKey = 'total'
      let label = category.name
      let description = `${category.name}来源`
      
      switch (category.name) {
        case '口碑':
          tabKey = 'reputation'
          description = '口碑渠道'
          break
        case '渠道':
          tabKey = 'channel'
          description = '渠道来源'
          break
        default:
          // 其他量来源直接使用名称
          return
      }
      
      if (!items.find(i => i.key === tabKey)) {
        items.push({ key: tabKey, label, description })
      }
    })
    
    // 添加组合tab和汇总tab
    items.push({ key: 'sem-newmedia-reputation-channel', label: 'SEM+新媒体+口碑+渠道', description: '所有主要渠道汇总' })
    items.push({ key: 'total', label: '汇总合计', description: '所有数据汇总' })
    
    // 如果动态配置为空，使用默认配置
    return items.length > 2 ? items : DEFAULT_TAB_CONFIG
  }, [fullConfigTree])

  const { currentCampus, getAllCampuses, setCampus } = useCampusStore()
  const allCampuses = getAllCampuses()
  
  // 校区选择 - 与全局校区选择器状态绑定
  const activeCampus = currentCampus || '全部'

  // 处理校区变更
  const handleCampusChange = (value: string | undefined) => {
    setCampus(value || '')
  }

  const [loading, setLoading] = useState(false)
  const [rawData, setRawData] = useState<ConsultationRecord[]>([])
  const [activeTab, setActiveTab] = useState<TabKey>('network-sem-newmedia')
  
  // 日期范围选择
  const [dateRange, setDateRange] = useState<[dayjs.Dayjs, dayjs.Dayjs]>([
    dayjs().startOf('month'),
    dayjs()
  ])
  
  // 咨询师列表
  const [consultants, setConsultants] = useState<string[]>([])
  const [selectedConsultant, setSelectedConsultant] = useState<string | undefined>(undefined)

  // 加载咨询师列表
  const loadConsultants = useCallback(async () => {
    try {
      // 如果选择全部校区，不传campus参数获取所有咨询师
      const names = currentCampus ? await getConsultantNames(currentCampus) : await getConsultantNames()
      setConsultants(names)
    } catch (error) {
      console.error('加载咨询师列表失败:', error)
      setConsultants([])
    }
  }, [currentCampus])

  // 加载数据
  const loadData = useCallback(async () => {
    setLoading(true)
    try {
      const params: ConsultationQueryParams = {
        // 如果选择全部校区，不传campus参数
        ...(currentCampus ? { campus: currentCampus } : {}),
        start_date: dateRange[0].format('YYYY-MM-DD'),
        end_date: dateRange[1].format('YYYY-MM-DD'),
        page: 1,
        page_size: 1000,
      }
      
      const response = await consultApi.getConsultationRecords(params)
      setRawData(response.数据列表)
    } catch (error) {
      console.error('加载数据失败:', error)
      message.error('加载数据失败')
    } finally {
      setLoading(false)
    }
  }, [currentCampus, dateRange])

  useEffect(() => {
    loadConsultants()
  }, [loadConsultants])

  useEffect(() => {
    loadData()
  }, [loadData])

  // 根据Tab和咨询师过滤数据 - 使用配置中心动态规则
  const getFilteredData = useCallback((tabKey: TabKey, data: ConsultationRecord[]): ConsultationRecord[] => {
    let filtered = data
    
    // 排除无效量和不算量
    filtered = filtered.filter(r => r.是否无效量 !== 1 && r.是否不算量 !== 1)
    
    // 按咨询师筛选
    if (selectedConsultant) {
      filtered = filtered.filter(r => r.咨询师 === selectedConsultant)
    }
    
    // 按Tab筛选 - 使用配置中心的动态列表
    switch (tabKey) {
      case 'network-sem-newmedia':
        return filtered.filter(r => r.量来源 === '网络')
      case 'network-sem':
        return filtered.filter(r => 
          r.量来源 === '网络' && 
          !classification.isNewMedia(r.媒体来源)
        )
      case 'network-newmedia':
        return filtered.filter(r => 
          r.量来源 === '网络' && 
          classification.isNewMedia(r.媒体来源)
        )
      case 'reputation':
        return filtered.filter(r => r.量来源 === '口碑')
      case 'channel':
        return filtered.filter(r => r.量来源 === '渠道')
      case 'sem-newmedia-reputation-channel':
        return filtered.filter(r => ['网络', '口碑', '渠道'].includes(r.量来源 || ''))
      case 'total':
        return filtered
      default:
        return filtered
    }
  }, [selectedConsultant, classification])

  // 计算报名统计 - 按短期、长期、学三、学二、学一分类
  const calculateEnrollmentStats = useCallback((data: ConsultationRecord[]): EnrollmentStats => {
    const enrolledRecords = data.filter(r => r.是否报名 === 1)
    
    const stats: EnrollmentStats = {
      短: 0,
      长: 0,
      学三: 0,
      学二: 0,
      学一: 0,
      total: enrolledRecords.length,
    }
    
    enrolledRecords.forEach(r => {
      const type = r.长期短期 || ''
      if (type.includes('短') || type === '短期') {
        stats.短++
      } else if (type.includes('长') || type === '长期') {
        stats.长++
      } else if (type.includes('学三') || type === '学三') {
        stats.学三++
      } else if (type.includes('学二') || type === '学二') {
        stats.学二++
      } else if (type.includes('学一') || type === '学一') {
        stats.学一++
      }
    })
    
    return stats
  }, [])

  // 按咨询师汇总数据
  const getSummaryByConsultant = useCallback((tabKey: TabKey): ConsultantSummary[] => {
    const filteredData = getFilteredData(tabKey, rawData)
    const endDate = dateRange[1].format('YYYY-MM-DD')
    
    // 获取当月所有的咨询师（包括本校区配置的和数据中有的）
    const consultantSet = new Set<string>(consultants)
    filteredData.forEach(r => {
      if (r.咨询师) consultantSet.add(r.咨询师)
    })
    
    // 按咨询师分组
    const consultantMap = new Map<string, {
      dailyRecords: ConsultationRecord[]
      monthRecords: ConsultationRecord[]
    }>()
    
    // 初始化所有咨询师
    Array.from(consultantSet).forEach(name => {
      consultantMap.set(name, { dailyRecords: [], monthRecords: [] })
    })
    
    filteredData.forEach(record => {
      const consultant = record.咨询师 || '未分配'
      if (!consultantMap.has(consultant)) {
        consultantMap.set(consultant, { dailyRecords: [], monthRecords: [] })
      }
      const data = consultantMap.get(consultant)!
      data.monthRecords.push(record)
      
      // 日数据使用日期范围的结束日期
      const recordDate = record.登记日期 ? dayjs(record.登记日期).format('YYYY-MM-DD') : ''
      if (recordDate === endDate) {
        data.dailyRecords.push(record)
      }
    })
    
    const result: ConsultantSummary[] = []
    consultantMap.forEach((data, consultant) => {
      if (consultant === '未分配' && data.monthRecords.length === 0) return
      
      const monthVisit = data.monthRecords.filter(r => r.是否上门 === 1).length
      const monthEnroll = data.monthRecords.filter(r => r.是否报名 === 1).length
      const monthConsult = data.monthRecords.length
      
      result.push({
        key: consultant,
        consultant,
        dailyConsult: data.dailyRecords.length,
        dailyVisit: data.dailyRecords.filter(r => r.是否上门 === 1).length,
        dailyEnroll: data.dailyRecords.filter(r => r.是否报名 === 1).length,
        monthConsult,
        monthVisit,
        monthEnrollCount: monthEnroll,
        monthVisitRate: monthConsult > 0 ? (monthVisit / monthConsult * 100) : 0,
        monthEnrollRate: monthConsult > 0 ? (monthEnroll / monthConsult * 100) : 0,
        monthFaceEnrollRate: monthVisit > 0 ? (monthEnroll / monthVisit * 100) : 0,
        enrolled: data.monthRecords.filter(r => r.是否订座 === 1).length,
      })
    })
    
    return result.sort((a, b) => b.monthConsult - a.monthConsult)
  }, [rawData, dateRange, consultants, getFilteredData])

  // 计算各来源分组的汇总（用于汇总合计Tab）
  const getSourceGroupSummaries = useMemo((): SourceGroupSummary[] => {
    const sourceGroups: { key: TabKey; name: string }[] = [
      { key: 'network-sem', name: '常规网络-SEM' },
      { key: 'network-newmedia', name: '网络-新媒体' },
      { key: 'reputation', name: '口碑' },
      { key: 'channel', name: '渠道' },
    ]
    
    return sourceGroups.map(group => {
      const consultantData = getSummaryByConsultant(group.key)
      const totals = consultantData.reduce((acc, row) => ({
        dailyConsult: acc.dailyConsult + row.dailyConsult,
        dailyVisit: acc.dailyVisit + row.dailyVisit,
        dailyEnroll: acc.dailyEnroll + row.dailyEnroll,
        monthConsult: acc.monthConsult + row.monthConsult,
        monthVisit: acc.monthVisit + row.monthVisit,
        monthEnrollCount: acc.monthEnrollCount + row.monthEnrollCount,
        enrolled: acc.enrolled + row.enrolled,
      }), { dailyConsult: 0, dailyVisit: 0, dailyEnroll: 0, monthConsult: 0, monthVisit: 0, monthEnrollCount: 0, enrolled: 0 })
      
      return {
        key: group.key,
        sourceName: group.name,
        ...totals,
        monthVisitRate: totals.monthConsult > 0 ? (totals.monthVisit / totals.monthConsult * 100) : 0,
        monthFaceEnrollRate: totals.monthVisit > 0 ? (totals.monthEnrollCount / totals.monthVisit * 100) : 0,
      }
    })
  }, [getSummaryByConsultant])

  // 计算Tab统计数据
  const currentTabStats = useMemo(() => {
    const filteredData = getFilteredData(activeTab, rawData)
    const endDate = dateRange[1].format('YYYY-MM-DD')
    
    // 日数据使用日期范围的结束日期
    const todayData = filteredData.filter(r => {
      const recordDate = r.登记日期 ? dayjs(r.登记日期).format('YYYY-MM-DD') : ''
      return recordDate === endDate
    })
    
    const monthVisit = filteredData.filter(r => r.是否上门 === 1).length
    const monthEnroll = filteredData.filter(r => r.是否报名 === 1).length
    const monthInvalid = rawData.filter(r => r.是否无效量 === 1).length
    
    const enrollmentStats = calculateEnrollmentStats(filteredData)
    
    return {
      monthConsult: filteredData.length,
      monthVisit,
      monthEnroll,
      monthInvalid,
      monthVisitRate: filteredData.length > 0 ? (monthVisit / filteredData.length * 100) : 0,
      monthEnrollRate: monthVisit > 0 ? (monthEnroll / monthVisit * 100) : 0,
      dailyConsult: todayData.length,
      dailyVisit: todayData.filter(r => r.是否上门 === 1).length,
      enrollment: enrollmentStats,
    }
  }, [rawData, activeTab, dateRange, getFilteredData, calculateEnrollmentStats])

  // 获取Tab的标题
  const getTabTitle = (tabKey: TabKey) => {
    const tabConfig = TAB_CONFIG.find(t => t.key === tabKey)
    return tabConfig?.label || ''
  }

  // 表格列定义
  const columns: ColumnsType<ConsultantSummary> = [
    {
      title: '分析顾问师',
      dataIndex: 'consultant',
      key: 'consultant',
      width: 100,
      fixed: 'left',
    },
    {
      title: '日咨询量',
      dataIndex: 'dailyConsult',
      key: 'dailyConsult',
      width: 80,
      align: 'center',
    },
    {
      title: '日上门量',
      dataIndex: 'dailyVisit',
      key: 'dailyVisit',
      width: 80,
      align: 'center',
    },
    {
      title: '日报名',
      dataIndex: 'dailyEnroll',
      key: 'dailyEnroll',
      width: 70,
      align: 'center',
    },
    {
      title: '月总咨询量',
      dataIndex: 'monthConsult',
      key: 'monthConsult',
      width: 90,
      align: 'center',
    },
    {
      title: '月总上门',
      dataIndex: 'monthVisit',
      key: 'monthVisit',
      width: 80,
      align: 'center',
    },
    {
      title: '月报名量',
      dataIndex: 'monthEnrollCount',
      key: 'monthEnrollCount',
      width: 80,
      align: 'center',
    },
    {
      title: '月上门率',
      dataIndex: 'monthVisitRate',
      key: 'monthVisitRate',
      width: 80,
      align: 'center',
      render: (val: number) => val > 0 ? `${val.toFixed(1)}%` : '-',
    },
    {
      title: '月总转化率',
      dataIndex: 'monthEnrollRate',
      key: 'monthEnrollRate',
      width: 90,
      align: 'center',
      render: (val: number) => val > 0 ? `${val.toFixed(1)}%` : '-',
    },
    {
      title: '月当面转化率',
      dataIndex: 'monthFaceEnrollRate',
      key: 'monthFaceEnrollRate',
      width: 100,
      align: 'center',
      render: (val: number) => val > 0 ? `${val.toFixed(1)}%` : '-',
    },
    {
      title: '订座',
      dataIndex: 'enrolled',
      key: 'enrolled',
      width: 60,
      align: 'center',
    },
  ]

  // 汇总合计Tab的来源分组列
  const sourceGroupColumns: ColumnsType<SourceGroupSummary> = [
    {
      title: '分析顾问师',
      dataIndex: 'sourceName',
      key: 'sourceName',
      width: 120,
      fixed: 'left',
    },
    {
      title: '日咨询量',
      dataIndex: 'dailyConsult',
      key: 'dailyConsult',
      width: 80,
      align: 'center',
    },
    {
      title: '日上门量',
      dataIndex: 'dailyVisit',
      key: 'dailyVisit',
      width: 80,
      align: 'center',
    },
    {
      title: '日报名',
      dataIndex: 'dailyEnroll',
      key: 'dailyEnroll',
      width: 70,
      align: 'center',
    },
    {
      title: '月总咨询量',
      dataIndex: 'monthConsult',
      key: 'monthConsult',
      width: 90,
      align: 'center',
    },
    {
      title: '月总上门',
      dataIndex: 'monthVisit',
      key: 'monthVisit',
      width: 80,
      align: 'center',
    },
    {
      title: '月报名量',
      dataIndex: 'monthEnrollCount',
      key: 'monthEnrollCount',
      width: 80,
      align: 'center',
    },
    {
      title: '月上门率',
      dataIndex: 'monthVisitRate',
      key: 'monthVisitRate',
      width: 80,
      align: 'center',
      render: (val: number) => val > 0 ? `${val.toFixed(1)}%` : '-',
    },
    {
      title: '月当面转化率',
      dataIndex: 'monthFaceEnrollRate',
      key: 'monthFaceEnrollRate',
      width: 100,
      align: 'center',
      render: (val: number) => val > 0 ? `${val.toFixed(1)}%` : '-',
    },
    {
      title: '订座',
      dataIndex: 'enrolled',
      key: 'enrolled',
      width: 60,
      align: 'center',
    },
  ]

  const summaryData = getSummaryByConsultant(activeTab)

  // 计算当前Tab数据的合计
  const calculateTotals = (data: ConsultantSummary[]) => {
    return data.reduce(
      (acc, row) => ({
        dailyConsult: acc.dailyConsult + row.dailyConsult,
        dailyVisit: acc.dailyVisit + row.dailyVisit,
        dailyEnroll: acc.dailyEnroll + row.dailyEnroll,
        monthConsult: acc.monthConsult + row.monthConsult,
        monthVisit: acc.monthVisit + row.monthVisit,
        monthEnrollCount: acc.monthEnrollCount + row.monthEnrollCount,
        enrolled: acc.enrolled + row.enrolled,
      }),
      { dailyConsult: 0, dailyVisit: 0, dailyEnroll: 0, monthConsult: 0, monthVisit: 0, monthEnrollCount: 0, enrolled: 0 }
    )
  }

  // 渲染统计头部区域
  const renderStatsHeader = () => {
    const { enrollment } = currentTabStats
    const tabLabel = getTabTitle(activeTab)
    
    return (
      <div style={{ 
        background: '#FFF8E1', 
        padding: '12px 16px', 
        marginBottom: 16, 
        borderRadius: 4,
        border: '1px solid #FFD54F'
      }}>
        <Row gutter={24} align="middle">
          <Col>
            <Text strong>{tabLabel}月咨询总量：</Text>
            <Text>{currentTabStats.monthConsult}</Text>
          </Col>
          <Col>
            <Text strong>月总上门量：</Text>
            <Text>{currentTabStats.monthVisit}</Text>
          </Col>
          <Col>
            <Text strong>月报名数量：</Text>
            <Text>
              <span style={{ color: '#1890ff' }}>短{enrollment.短}</span>
              {' '}
              <span style={{ color: '#52c41a' }}>长{enrollment.长}</span>
              {' '}
              <span style={{ color: '#722ed1' }}>学三{enrollment.学三}</span>
              {' '}
              <span style={{ color: '#fa8c16' }}>学二{enrollment.学二}</span>
              {' '}
              <span style={{ color: '#eb2f96' }}>学一{enrollment.学一}</span>
            </Text>
          </Col>
          <Col>
            <Text strong>月{tabLabel.includes('网络') ? '网络' : ''}无效量数量：</Text>
            <Text style={{ color: '#f5222d' }}>{currentTabStats.monthInvalid}</Text>
          </Col>
        </Row>
        <Row gutter={24} style={{ marginTop: 8 }}>
          <Col>
            <Text strong>日咨询量：</Text>
            <Text>{currentTabStats.dailyConsult}</Text>
          </Col>
          <Col>
            <Text strong>日上门量：</Text>
            <Text>{currentTabStats.dailyVisit}</Text>
          </Col>
          <Col>
            <Text strong>月电话总上门转化率：</Text>
            <Text>{currentTabStats.monthVisitRate.toFixed(1)}%</Text>
          </Col>
          <Col>
            <Text strong>月度总转化率：</Text>
            <Text>-</Text>
          </Col>
          <Col>
            <Text strong>月退费人数：</Text>
            <Text>0</Text>
          </Col>
          <Col>
            <Text strong>月退费率：</Text>
            <Text>-</Text>
          </Col>
        </Row>
      </div>
    )
  }

  // 渲染咨询师明细表格
  const renderConsultantTable = () => {
    const totals = calculateTotals(summaryData)
    const monthVisitRate = totals.monthConsult > 0 ? (totals.monthVisit / totals.monthConsult * 100) : 0
    const monthEnrollRate = totals.monthConsult > 0 ? (totals.monthEnrollCount / totals.monthConsult * 100) : 0
    const monthFaceEnrollRate = totals.monthVisit > 0 ? (totals.monthEnrollCount / totals.monthVisit * 100) : 0

    return (
      <Table
        columns={columns}
        dataSource={summaryData}
        rowKey="key"
        size="small"
        scroll={{ x: 1050 }}
        pagination={false}
        bordered
        summary={() => (
          <Table.Summary fixed>
            <Table.Summary.Row style={{ background: '#fafafa', fontWeight: 'bold' }}>
              <Table.Summary.Cell index={0}>合计</Table.Summary.Cell>
              <Table.Summary.Cell index={1} align="center">{totals.dailyConsult}</Table.Summary.Cell>
              <Table.Summary.Cell index={2} align="center">{totals.dailyVisit}</Table.Summary.Cell>
              <Table.Summary.Cell index={3} align="center">{totals.dailyEnroll}</Table.Summary.Cell>
              <Table.Summary.Cell index={4} align="center">{totals.monthConsult}</Table.Summary.Cell>
              <Table.Summary.Cell index={5} align="center">{totals.monthVisit}</Table.Summary.Cell>
              <Table.Summary.Cell index={6} align="center">{totals.monthEnrollCount}</Table.Summary.Cell>
              <Table.Summary.Cell index={7} align="center">{monthVisitRate > 0 ? `${monthVisitRate.toFixed(1)}%` : '-'}</Table.Summary.Cell>
              <Table.Summary.Cell index={8} align="center">{monthEnrollRate > 0 ? `${monthEnrollRate.toFixed(1)}%` : '-'}</Table.Summary.Cell>
              <Table.Summary.Cell index={9} align="center">{monthFaceEnrollRate > 0 ? `${monthFaceEnrollRate.toFixed(1)}%` : '-'}</Table.Summary.Cell>
              <Table.Summary.Cell index={10} align="center">{totals.enrolled}</Table.Summary.Cell>
            </Table.Summary.Row>
          </Table.Summary>
        )}
      />
    )
  }

  // 渲染汇总合计Tab（按来源分组显示）
  const renderTotalSummaryTab = () => {
    return (
      <div>
        {/* 渲染各来源分组的汇总表 */}
        <Table
          columns={sourceGroupColumns}
          dataSource={getSourceGroupSummaries}
          rowKey="key"
          size="small"
          scroll={{ x: 950 }}
          pagination={false}
          bordered
          summary={(data) => {
            const grandTotals = data.reduce((acc, row) => ({
              dailyConsult: acc.dailyConsult + row.dailyConsult,
              dailyVisit: acc.dailyVisit + row.dailyVisit,
              dailyEnroll: acc.dailyEnroll + row.dailyEnroll,
              monthConsult: acc.monthConsult + row.monthConsult,
              monthVisit: acc.monthVisit + row.monthVisit,
              monthEnrollCount: acc.monthEnrollCount + row.monthEnrollCount,
              enrolled: acc.enrolled + row.enrolled,
            }), { dailyConsult: 0, dailyVisit: 0, dailyEnroll: 0, monthConsult: 0, monthVisit: 0, monthEnrollCount: 0, enrolled: 0 })
            
            const visitRate = grandTotals.monthConsult > 0 ? (grandTotals.monthVisit / grandTotals.monthConsult * 100) : 0
            const faceEnrollRate = grandTotals.monthVisit > 0 ? (grandTotals.monthEnrollCount / grandTotals.monthVisit * 100) : 0
            
            return (
              <Table.Summary fixed>
                <Table.Summary.Row style={{ background: '#fff7e6', fontWeight: 'bold' }}>
                  <Table.Summary.Cell index={0}>合计</Table.Summary.Cell>
                  <Table.Summary.Cell index={1} align="center">{grandTotals.dailyConsult}</Table.Summary.Cell>
                  <Table.Summary.Cell index={2} align="center">{grandTotals.dailyVisit}</Table.Summary.Cell>
                  <Table.Summary.Cell index={3} align="center">{grandTotals.dailyEnroll}</Table.Summary.Cell>
                  <Table.Summary.Cell index={4} align="center">{grandTotals.monthConsult}</Table.Summary.Cell>
                  <Table.Summary.Cell index={5} align="center">{grandTotals.monthVisit}</Table.Summary.Cell>
                  <Table.Summary.Cell index={6} align="center">{grandTotals.monthEnrollCount}</Table.Summary.Cell>
                  <Table.Summary.Cell index={7} align="center">{visitRate > 0 ? `${visitRate.toFixed(1)}%` : '-'}</Table.Summary.Cell>
                  <Table.Summary.Cell index={8} align="center">{faceEnrollRate > 0 ? `${faceEnrollRate.toFixed(1)}%` : '-'}</Table.Summary.Cell>
                  <Table.Summary.Cell index={9} align="center">{grandTotals.enrolled}</Table.Summary.Cell>
                </Table.Summary.Row>
              </Table.Summary>
            )
          }}
        />
        
        <Divider />
        
        <Title level={5}>清美教育（{activeCampus}）咨询量汇总合计</Title>
        
        <Row gutter={16} style={{ marginTop: 16 }}>
          <Col span={6}>
            <Card size="small" style={{ textAlign: 'center' }}>
              <div style={{ fontSize: 12, color: '#666' }}>月咨询总量</div>
              <div style={{ fontSize: 24, fontWeight: 'bold', color: '#1890ff' }}>
                {currentTabStats.monthConsult}
              </div>
            </Card>
          </Col>
          <Col span={6}>
            <Card size="small" style={{ textAlign: 'center' }}>
              <div style={{ fontSize: 12, color: '#666' }}>月总上门</div>
              <div style={{ fontSize: 24, fontWeight: 'bold', color: '#52c41a' }}>
                {currentTabStats.monthVisit}
              </div>
            </Card>
          </Col>
          <Col span={6}>
            <Card size="small" style={{ textAlign: 'center' }}>
              <div style={{ fontSize: 12, color: '#666' }}>月总转化率</div>
              <div style={{ fontSize: 24, fontWeight: 'bold' }}>
                {currentTabStats.monthVisitRate.toFixed(1)}%
              </div>
            </Card>
          </Col>
          <Col span={6}>
            <Card size="small" style={{ textAlign: 'center' }}>
              <div style={{ fontSize: 12, color: '#666' }}>月汇度总数</div>
              <div style={{ fontSize: 24, fontWeight: 'bold' }}>
                -
              </div>
            </Card>
          </Col>
        </Row>
      </div>
    )
  }

  return (
    <NoCopyContainer warningMessage="咨询部门数据禁止复制">
      <Card>
        {/* 标题和筛选区域 */}
        <div style={{ marginBottom: 16 }}>
          <Row justify="space-between" align="middle">
            <Col>
              <Title level={4} style={{ margin: 0 }}>
                清美教育（{activeCampus}）{getTabTitle(activeTab)} 月度总咨询量汇总表{dateRange[1].format('M月D日')}
              </Title>
            </Col>
            <Col>
              <Space>
                <Text>当前校区:</Text>
                <Select
                  value={currentCampus || undefined}
                  onChange={handleCampusChange}
                  style={{ width: 140 }}
                  allowClear
                  placeholder="全部校区"
                >
                  {allCampuses.map(campus => (
                    <Option key={campus.name} value={campus.name}>{campus.name}</Option>
                  ))}
                </Select>
                <Text>日期:</Text>
                <RangePicker
                  value={dateRange}
                  onChange={(dates) => {
                    if (dates && dates[0] && dates[1]) {
                      setDateRange([dates[0], dates[1]])
                    }
                  }}
                  format="YYYY-MM-DD"
                  allowClear={false}
                />
                <Text>咨询师:</Text>
                <Select
                  value={selectedConsultant}
                  onChange={setSelectedConsultant}
                  style={{ width: 120 }}
                  allowClear
                  placeholder="全部"
                >
                  {consultants.map(name => (
                    <Option key={name} value={name}>{name}</Option>
                  ))}
                </Select>
                <Button icon={<ReloadOutlined />} onClick={loadData}>刷新</Button>
                <Button icon={<ExportOutlined />}>导出</Button>
              </Space>
            </Col>
          </Row>
        </div>

        {/* Tab切换 */}
        <Tabs
          activeKey={activeTab}
          onChange={(key) => setActiveTab(key as TabKey)}
          items={TAB_CONFIG.map(item => ({
            key: item.key,
            label: item.label,
          }))}
          style={{ marginBottom: 16 }}
        />

        {/* 统计头部 */}
        {renderStatsHeader()}

        {/* 数据表格 */}
        <Spin spinning={loading}>
          {activeTab === 'total' ? (
            renderTotalSummaryTab()
          ) : (
            <>
              <Title level={5} style={{ marginTop: 0 }}>
                {getTabTitle(activeTab)} 月度总咨询量报名情况表
              </Title>
              {renderConsultantTable()}
            </>
          )}
        </Spin>
      </Card>
    </NoCopyContainer>
  )
}

export default DailyConsultingSummary
