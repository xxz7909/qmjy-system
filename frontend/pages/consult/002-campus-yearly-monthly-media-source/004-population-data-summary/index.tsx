/**
 * 004校区各类人群数据汇总
 * 按人群类型（大学生、高中、三校生、初中生、空白）分析转化率
 * 根据配置中心规则：网络（新媒体平台、常规SEM、合作伙伴、免费推广）、渠道、口碑、校区新媒体
 * 动态从配置中心获取分类规则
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
  Switch,
  Alert,
} from 'antd'
import {
  ReloadOutlined,
  SettingOutlined,
} from '@ant-design/icons'
import type { ColumnsType } from 'antd/es/table'
import dayjs from 'dayjs'
import { useCampusStore } from '@/stores/campusStore'
import { NoCopyContainer } from '@/components/common'
import * as consultApi from '@/pages/consult/type-count-system/api'
import type { ConsultationRecord, ConsultationQueryParams } from '@/pages/consult/type-count-system/types'
import { useMediaSourceConfig } from '@/hooks/useMediaSourceConfig'

const { Title, Text } = Typography
const { RangePicker } = DatePicker

// 人群类型 - 高中和三校生分开统计
const POPULATION_TYPES = ['大学生', '高中', '三校生', '初中生', '空白'] as const
type PopulationType = typeof POPULATION_TYPES[number]

// Tab类型
type TabKey = 'network' | 'channel' | 'wordOfMouth' | 'campusMedia' | 'total'

// 网络子分类Tab
type NetworkSubTab = 'newMedia' | 'sem' | 'partner' | 'freePromotion' | 'all'

// 根据学历判断人群类型 - 高中和三校生分开统计
const getPopulationType = (education: string | null): PopulationType => {
  if (!education) return '空白'
  const edu = education.trim()
  if (['大专', '本科', '硕士', '大专应届', '本科待业', '大学生'].includes(edu)) {
    return '大学生'
  }
  if (['高中', '高中在读', '高中应届'].includes(edu)) {
    return '高中'
  }
  if (['三校生', '三校生应届', '三校生在读', '中专', '中专应届', '中专在读'].includes(edu)) {
    return '三校生'
  }
  if (['初中', '初中待业', '初中在读'].includes(edu)) {
    return '初中生'
  }
  return '空白'
}

// 计算率的函数（上门率 = 上门/咨询量，总转 = 报名/咨询量）
const calcRate = (numerator: number, denominator: number): string => {
  if (denominator === 0) return '-'
  return (numerator / denominator * 100).toFixed(2) + '%'
}

// 人群统计数据接口
interface PopulationStats {
  咨询量: number
  上门: number
  报名: number
}

// 行数据接口 - 高中和三校生分开
interface RowData {
  key: string
  name: string
  isSubtotal?: boolean
  isTotal?: boolean
  合计: PopulationStats
  大学生: PopulationStats
  高中: PopulationStats
  三校生: PopulationStats
  初中生: PopulationStats
  空白: PopulationStats
}

const PopulationDataSummary: React.FC = () => {
  // 从配置中心动态获取分类规则
  const { 
    新媒体平台列表,
    SEM平台列表,
    合作伙伴平台列表,
    免费推广列表,
    口碑类型列表,
    classification,
    loading: configLoading,
    error: configError,
    reload: reloadConfig,
    fullConfigTree,
  } = useMediaSourceConfig()

  // 动态生成主Tab配置（按配置中心sort_order排序）
  const dynamicTabItems = useMemo(() => {
    const items: { key: string; label: string; category: string }[] = []
    fullConfigTree.categories.forEach(category => {
      let tabKey = ''
      let label = ''
      switch (category.name) {
        case '网络':
          tabKey = 'network'
          label = '网络按人群转化率'
          break
        case '渠道':
          tabKey = 'channel'
          label = '渠道按人群转化率'
          break
        case '口碑':
          tabKey = 'wordOfMouth'
          label = '口碑按人群转化率'
          break
        case '校区新媒体':
          tabKey = 'campusMedia'
          label = '校区新媒体按人群转化率'
          break
        default:
          tabKey = category.name
          label = `${category.name}按人群转化率`
      }
      if (tabKey && !items.find(i => i.key === tabKey)) {
        items.push({ key: tabKey, label, category: category.name })
      }
    })
    // 添加汇总tab
    items.push({ key: 'total', label: '汇总', category: '汇总' })
    return items
  }, [fullConfigTree])

  // 动态生成网络子Tab配置
  const dynamicNetworkSubTabs = useMemo(() => {
    const items: { key: string; label: string }[] = [{ key: 'all', label: '全部' }]
    const networkCategory = fullConfigTree.categories.find(c => c.name === '网络')
    if (networkCategory) {
      networkCategory.sources.forEach(source => {
        let tabKey = ''
        if (source.name.includes('新媒体')) tabKey = 'newMedia'
        else if (source.name.includes('SEM')) tabKey = 'sem'
        else if (source.name.includes('合作伙伴')) tabKey = 'partner'
        else if (source.name.includes('免费推广')) tabKey = 'freePromotion'
        else tabKey = source.name
        if (!items.find(i => i.key === tabKey)) {
          items.push({ key: tabKey, label: source.name })
        }
      })
    }
    return items
  }, [fullConfigTree])

  const { currentCampus, getAllCampuses, setCampus } = useCampusStore()
  const allCampuses = getAllCampuses()
  const defaultCampus = allCampuses[0]?.name ?? '盛邦校区'
  const activeCampus = currentCampus ?? defaultCampus

  useEffect(() => {
    if (!currentCampus && defaultCampus) {
      setCampus(defaultCampus)
    }
  }, [currentCampus, defaultCampus, setCampus])

  const [loading, setLoading] = useState(false)
  const [rawData, setRawData] = useState<ConsultationRecord[]>([])
  const [activeTab, setActiveTab] = useState<TabKey>('network')
  const [networkSubTab, setNetworkSubTab] = useState<NetworkSubTab>('all')
  const [allCampusMode, setAllCampusMode] = useState(false)
  const [dateRange, setDateRange] = useState<[dayjs.Dayjs, dayjs.Dayjs]>([
    dayjs().startOf('month'),
    dayjs()
  ])

  // 加载数据
  const loadData = useCallback(async () => {
    setLoading(true)
    try {
      const params: ConsultationQueryParams = {
        ...(allCampusMode ? {} : { campus: activeCampus }),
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
  }, [activeCampus, dateRange, allCampusMode])

  useEffect(() => {
    loadData()
  }, [loadData])

  // 创建空统计对象
  const createEmptyStats = (): PopulationStats => ({
    咨询量: 0,
    上门: 0,
    报名: 0,
  })

  // 创建空行数据 - 高中和三校生分开
  const createEmptyRow = (key: string, name: string): RowData => ({
    key,
    name,
    合计: createEmptyStats(),
    大学生: createEmptyStats(),
    高中: createEmptyStats(),
    三校生: createEmptyStats(),
    初中生: createEmptyStats(),
    空白: createEmptyStats(),
  })

  // 累加统计数据
  const addStats = (target: PopulationStats, source: PopulationStats) => {
    target.咨询量 += source.咨询量
    target.上门 += source.上门
    target.报名 += source.报名
  }

  // 根据记录累加到行数据
  const addRecordToRow = (row: RowData, record: ConsultationRecord) => {
    const popType = getPopulationType(record.学历)
    row[popType].咨询量++
    row.合计.咨询量++
    if (record.是否上门 === 1) {
      row[popType].上门++
      row.合计.上门++
    }
    if (record.是否报名 === 1) {
      row[popType].报名++
      row.合计.报名++
    }
  }

  // 根据Tab过滤数据
  const getFilteredByTab = useCallback((data: ConsultationRecord[], tab: TabKey): ConsultationRecord[] => {
    switch (tab) {
      case 'network':
        return data.filter(r => r.量来源 === '网络')
      case 'channel':
        return data.filter(r => r.量来源 === '渠道')
      case 'wordOfMouth':
        return data.filter(r => r.量来源 === '口碑')
      case 'campusMedia':
        return data.filter(r => r.量来源 === '校区新媒体')
      case 'total':
        return data
      default:
        return data
    }
  }, [])

  // ============ 网络数据汇总（按子分类和媒体来源） - 使用配置中心动态配置 ============
  const getNetworkSummary = useCallback((): RowData[] => {
    const networkData = rawData.filter(r => r.量来源 === '网络')
    const result: RowData[] = []
    
    // 按子分类分组 - 使用配置中心的动态列表
    const categories = [
      { name: '新媒体平台', sources: 新媒体平台列表 },
      { name: '常规SEM平台', sources: SEM平台列表 },
      { name: '网络合作伙伴', sources: 合作伙伴平台列表 },
      { name: '免费推广', sources: 免费推广列表 },
    ]

    // 根据networkSubTab过滤
    const filteredCategories = networkSubTab === 'all' 
      ? categories 
      : categories.filter(c => {
          if (networkSubTab === 'newMedia') return c.name === '新媒体平台'
          if (networkSubTab === 'sem') return c.name === '常规SEM平台'
          if (networkSubTab === 'partner') return c.name === '网络合作伙伴'
          if (networkSubTab === 'freePromotion') return c.name === '免费推广'
          return true
        })

    const grandTotal = createEmptyRow('grand_total', '合计')
    grandTotal.isTotal = true

    filteredCategories.forEach(category => {
      const categoryTotal = createEmptyRow(`category_${category.name}`, category.name)
      categoryTotal.isSubtotal = true

      // 获取该分类下有数据的媒体来源
      const categoryData = networkData.filter(r => category.sources.includes(r.媒体来源 || ''))
      const mediaSources = new Set<string>()
      categoryData.forEach(r => {
        if (r.媒体来源) mediaSources.add(r.媒体来源)
      })

      // 按媒体来源统计
      Array.from(mediaSources).forEach(source => {
        const row = createEmptyRow(`source_${source}`, source)
        categoryData.filter(r => r.媒体来源 === source).forEach(record => {
          addRecordToRow(row, record)
        })
        result.push(row)
        // 累加到分类小计
        POPULATION_TYPES.forEach(pt => addStats(categoryTotal[pt], row[pt]))
        addStats(categoryTotal.合计, row.合计)
      })

      // 添加分类小计
      if (mediaSources.size > 0) {
        result.push(categoryTotal)
        // 累加到总计
        POPULATION_TYPES.forEach(pt => addStats(grandTotal[pt], categoryTotal[pt]))
        addStats(grandTotal.合计, categoryTotal.合计)
      }
    })

    // 处理其他网络来源 - 使用配置中心的动态列表
    const allKnownSources = [
      ...新媒体平台列表,
      ...SEM平台列表,
      ...合作伙伴平台列表,
      ...免费推广列表
    ]
    const otherNetworkData = networkData.filter(r => {
      const source = r.媒体来源 || ''
      return !allKnownSources.includes(source)
    })
    
    if (otherNetworkData.length > 0 && networkSubTab === 'all') {
      const otherRow = createEmptyRow('other_network', '其他网络')
      otherNetworkData.forEach(record => addRecordToRow(otherRow, record))
      result.push(otherRow)
      POPULATION_TYPES.forEach(pt => addStats(grandTotal[pt], otherRow[pt]))
      addStats(grandTotal.合计, otherRow.合计)
    }

    // 添加总计行
    result.push(grandTotal)

    return result
  }, [rawData, networkSubTab, 新媒体平台列表, SEM平台列表, 合作伙伴平台列表, 免费推广列表])

  // ============ 渠道数据汇总（按媒体来源） ============
  const getChannelSummary = useCallback((): RowData[] => {
    const channelData = rawData.filter(r => r.量来源 === '渠道')
    const result: RowData[] = []
    
    // 按媒体来源分组
    const sourceMap = new Map<string, ConsultationRecord[]>()
    channelData.forEach(r => {
      const source = r.媒体来源 || '其他'
      if (!sourceMap.has(source)) sourceMap.set(source, [])
      sourceMap.get(source)!.push(r)
    })

    const grandTotal = createEmptyRow('grand_total', '合计')
    grandTotal.isTotal = true

    sourceMap.forEach((records, source) => {
      const row = createEmptyRow(`source_${source}`, source)
      records.forEach(record => addRecordToRow(row, record))
      result.push(row)
      POPULATION_TYPES.forEach(pt => addStats(grandTotal[pt], row[pt]))
      addStats(grandTotal.合计, row.合计)
    })

    result.push(grandTotal)
    return result.sort((a, b) => {
      if (a.isTotal) return 1
      if (b.isTotal) return -1
      return b.合计.咨询量 - a.合计.咨询量
    })
  }, [rawData])

  // ============ 口碑数据汇总（按口碑分类） ============
  // ============ 口碑数据汇总 - 使用配置中心动态配置 ============
  const getWordOfMouthSummary = useCallback((): RowData[] => {
    const womData = rawData.filter(r => r.量来源 === '口碑')
    const result: RowData[] = []
    
    const grandTotal = createEmptyRow('grand_total', '合计')
    grandTotal.isTotal = true

    // 按口碑分类统计 - 使用配置中心的动态列表
    口碑类型列表.forEach(womType => {
      const typeData = womData.filter(r => r.媒体来源 === womType)
      if (typeData.length > 0) {
        const row = createEmptyRow(`wom_${womType}`, womType)
        typeData.forEach(record => addRecordToRow(row, record))
        result.push(row)
        POPULATION_TYPES.forEach(pt => addStats(grandTotal[pt], row[pt]))
        addStats(grandTotal.合计, row.合计)
      }
    })

    // 处理其他口碑 - 使用配置中心的动态列表
    const otherWomData = womData.filter(r => !口碑类型列表.includes(r.媒体来源 || ''))
    if (otherWomData.length > 0) {
      const row = createEmptyRow('wom_other', '其他')
      otherWomData.forEach(record => addRecordToRow(row, record))
      result.push(row)
      POPULATION_TYPES.forEach(pt => addStats(grandTotal[pt], row[pt]))
      addStats(grandTotal.合计, row.合计)
    }

    result.push(grandTotal)
    return result
  }, [rawData, 口碑类型列表])

  // ============ 校区新媒体数据汇总 ============
  const getCampusMediaSummary = useCallback((): RowData[] => {
    const campusMediaData = rawData.filter(r => r.量来源 === '校区新媒体')
    const result: RowData[] = []
    
    // 按媒体来源分组
    const sourceMap = new Map<string, ConsultationRecord[]>()
    campusMediaData.forEach(r => {
      const source = r.媒体来源 || '其他'
      if (!sourceMap.has(source)) sourceMap.set(source, [])
      sourceMap.get(source)!.push(r)
    })

    const grandTotal = createEmptyRow('grand_total', '合计')
    grandTotal.isTotal = true

    sourceMap.forEach((records, source) => {
      const row = createEmptyRow(`source_${source}`, source)
      records.forEach(record => addRecordToRow(row, record))
      result.push(row)
      POPULATION_TYPES.forEach(pt => addStats(grandTotal[pt], row[pt]))
      addStats(grandTotal.合计, row.合计)
    })

    result.push(grandTotal)
    return result.sort((a, b) => {
      if (a.isTotal) return 1
      if (b.isTotal) return -1
      return b.合计.咨询量 - a.合计.咨询量
    })
  }, [rawData])

  // ============ 总汇总（按量来源大类） ============
  const getTotalSummary = useCallback((): RowData[] => {
    const result: RowData[] = []
    const categories = ['网络', '渠道', '口碑', '校区新媒体', '其他']
    
    const grandTotal = createEmptyRow('grand_total', '合计')
    grandTotal.isTotal = true

    categories.forEach(category => {
      let categoryData: ConsultationRecord[]
      if (category === '其他') {
        categoryData = rawData.filter(r => !['网络', '渠道', '口碑', '校区新媒体'].includes(r.量来源 || ''))
      } else {
        categoryData = rawData.filter(r => r.量来源 === category)
      }
      
      if (categoryData.length > 0) {
        const row = createEmptyRow(`category_${category}`, category)
        categoryData.forEach(record => addRecordToRow(row, record))
        result.push(row)
        POPULATION_TYPES.forEach(pt => addStats(grandTotal[pt], row[pt]))
        addStats(grandTotal.合计, row.合计)
      }
    })

    result.push(grandTotal)
    return result
  }, [rawData])

  // ============ 按咨询师汇总 ============
  const getConsultantSummary = useCallback((tab: TabKey): RowData[] => {
    const filteredData = getFilteredByTab(rawData, tab)
    const result: RowData[] = []
    
    // 按咨询师分组
    const consultantMap = new Map<string, ConsultationRecord[]>()
    filteredData.forEach(r => {
      const consultant = r.咨询师 || '未分配'
      if (!consultantMap.has(consultant)) consultantMap.set(consultant, [])
      consultantMap.get(consultant)!.push(r)
    })

    const grandTotal = createEmptyRow('grand_total', '合计')
    grandTotal.isTotal = true

    consultantMap.forEach((records, consultant) => {
      const row = createEmptyRow(`consultant_${consultant}`, consultant)
      records.forEach(record => addRecordToRow(row, record))
      result.push(row)
      POPULATION_TYPES.forEach(pt => addStats(grandTotal[pt], row[pt]))
      addStats(grandTotal.合计, row.合计)
    })

    result.push(grandTotal)
    return result.sort((a, b) => {
      if (a.isTotal) return 1
      if (b.isTotal) return -1
      return b.合计.咨询量 - a.合计.咨询量
    })
  }, [rawData, getFilteredByTab])

  // 获取当前Tab的汇总数据
  const currentSummaryData = useMemo(() => {
    switch (activeTab) {
      case 'network': return getNetworkSummary()
      case 'channel': return getChannelSummary()
      case 'wordOfMouth': return getWordOfMouthSummary()
      case 'campusMedia': return getCampusMediaSummary()
      case 'total': return getTotalSummary()
      default: return []
    }
  }, [activeTab, getNetworkSummary, getChannelSummary, getWordOfMouthSummary, getCampusMediaSummary, getTotalSummary])

  // 获取当前Tab的咨询师汇总数据
  const consultantData = useMemo(() => getConsultantSummary(activeTab), [activeTab, getConsultantSummary])

  // 人群统计总计（用于顶部汇总表）- 高中和三校生分开
  const populationTotals = useMemo(() => {
    const filteredData = getFilteredByTab(rawData, activeTab)
    const totals: Record<string, PopulationStats> = {
      合计: createEmptyStats(),
      大学生: createEmptyStats(),
      高中: createEmptyStats(),
      三校生: createEmptyStats(),
      初中生: createEmptyStats(),
      空白: createEmptyStats(),
    }
    
    filteredData.forEach(record => {
      const popType = getPopulationType(record.学历)
      totals[popType].咨询量++
      totals.合计.咨询量++
      if (record.是否上门 === 1) {
        totals[popType].上门++
        totals.合计.上门++
      }
      if (record.是否报名 === 1) {
        totals[popType].报名++
        totals.合计.报名++
      }
    })
    
    return totals
  }, [rawData, activeTab, getFilteredByTab])

  // 表格列定义 - 来源汇总表
  const sourceColumns: ColumnsType<RowData> = useMemo(() => {
    const cellStyle = { textAlign: 'center' as const }
    const cols: ColumnsType<RowData> = [
      { 
        title: activeTab === 'network' ? '推广渠道' : '来源', 
        dataIndex: 'name', 
        key: 'name', 
        width: 120, 
        fixed: 'left',
        align: 'center',
        onHeaderCell: () => ({ style: cellStyle }),
        onCell: () => ({ style: cellStyle }),
        render: (text, record) => (
          <span style={{ fontWeight: record.isSubtotal || record.isTotal ? 'bold' : 'normal' }}>
            {text}
          </span>
        )
      },
    ]

    // 合计列组
    cols.push({
      title: '合计',
      onHeaderCell: () => ({ style: cellStyle }),
      children: [
        { title: '咨询量', dataIndex: ['合计', '咨询量'], key: '合计_咨询量', width: 70, align: 'center' as const, onHeaderCell: () => ({ style: cellStyle }), onCell: () => ({ style: cellStyle }) },
        { title: '上门', dataIndex: ['合计', '上门'], key: '合计_上门', width: 60, align: 'center' as const, onHeaderCell: () => ({ style: cellStyle }), onCell: () => ({ style: cellStyle }) },
        { title: '报名', dataIndex: ['合计', '报名'], key: '合计_报名', width: 60, align: 'center' as const, onHeaderCell: () => ({ style: cellStyle }), onCell: () => ({ style: cellStyle }) },
        { 
          title: '上门率', 
          key: '合计_上门率', 
          width: 70, 
          align: 'center' as const,
          onHeaderCell: () => ({ style: cellStyle }),
          onCell: () => ({ style: cellStyle }),
          render: (_: any, record: RowData) => calcRate(record.合计.上门, record.合计.咨询量)
        },
        { 
          title: '总转', 
          key: '合计_总转', 
          width: 60, 
          align: 'center' as const,
          onHeaderCell: () => ({ style: cellStyle }),
          onCell: () => ({ style: cellStyle }),
          render: (_: any, record: RowData) => calcRate(record.合计.报名, record.合计.咨询量)
        },
      ]
    })

    // 各人群列组
    POPULATION_TYPES.forEach(popType => {
      cols.push({
        title: popType,
        onHeaderCell: () => ({ style: cellStyle }),
        children: [
          { title: '咨询量', dataIndex: [popType, '咨询量'], key: `${popType}_咨询量`, width: 70, align: 'center' as const, onHeaderCell: () => ({ style: cellStyle }), onCell: () => ({ style: cellStyle }) },
          { title: '上门', dataIndex: [popType, '上门'], key: `${popType}_上门`, width: 60, align: 'center' as const, onHeaderCell: () => ({ style: cellStyle }), onCell: () => ({ style: cellStyle }) },
          { title: '报名', dataIndex: [popType, '报名'], key: `${popType}_报名`, width: 60, align: 'center' as const, onHeaderCell: () => ({ style: cellStyle }), onCell: () => ({ style: cellStyle }) },
          { 
            title: '上门率', 
            key: `${popType}_上门率`, 
            width: 70, 
            align: 'center' as const,
            onHeaderCell: () => ({ style: cellStyle }),
            onCell: () => ({ style: cellStyle }),
            render: (_: any, record: RowData) => calcRate(record[popType].上门, record[popType].咨询量)
          },
          { 
            title: '总转', 
            key: `${popType}_总转`, 
            width: 60, 
            align: 'center' as const,
            onHeaderCell: () => ({ style: cellStyle }),
            onCell: () => ({ style: cellStyle }),
            render: (_: any, record: RowData) => calcRate(record[popType].报名, record[popType].咨询量)
          },
        ]
      })
    })

    return cols
  }, [activeTab])

  // 表格列定义 - 咨询师汇总表（带分组表头）
  const consultantColumns: ColumnsType<RowData> = useMemo(() => {
    const cellStyle = { textAlign: 'center' as const }
    const cols: ColumnsType<RowData> = [
      { 
        title: '咨询师', 
        dataIndex: 'name', 
        key: 'name', 
        width: 80, 
        fixed: 'left',
        align: 'center',
        onHeaderCell: () => ({ style: cellStyle }),
        onCell: () => ({ style: cellStyle }),
        render: (text, record) => (
          <span style={{ fontWeight: record.isTotal ? 'bold' : 'normal' }}>
            {text}
          </span>
        )
      },
    ]

    // 各人群列组
    POPULATION_TYPES.forEach(popType => {
      cols.push({
        title: popType,
        onHeaderCell: () => ({ style: cellStyle }),
        children: [
          { title: '咨询量', dataIndex: [popType, '咨询量'], key: `${popType}_咨询量`, width: 70, align: 'center' as const, onHeaderCell: () => ({ style: cellStyle }), onCell: () => ({ style: cellStyle }) },
          { title: '上门', dataIndex: [popType, '上门'], key: `${popType}_上门`, width: 50, align: 'center' as const, onHeaderCell: () => ({ style: cellStyle }), onCell: () => ({ style: cellStyle }) },
          { title: '报名', dataIndex: [popType, '报名'], key: `${popType}_报名`, width: 50, align: 'center' as const, onHeaderCell: () => ({ style: cellStyle }), onCell: () => ({ style: cellStyle }) },
          { 
            title: '上门率', 
            key: `${popType}_上门率`, 
            width: 70, 
            align: 'center' as const,
            onHeaderCell: () => ({ style: cellStyle }),
            onCell: () => ({ style: cellStyle }),
            render: (_: any, record: RowData) => calcRate(record[popType].上门, record[popType].咨询量)
          },
          { 
            title: '总转', 
            key: `${popType}_总转`, 
            width: 60, 
            align: 'center' as const,
            onHeaderCell: () => ({ style: cellStyle }),
            onCell: () => ({ style: cellStyle }),
            render: (_: any, record: RowData) => calcRate(record[popType].报名, record[popType].咨询量)
          },
        ],
      })
    })

    return cols
  }, [])

  // Tab配置 - 使用动态生成的配置
  const tabItems = dynamicTabItems

  // 网络子Tab配置 - 使用动态生成的配置
  const networkSubTabs = dynamicNetworkSubTabs

  // 获取当前Tab的标题
  const getTabTitle = () => {
    switch (activeTab) {
      case 'network':
        if (networkSubTab === 'all') return '网络'
        return networkSubTabs.find(t => t.key === networkSubTab)?.label || ''
      case 'channel': return '渠道'
      case 'wordOfMouth': return '口碑'
      case 'campusMedia': return '校区新媒体'
      case 'total': return ''
      default: return ''
    }
  }

  return (
    <NoCopyContainer warningMessage="咨询部门数据禁止复制">
      <Card>
        {/* 标题和筛选 */}
        <div style={{ marginBottom: 16, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <Title level={4} style={{ margin: 0, color: '#52c41a' }}>
            {dateRange[0].format('M月D日')}-{dateRange[1].format('M月D日')} {allCampusMode ? '全部校区' : activeCampus}
            {getTabTitle()}按人群转化率分析
          </Title>
          <Space>
            <Text>全部校区:</Text>
            <Switch checked={allCampusMode} onChange={setAllCampusMode} />
            <RangePicker
              value={dateRange}
              onChange={(dates) => dates && setDateRange([dates[0]!, dates[1]!])}
              format="YYYY-MM-DD"
              allowClear={false}
            />
            <Button icon={<ReloadOutlined />} onClick={loadData}>刷新</Button>
          </Space>
        </div>

        {/* 汇总统计表格 */}
        <Card size="small" style={{ marginBottom: 16, background: '#ffffcc' }}>
          <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: 12 }}>
            <thead>
              <tr style={{ background: '#ffff99' }}>
                <th style={{ border: '1px solid #ccc', padding: 4, width: 80 }}>{getTabTitle() || '汇总'}</th>
                <th style={{ border: '1px solid #ccc', padding: 4 }}>合计</th>
                <th style={{ border: '1px solid #ccc', padding: 4 }}>大学生</th>
                <th style={{ border: '1px solid #ccc', padding: 4 }}>高中</th>
                <th style={{ border: '1px solid #ccc', padding: 4 }}>三校生</th>
                <th style={{ border: '1px solid #ccc', padding: 4 }}>初中生</th>
                <th style={{ border: '1px solid #ccc', padding: 4 }}>空白</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td style={{ border: '1px solid #ccc', padding: 4, fontWeight: 'bold' }}>咨询量</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{populationTotals.合计.咨询量}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{populationTotals.大学生.咨询量}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{populationTotals.高中.咨询量}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{populationTotals.三校生.咨询量}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{populationTotals.初中生.咨询量}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{populationTotals.空白.咨询量}</td>
              </tr>
              <tr>
                <td style={{ border: '1px solid #ccc', padding: 4, fontWeight: 'bold' }}>上门</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{populationTotals.合计.上门}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{populationTotals.大学生.上门}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{populationTotals.高中.上门}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{populationTotals.三校生.上门}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{populationTotals.初中生.上门}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{populationTotals.空白.上门}</td>
              </tr>
              <tr>
                <td style={{ border: '1px solid #ccc', padding: 4, fontWeight: 'bold' }}>报名</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{populationTotals.合计.报名}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{populationTotals.大学生.报名}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{populationTotals.高中.报名}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{populationTotals.三校生.报名}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{populationTotals.初中生.报名}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{populationTotals.空白.报名}</td>
              </tr>
              <tr style={{ background: '#e6ffe6' }}>
                <td style={{ border: '1px solid #ccc', padding: 4, fontWeight: 'bold' }}>推广上门率</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{calcRate(populationTotals.合计.上门, populationTotals.合计.咨询量)}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{calcRate(populationTotals.大学生.上门, populationTotals.大学生.咨询量)}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{calcRate(populationTotals.高中.上门, populationTotals.高中.咨询量)}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{calcRate(populationTotals.三校生.上门, populationTotals.三校生.咨询量)}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{calcRate(populationTotals.初中生.上门, populationTotals.初中生.咨询量)}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{calcRate(populationTotals.空白.上门, populationTotals.空白.咨询量)}</td>
              </tr>
              <tr style={{ background: '#e6ffe6' }}>
                <td style={{ border: '1px solid #ccc', padding: 4, fontWeight: 'bold' }}>推广总转</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{calcRate(populationTotals.合计.报名, populationTotals.合计.咨询量)}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{calcRate(populationTotals.大学生.报名, populationTotals.大学生.咨询量)}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{calcRate(populationTotals.高中.报名, populationTotals.高中.咨询量)}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{calcRate(populationTotals.三校生.报名, populationTotals.三校生.咨询量)}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{calcRate(populationTotals.初中生.报名, populationTotals.初中生.咨询量)}</td>
                <td style={{ border: '1px solid #ccc', padding: 4, textAlign: 'center' }}>{calcRate(populationTotals.空白.报名, populationTotals.空白.咨询量)}</td>
              </tr>
            </tbody>
          </table>
        </Card>

        {/* 主Tab切换 */}
        <Tabs
          activeKey={activeTab}
          onChange={(key) => setActiveTab(key as TabKey)}
          items={tabItems.map(item => ({
            key: item.key,
            label: item.label,
          }))}
        />

        {/* 网络子Tab */}
        {activeTab === 'network' && (
          <Tabs
            activeKey={networkSubTab}
            onChange={(key) => setNetworkSubTab(key as NetworkSubTab)}
            items={networkSubTabs.map(item => ({
              key: item.key,
              label: item.label,
            }))}
            size="small"
            style={{ marginBottom: 16 }}
          />
        )}

        {/* 数据表格 */}
        <Spin spinning={loading}>
          <Title level={5} style={{ color: '#52c41a', marginTop: 16 }}>
            按咨询师及人群转化率分析
          </Title>
          <Table
            columns={consultantColumns}
            dataSource={consultantData}
            rowKey="key"
            size="small"
            scroll={{ x: 1400 }}
            pagination={false}
            bordered
            rowClassName={(record) => record.isTotal ? 'total-row' : ''}
            className="center-table"
          />

          <Title level={5} style={{ color: '#52c41a', marginTop: 24 }}>
            按来源及人群分布
          </Title>
          <Table
            columns={sourceColumns}
            dataSource={currentSummaryData}
            rowKey="key"
            size="small"
            scroll={{ x: 1800 }}
            pagination={false}
            bordered
            rowClassName={(record) => {
              if (record.isTotal) return 'total-row'
              if (record.isSubtotal) return 'subtotal-row'
              return ''
            }}
            className="center-table"
          />
        </Spin>

        <style>{`
          .total-row td {
            background: #fff7e6 !important;
            font-weight: bold;
            text-align: center !important;
          }
          .subtotal-row td {
            background: #f6ffed !important;
            font-weight: bold;
            text-align: center !important;
          }
          .center-table .ant-table-cell {
            text-align: center !important;
          }
          .center-table .ant-table-thead > tr > th {
            text-align: center !important;
          }
          .center-table .ant-table-tbody > tr > td {
            text-align: center !important;
          }
          .center-table .ant-table-thead .ant-table-cell {
            text-align: center !important;
          }
          .center-table .ant-table-tbody .ant-table-cell {
            text-align: center !important;
          }
          .center-table td, .center-table th {
            text-align: center !important;
          }
        `}</style>
      </Card>
    </NoCopyContainer>
  )
}

export default PopulationDataSummary
