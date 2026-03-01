/**
 * 清美教育集团年度招生数据核心数据看板（月+咨询师+年）
 * 严格按照配置中心规则设计 - 动态从配置中心获取分类规则
 * 
 * 数据来源：咨询量录入系统
 * 计划数据：手动输入，存储到后端数据库
 * 
 * 计算公式：
 * - 总转化率 = 报名数/咨询量
 * - 电转门率 = 上门量/咨询量
 * - 当面转化率 = 报名数/上门量
 */
import React, { useState, useEffect, useCallback, useMemo } from 'react'
import {
  Card,
  Table,
  DatePicker,
  Space,
  Typography,
  message,
  Spin,
  Button,
  Tabs,
  Switch,
  Alert,
  InputNumber,
} from 'antd'
import { ReloadOutlined, SettingOutlined, SaveOutlined } from '@ant-design/icons'
import type { ColumnsType } from 'antd/es/table'
import dayjs from 'dayjs'
import { useCampusStore } from '@/stores/campusStore'
import { NoCopyContainer } from '@/components/common'
import * as consultApi from '@/pages/consult/type-count-system/api'
import type { ConsultationRecord, ConsultationQueryParams } from '@/pages/consult/type-count-system/types'
import { useMediaSourceConfig } from '@/hooks/useMediaSourceConfig'
import { 
  getConsultantPlanList, 
  batchUpsertConsultantPlan,
  buildPlanMap,
  getPlanFromMap,
  type ConsultantMonthlyPlan 
} from './api'

const { Title, Text } = Typography

// 来源子类 - 动态从配置中心获取
type SubSourceType = 'SEM' | '新媒体' | '合作伙伴' | '免费推广' | '口碑' | '渠道' | '校区新媒体' | '其他'

// 数据统计接口（每个一级来源都有这4个字段）
interface StatsData {
  收入数: number
  招生总数: number
  上门量: number
  咨询量: number
}

// 咨询师月度数据行
interface ConsultantMonthRow {
  key: string
  序号: number | string
  咨询师: string
  isTotal?: boolean
  isSubtotal?: boolean
  // 所有媒体来源汇总字段（在来源类型列之前显示）
  计划收入: number
  实际收入: number
  计划招生: number
  实际招生: number
  退费数: number
  上门总量: number
  咨询总量: number
  // 动态来源数据（按配置中心的来源类型动态生成）
  sourceStats: Record<string, StatsData>
  // 网络小计（网络来源汇总）
  网络小计: StatsData
  // 合计（所有来源汇总）
  合计: StatsData
  // 重要来源数据（动态键）
  importantSources: Record<string, StatsData>
  // 总体转化率
  电转门率: string
  总转化率: string
  当面转化率: string
  // 动态来源转化率
  sourceRates: Record<string, string>
  // 动态来源电转门率
  sourceDoorRates: Record<string, string>
  网络转化率: string
}

// 月度汇总数据
interface MonthSummary {
  月份: number
  数据: ConsultantMonthRow[]
}

// 年度汇总数据
interface YearlySummary {
  咨询师: string
  各月数据: Record<number, StatsData>
  年度合计: StatsData
  // 动态来源年度统计（按配置中心的来源类型）
  sourceStats: Record<string, StatsData>
  // 网络小计
  网络小计: StatsData
  电转门率: string
  总转化率: string
  当面转化率: string
  // 动态来源转化率
  sourceRates: Record<string, string>
  // 动态来源电转门率
  sourceDoorRates: Record<string, string>
  网络转化率: string
  网络电转门率: string
  // 重要来源统计
  importantSources?: Record<string, StatsData>
  // 是否是合计行
  isTotal?: boolean
}

// 计算率
const calcRate = (numerator: number, denominator: number): string => {
  if (denominator === 0) return '-'
  return (numerator / denominator * 100).toFixed(2) + '%'
}

// 创建空统计
const createEmptyStats = (): StatsData => ({
  收入数: 0,
  招生总数: 0,
  上门量: 0,
  咨询量: 0,
})

// 累加统计
const addStats = (target: StatsData, source: StatsData) => {
  target.收入数 += source.收入数
  target.招生总数 += source.招生总数
  target.上门量 += source.上门量
  target.咨询量 += source.咨询量
}

const ConsultantYearlyDashboard: React.FC = () => {
  // 从配置中心动态获取分类规则
  const { 
    classification, 
    loading: configLoading, 
    error: configError,
    reload: reloadConfig,
    fullConfigTree,
    重要媒体来源列表,
    重要细分媒体列表,
  } = useMediaSourceConfig()

  // 动态生成来源类型列表（按sort_order排序）- 完全从配置中心获取
  const dynamicSourceTypes = useMemo(() => {
    // 保护：配置为空时返回空数组，等待配置加载
    if (!fullConfigTree.categories || fullConfigTree.categories.length === 0) {
      return ['合计'] // 至少返回合计列
    }
    
    const types: string[] = []
    fullConfigTree.categories.forEach(category => {
      if (category.name === '网络') {
        // 网络下的媒体来源展开为独立分类
        category.sources.forEach(source => {
          // 使用原始名称，不做转换
          if (!types.includes(source.name)) {
            types.push(source.name)
          }
        })
        // 添加网络小计
        if (!types.includes('网络小计')) {
          types.push('网络小计')
        }
      } else {
        // 其他量来源直接添加
        if (!types.includes(category.name)) {
          types.push(category.name)
        }
      }
    })
    // 最后添加合计
    if (!types.includes('合计')) {
      types.push('合计')
    }
    return types
  }, [fullConfigTree])

  // 判断子来源类型 - 使用配置中心规则（返回动态类型）
  // 注意：record.媒体来源 实际存的是"细分媒体"名称（如"视频"、"百度推广"）
  const getSubSourceType = useCallback((record: ConsultationRecord): string => {
    const source = record.量来源
    const detailName = record.媒体来源 || '' // 实际是细分媒体名称
    
    if (source === '网络') {
      // 网络来源：根据细分媒体名称查找它属于哪个媒体来源
      if (detailName) {
        const networkCategory = fullConfigTree.categories.find(c => c.name === '网络')
        if (networkCategory) {
          // 遍历所有媒体来源，查找包含该细分媒体的
          for (const mediaSource of networkCategory.sources) {
            const foundDetail = mediaSource.details.find(d => d.name === detailName)
            if (foundDetail) {
              return mediaSource.name // 返回媒体来源名称（如"新媒体平台"）
            }
          }
        }
      }
      return '其他网络'
    }
    
    // 其他量来源：直接返回量来源名称
    const categoryMatch = fullConfigTree.categories.find(c => c.name === source)
    if (categoryMatch) {
      return categoryMatch.name
    }
    
    return source || '其他'
  }, [fullConfigTree])

  const { currentCampus, getAllCampuses } = useCampusStore()
  const allCampuses = getAllCampuses()
  const defaultCampus = allCampuses[0]?.name ?? '盛邦校区'
  const activeCampus = currentCampus ?? defaultCampus

  const [loading, setLoading] = useState(false)
  const [rawData, setRawData] = useState<ConsultationRecord[]>([])
  const [selectedYear, setSelectedYear] = useState<number>(dayjs().year())
  const [selectedMonth, setSelectedMonth] = useState<number | null>(null)
  const [allCampusMode, setAllCampusMode] = useState(false)
  const [activeTab, setActiveTab] = useState<string>('monthly')
  
  // 计划数据相关状态
  const [planData, setPlanData] = useState<ConsultantMonthlyPlan[]>([])
  const [planDataMap, setPlanDataMap] = useState<Map<string, ConsultantMonthlyPlan>>(new Map())
  const [savingPlan, setSavingPlan] = useState(false)
  const [pendingPlanChanges, setPendingPlanChanges] = useState<Map<string, { 计划收入?: number; 计划招生?: number }>>(new Map())

  // 加载计划数据
  const loadPlanData = useCallback(async () => {
    try {
      const response = await getConsultantPlanList({
        year: selectedYear,
        campus: allCampusMode ? undefined : activeCampus,
      })
      const plans = response.数据列表 || []
      setPlanData(plans)
      setPlanDataMap(buildPlanMap(plans))
    } catch (error) {
      console.error('加载计划数据失败:', error)
    }
  }, [selectedYear, activeCampus, allCampusMode])

  // 加载全年数据
  const loadData = useCallback(async () => {
    setLoading(true)
    try {
      const params: ConsultationQueryParams = {
        ...(allCampusMode ? {} : { campus: activeCampus }),
        start_date: `${selectedYear}-01-01`,
        end_date: `${selectedYear}-12-31`,
        page: 1,
        page_size: 1000,
      }
      
      const response = await consultApi.getConsultationRecords(params)
      setRawData(response.数据列表)
      
      // 同时加载计划数据
      await loadPlanData()
    } catch (error) {
      console.error('加载数据失败:', error)
      message.error('加载数据失败')
    } finally {
      setLoading(false)
    }
  }, [activeCampus, selectedYear, allCampusMode, loadPlanData])

  useEffect(() => {
    loadData()
  }, [loadData])

  // 处理计划数据变更
  const handlePlanChange = useCallback((consultant: string, month: number, field: '计划收入' | '计划招生', value: number | null) => {
    const key = `${consultant}_${month}`
    setPendingPlanChanges(prev => {
      const newMap = new Map(prev)
      const existing = newMap.get(key) || {}
      newMap.set(key, { ...existing, [field]: value || 0 })
      return newMap
    })
  }, [])

  // 保存计划数据
  const savePlanData = useCallback(async () => {
    if (pendingPlanChanges.size === 0) {
      message.info('没有需要保存的更改')
      return
    }
    
    setSavingPlan(true)
    try {
      const dataList: Omit<ConsultantMonthlyPlan, '记录ID'>[] = []
      
      pendingPlanChanges.forEach((changes, key) => {
        const [consultant, monthStr] = key.split('_')
        const month = parseInt(monthStr, 10)
        
        // 获取现有计划数据或创建新的
        const existing = getPlanFromMap(planDataMap, consultant, month)
        
        dataList.push({
          年份: selectedYear,
          月份: month,
          校区: activeCampus,
          咨询师: consultant,
          计划收入: changes.计划收入 ?? existing?.计划收入 ?? 0,
          计划招生: changes.计划招生 ?? existing?.计划招生 ?? 0,
        })
      })
      
      await batchUpsertConsultantPlan(dataList)
      message.success('计划数据保存成功')
      setPendingPlanChanges(new Map())
      
      // 重新加载计划数据
      await loadPlanData()
    } catch (error) {
      console.error('保存计划数据失败:', error)
      message.error('保存计划数据失败')
    } finally {
      setSavingPlan(false)
    }
  }, [pendingPlanChanges, planDataMap, selectedYear, activeCampus, loadPlanData])

  // 获取咨询师某月的计划数据
  const getConsultantPlan = useCallback((consultant: string, month: number): { 计划收入: number; 计划招生: number } => {
    // 首先检查待保存的更改
    const pendingKey = `${consultant}_${month}`
    const pending = pendingPlanChanges.get(pendingKey)
    const existing = getPlanFromMap(planDataMap, consultant, month)
    
    return {
      计划收入: pending?.计划收入 ?? existing?.计划收入 ?? 0,
      计划招生: pending?.计划招生 ?? existing?.计划招生 ?? 0,
    }
  }, [planDataMap, pendingPlanChanges])

  // 创建空的咨询师行
  const createEmptyRow = useCallback((key: string, consultant: string, isTotal = false, isSubtotal = false): ConsultantMonthRow => {
    // 初始化重要来源的统计数据
    const importantSources: Record<string, StatsData> = {}
    重要媒体来源列表.forEach(source => {
      importantSources[source.name] = createEmptyStats()
    })
    重要细分媒体列表.forEach(detail => {
      importantSources[detail.name] = createEmptyStats()
    })
    
    // 动态初始化来源统计
    const sourceStats: Record<string, StatsData> = {}
    dynamicSourceTypes.forEach(type => {
      if (type !== '网络小计' && type !== '合计') {
        sourceStats[type] = createEmptyStats()
      }
    })
    
    // 动态初始化转化率和电转门率
    const sourceRates: Record<string, string> = {}
    const sourceDoorRates: Record<string, string> = {}
    dynamicSourceTypes.forEach(type => {
      sourceRates[type] = '-'
      sourceDoorRates[type] = '-'
    })
    
    return {
      key,
      序号: isTotal ? '合计' : (isSubtotal ? '小计' : 0),
      咨询师: consultant,
      isTotal,
      isSubtotal,
      // 所有媒体来源汇总字段
      计划收入: 0,
      实际收入: 0,
      计划招生: 0,
      实际招生: 0,
      退费数: 0,
      上门总量: 0,
      咨询总量: 0,
      // 动态来源统计
      sourceStats,
      网络小计: createEmptyStats(),
      合计: createEmptyStats(),
      // 重要来源数据
      importantSources,
      // 总体转化率
      电转门率: '-',
      总转化率: '-',
      当面转化率: '-',
      // 动态转化率
      sourceRates,
      sourceDoorRates,
      网络转化率: '-',
    }
  }, [重要媒体来源列表, 重要细分媒体列表, dynamicSourceTypes])

  // 处理单条记录到行（新4字段：收入数、招生总数、上门量、咨询量）
  const addRecordToRow = useCallback((row: ConsultantMonthRow, record: ConsultationRecord) => {
    const subSource = getSubSourceType(record)
    const target = row.sourceStats[subSource]
    // 收入数 = 缴费金额 + 订座金额
    const income = ((record as any).缴费金额 || 0) + ((record as any).订座金额 || 0)
    // 退费金额
    const refund = (record as any).退费金额 || 0
    
    // 累加到对应来源（动态）
    if (target) {
      target.咨询量++
      target.收入数 += income
      if (record.是否上门 === 1) target.上门量++
      if (record.是否报名 === 1) target.招生总数++
    }
    
    // 累加到网络小计（网络来源全部进入网络小计）
    if (record.量来源 === '网络') {
      row.网络小计.咨询量++
      row.网络小计.收入数 += income
      if (record.是否上门 === 1) row.网络小计.上门量++
      if (record.是否报名 === 1) row.网络小计.招生总数++
    }
    
    // 累加到合计
    row.合计.咨询量++
    row.合计.收入数 += income
    if (record.是否上门 === 1) row.合计.上门量++
    if (record.是否报名 === 1) row.合计.招生总数++
    
    // 累加到重要来源（按媒体来源和细分媒体匹配）
    const 媒体来源 = record.媒体来源 || ''
    const 细分媒体 = (record as any).细分媒体 || ''
    
    // 检查是否匹配重要媒体来源
    if (媒体来源 && row.importantSources[媒体来源]) {
      row.importantSources[媒体来源].咨询量++
      row.importantSources[媒体来源].收入数 += income
      if (record.是否上门 === 1) row.importantSources[媒体来源].上门量++
      if (record.是否报名 === 1) row.importantSources[媒体来源].招生总数++
    }
    
    // 检查是否匹配重要细分媒体
    if (细分媒体 && row.importantSources[细分媒体]) {
      row.importantSources[细分媒体].咨询量++
      row.importantSources[细分媒体].收入数 += income
      if (record.是否上门 === 1) row.importantSources[细分媒体].上门量++
      if (record.是否报名 === 1) row.importantSources[细分媒体].招生总数++
    }
    
    // 累加到所有媒体来源汇总字段
    row.咨询总量++
    if (record.是否上门 === 1) row.上门总量++
    // 实际收入 = 缴费金额
    row.实际收入 += income
    // 实际招生 = 报名人数
    if (record.是否报名 === 1) row.实际招生++
    // 退费数 = 是否退费为1或退费金额>0
    if ((record as any).是否退费 === 1 || refund > 0) row.退费数++
  }, [getSubSourceType])

  // 计算行的转化率
  const calculateRowRates = useCallback((row: ConsultantMonthRow) => {
    // 总体转化率
    row.电转门率 = calcRate(row.合计.上门量, row.合计.咨询量)
    row.总转化率 = calcRate(row.合计.招生总数, row.合计.咨询量)
    row.当面转化率 = calcRate(row.合计.招生总数, row.合计.上门量)
    
    // 网络转化率
    row.网络转化率 = calcRate(row.网络小计.招生总数, row.网络小计.咨询量)
    
    // 动态来源转化率和电转门率
    Object.keys(row.sourceStats).forEach(sourceName => {
      const stats = row.sourceStats[sourceName]
      row.sourceRates[sourceName] = calcRate(stats.招生总数, stats.咨询量)
      row.sourceDoorRates[sourceName] = calcRate(stats.上门量, stats.咨询量)
    })
  }, [])

  // 按月份和咨询师汇总数据
  const getMonthlyData = useCallback((month: number): ConsultantMonthRow[] => {
    // 筛选该月数据
    const monthData = rawData.filter(r => {
      if (!r.登记日期) return false
      const recordMonth = dayjs(r.登记日期).month() + 1
      return recordMonth === month
    }).filter(r => r.是否无效量 !== 1 && r.是否不算量 !== 1)

    // 按咨询师分组
    const consultantMap = new Map<string, ConsultationRecord[]>()
    monthData.forEach(r => {
      const consultant = r.咨询师 || '未分配'
      if (!consultantMap.has(consultant)) consultantMap.set(consultant, [])
      consultantMap.get(consultant)!.push(r)
    })

    const result: ConsultantMonthRow[] = []
    const totalRow = createEmptyRow('total', '合计', true)
    
    let idx = 1
    // 按咨询量排序
    const sortedConsultants = Array.from(consultantMap.entries())
      .sort((a, b) => b[1].length - a[1].length)
    
    sortedConsultants.forEach(([consultant, records]) => {
      const row = createEmptyRow(`consultant_${consultant}`, consultant)
      row.序号 = idx++
      
      // 获取该咨询师该月的计划数据
      const plan = getConsultantPlan(consultant, month)
      row.计划收入 = plan.计划收入
      row.计划招生 = plan.计划招生
      
      // 累加到合计行的计划数据
      totalRow.计划收入 += plan.计划收入
      totalRow.计划招生 += plan.计划招生
      
      records.forEach(record => {
        addRecordToRow(row, record)
        addRecordToRow(totalRow, record)
      })
      
      calculateRowRates(row)
      result.push(row)
    })

    // 计算合计行的转化率
    calculateRowRates(totalRow)
    result.push(totalRow)

    return result
  }, [rawData, createEmptyRow, addRecordToRow, calculateRowRates, getConsultantPlan])

  // 获取年度汇总数据（按咨询师+月份）
  const getYearlySummary = useMemo((): YearlySummary[] => {
    // 排除无效量和不算量
    const validData = rawData.filter(r => r.是否无效量 !== 1 && r.是否不算量 !== 1)
    
    // 按咨询师分组
    const consultantMap = new Map<string, ConsultationRecord[]>()
    validData.forEach(r => {
      const consultant = r.咨询师 || '未分配'
      if (!consultantMap.has(consultant)) consultantMap.set(consultant, [])
      consultantMap.get(consultant)!.push(r)
    })

    const result: YearlySummary[] = []
    
    // 创建合计行
    const totalRow: YearlySummary = {
      咨询师: '合计',
      各月数据: {},
      年度合计: createEmptyStats(),
      sourceStats: {},
      网络小计: createEmptyStats(),
      电转门率: '-',
      总转化率: '-',
      当面转化率: '-',
      sourceRates: {},
      sourceDoorRates: {},
      网络转化率: '-',
      网络电转门率: '-',
      importantSources: {},
      isTotal: true,
    }
    // 初始化合计行各月和各来源
    for (let m = 1; m <= 12; m++) {
      totalRow.各月数据[m] = createEmptyStats()
    }
    dynamicSourceTypes.forEach(type => {
      totalRow.sourceStats[type] = createEmptyStats()
      totalRow.sourceRates[type] = '-'
      totalRow.sourceDoorRates[type] = '-'
    })
    // 初始化合计行的重要来源
    const allImportantNames = [...重要媒体来源列表.map(s => s.name), ...重要细分媒体列表.map(d => d.name)]
    allImportantNames.forEach(name => {
      totalRow.importantSources![name] = createEmptyStats()
    })
    
    consultantMap.forEach((records, consultant) => {
      const summary: YearlySummary = {
        咨询师: consultant,
        各月数据: {},
        年度合计: createEmptyStats(),
        sourceStats: {},
        网络小计: createEmptyStats(),
        电转门率: '-',
        总转化率: '-',
        当面转化率: '-',
        sourceRates: {},
        sourceDoorRates: {},
        网络转化率: '-',
        网络电转门率: '-',
        importantSources: {},
      }
      
      // 初始化各月和各来源
      for (let m = 1; m <= 12; m++) {
        summary.各月数据[m] = createEmptyStats()
      }
      dynamicSourceTypes.forEach(type => {
        summary.sourceStats[type] = createEmptyStats()
        summary.sourceRates[type] = '-'
        summary.sourceDoorRates[type] = '-'
      })
      // 初始化重要来源
      allImportantNames.forEach(name => {
        summary.importantSources![name] = createEmptyStats()
      })
      
      // 统计各月数据和来源数据
      records.forEach(record => {
        const month = record.登记日期 ? dayjs(record.登记日期).month() + 1 : 0
        
        // 月度统计
        if (month >= 1 && month <= 12) {
          summary.各月数据[month].咨询量++
          if (record.是否上门 === 1) summary.各月数据[month].上门量++
          if (record.是否报名 === 1) summary.各月数据[month].招生总数++
          // 收入
          const income = (record.缴费金额 || 0) + (record.订座金额 || 0)
          if (record.是否报名 === 1 && record.是否退费 !== 1) {
            summary.各月数据[month].收入数 += income
          }
          // 累加到合计行
          totalRow.各月数据[month].咨询量++
          if (record.是否上门 === 1) totalRow.各月数据[month].上门量++
          if (record.是否报名 === 1) totalRow.各月数据[month].招生总数++
          if (record.是否报名 === 1 && record.是否退费 !== 1) {
            totalRow.各月数据[month].收入数 += income
          }
        }
        
        // 年度合计
        summary.年度合计.咨询量++
        if (record.是否上门 === 1) summary.年度合计.上门量++
        if (record.是否报名 === 1) summary.年度合计.招生总数++
        const totalIncome = (record.缴费金额 || 0) + (record.订座金额 || 0)
        if (record.是否报名 === 1 && record.是否退费 !== 1) {
          summary.年度合计.收入数 += totalIncome
        }
        // 累加到合计行年度合计
        totalRow.年度合计.咨询量++
        if (record.是否上门 === 1) totalRow.年度合计.上门量++
        if (record.是否报名 === 1) totalRow.年度合计.招生总数++
        if (record.是否报名 === 1 && record.是否退费 !== 1) {
          totalRow.年度合计.收入数 += totalIncome
        }
        
        // 来源分类统计
        const subSource = getSubSourceType(record)
        if (subSource && summary.sourceStats[subSource]) {
          summary.sourceStats[subSource].咨询量++
          if (record.是否上门 === 1) summary.sourceStats[subSource].上门量++
          if (record.是否报名 === 1) summary.sourceStats[subSource].招生总数++
          const sourceIncome = (record.缴费金额 || 0) + (record.订座金额 || 0)
          if (record.是否报名 === 1 && record.是否退费 !== 1) {
            summary.sourceStats[subSource].收入数 += sourceIncome
          }
          // 累加到合计行来源统计
          if (totalRow.sourceStats[subSource]) {
            totalRow.sourceStats[subSource].咨询量++
            if (record.是否上门 === 1) totalRow.sourceStats[subSource].上门量++
            if (record.是否报名 === 1) totalRow.sourceStats[subSource].招生总数++
            if (record.是否报名 === 1 && record.是否退费 !== 1) {
              totalRow.sourceStats[subSource].收入数 += sourceIncome
            }
          }
        }
        
        // 重要来源统计（媒体来源字段实际存储的是细分媒体名称如"抖音"、"快手"）
        const detailMediaName = record.媒体来源 || ''
        allImportantNames.forEach(name => {
          if (detailMediaName === name) {
            const income = (record.缴费金额 || 0) + (record.订座金额 || 0)
            summary.importantSources![name].咨询量++
            if (record.是否上门 === 1) summary.importantSources![name].上门量++
            if (record.是否报名 === 1) summary.importantSources![name].招生总数++
            if (record.是否报名 === 1 && record.是否退费 !== 1) {
              summary.importantSources![name].收入数 += income
            }
            // 累加到合计行
            totalRow.importantSources![name].咨询量++
            if (record.是否上门 === 1) totalRow.importantSources![name].上门量++
            if (record.是否报名 === 1) totalRow.importantSources![name].招生总数++
            if (record.是否报名 === 1 && record.是否退费 !== 1) {
              totalRow.importantSources![name].收入数 += income
            }
          }
        })
        
        // 网络小计
        if (record.量来源 === '网络') {
          summary.网络小计.咨询量++
          if (record.是否上门 === 1) summary.网络小计.上门量++
          if (record.是否报名 === 1) summary.网络小计.招生总数++
          const netIncome = (record.缴费金额 || 0) + (record.订座金额 || 0)
          if (record.是否报名 === 1 && record.是否退费 !== 1) {
            summary.网络小计.收入数 += netIncome
          }
          // 累加到合计行网络小计
          totalRow.网络小计.咨询量++
          if (record.是否上门 === 1) totalRow.网络小计.上门量++
          if (record.是否报名 === 1) totalRow.网络小计.招生总数++
          if (record.是否报名 === 1 && record.是否退费 !== 1) {
            totalRow.网络小计.收入数 += netIncome
          }
        }
      })
      
      // 计算总体转化率: 转化率=招生数/咨询量, 电转门率=上门量/咨询量
      summary.电转门率 = calcRate(summary.年度合计.上门量, summary.年度合计.咨询量)
      summary.总转化率 = calcRate(summary.年度合计.招生总数, summary.年度合计.咨询量)
      summary.当面转化率 = calcRate(summary.年度合计.招生总数, summary.年度合计.上门量)
      
      // 计算各来源的转化率
      dynamicSourceTypes.forEach(type => {
        const stats = summary.sourceStats[type]
        summary.sourceRates[type] = calcRate(stats.招生总数, stats.咨询量)
        summary.sourceDoorRates[type] = calcRate(stats.上门量, stats.咨询量)
      })
      
      // 网络转化率
      summary.网络转化率 = calcRate(summary.网络小计.招生总数, summary.网络小计.咨询量)
      summary.网络电转门率 = calcRate(summary.网络小计.上门量, summary.网络小计.咨询量)
      
      result.push(summary)
    })

    // 计算合计行的转化率
    totalRow.电转门率 = calcRate(totalRow.年度合计.上门量, totalRow.年度合计.咨询量)
    totalRow.总转化率 = calcRate(totalRow.年度合计.招生总数, totalRow.年度合计.咨询量)
    totalRow.当面转化率 = calcRate(totalRow.年度合计.招生总数, totalRow.年度合计.上门量)
    dynamicSourceTypes.forEach(type => {
      const stats = totalRow.sourceStats[type]
      totalRow.sourceRates[type] = calcRate(stats.招生总数, stats.咨询量)
      totalRow.sourceDoorRates[type] = calcRate(stats.上门量, stats.咨询量)
    })
    totalRow.网络转化率 = calcRate(totalRow.网络小计.招生总数, totalRow.网络小计.咨询量)
    totalRow.网络电转门率 = calcRate(totalRow.网络小计.上门量, totalRow.网络小计.咨询量)

    // 按咨询量排序，然后添加合计行
    const sorted = result.sort((a, b) => b.年度合计.咨询量 - a.年度合计.咨询量)
    sorted.push(totalRow)
    return sorted
  }, [rawData, dynamicSourceTypes, getSubSourceType, 重要媒体来源列表, 重要细分媒体列表])

  // 当前显示的月度数据
  const currentMonthData = useMemo(() => {
    if (selectedMonth) {
      return getMonthlyData(selectedMonth)
    }
    return []
  }, [selectedMonth, getMonthlyData])

  // 生成重要来源的动态列
  const generateImportantSourceColumns = useCallback(() => {
    const importantColumns: any[] = []
    const allImportantSources = [...重要媒体来源列表, ...重要细分媒体列表]
    
    if (allImportantSources.length === 0) {
      return []
    }
    
    // 为每个重要来源创建列组
    allImportantSources.forEach((source, index) => {
      const bgColors = ['#fff2e8', '#e6f7ff', '#f6ffed', '#fff7e6', '#f9f0ff', '#e6fffb']
      const bgColor = bgColors[index % bgColors.length]
      
      importantColumns.push({
        title: <span style={{ background: bgColor, padding: '2px 6px', fontWeight: 'bold' }}>⭐{source.name}</span>,
        children: [
          { 
            title: '收入数', 
            key: `important_${source.name}_收入数`, 
            width: 70, 
            align: 'right' as const,
            render: (_: any, r: ConsultantMonthRow) => {
              const v = r.importantSources?.[source.name]?.收入数 ?? 0
              const display = v > 0 ? v.toLocaleString() : '-'
              return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{display}</strong> : display
            }
          },
          { 
            title: '招生数', 
            key: `important_${source.name}_招生总数`, 
            width: 60, 
            align: 'center' as const,
            render: (_: any, r: ConsultantMonthRow) => {
              const v = r.importantSources?.[source.name]?.招生总数 ?? 0
              return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v}</strong> : (v || '-')
            }
          },
          { 
            title: '上门量', 
            key: `important_${source.name}_上门量`, 
            width: 55, 
            align: 'center' as const,
            render: (_: any, r: ConsultantMonthRow) => {
              const v = r.importantSources?.[source.name]?.上门量 ?? 0
              return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v}</strong> : (v || '-')
            }
          },
          { 
            title: '咨询量', 
            key: `important_${source.name}_咨询量`, 
            width: 55, 
            align: 'center' as const,
            render: (_: any, r: ConsultantMonthRow) => {
              const v = r.importantSources?.[source.name]?.咨询量 ?? 0
              return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v}</strong> : (v || '-')
            }
          },
          { 
            title: '转化率', 
            key: `important_${source.name}_转化率`, 
            width: 70, 
            align: 'center' as const,
            render: (_: any, r: ConsultantMonthRow) => {
              const stats = r.importantSources?.[source.name]
              if (!stats || stats.咨询量 === 0) return '-'
              const rate = (stats.招生总数 / stats.咨询量 * 100).toFixed(2) + '%'
              return <span style={{ color: '#52c41a' }}>{rate}</span>
            }
          },
          { 
            title: '电转门率', 
            key: `important_${source.name}_电转门率`, 
            width: 75, 
            align: 'center' as const,
            render: (_: any, r: ConsultantMonthRow) => {
              const stats = r.importantSources?.[source.name]
              if (!stats || stats.咨询量 === 0) return '-'
              const rate = (stats.上门量 / stats.咨询量 * 100).toFixed(2) + '%'
              return <span style={{ color: '#1890ff' }}>{rate}</span>
            }
          },
        ],
      })
    })
    
    return importantColumns
  }, [重要媒体来源列表, 重要细分媒体列表])

  // 动态生成来源统计列（根据配置中心）
  const generateDynamicSourceColumns = useCallback(() => {
    // 颜色循环
    const colorPalette = [
      '#ffffcc', '#ccffcc', '#ffcccc', '#e6ccff', '#ffd699', 
      '#99d6ff', '#d9b3ff', '#ffff99', '#cceeff', '#ffe6cc'
    ]
    
    const columns: any[] = []
    let colorIndex = 0
    
    // 创建来源统计列组
    const createStatsColumns = (title: string, key: string, bgColor: string, isSpecial = false): any => ({
      title: <span style={{ background: bgColor, padding: '2px 6px', fontWeight: 'bold' }}>{title}</span>,
      children: [
        { title: '收入数', key: `${key}_收入数`, width: 70, align: 'right' as const,
          render: (_: any, r: ConsultantMonthRow) => {
            let v = 0
            if (isSpecial) {
              v = key === '网络小计' ? r.网络小计?.收入数 ?? 0 : 
                  key === '合计' ? r.合计?.收入数 ?? 0 : 0
            } else {
              v = r.sourceStats?.[key]?.收入数 ?? 0
            }
            const display = v > 0 ? v.toLocaleString() : '-'
            return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{display}</strong> : display
          }
        },
        { title: '招生总数', key: `${key}_招生总数`, width: 60, align: 'center' as const,
          render: (_: any, r: ConsultantMonthRow) => {
            let v = 0
            if (isSpecial) {
              v = key === '网络小计' ? r.网络小计?.招生总数 ?? 0 : 
                  key === '合计' ? r.合计?.招生总数 ?? 0 : 0
            } else {
              v = r.sourceStats?.[key]?.招生总数 ?? 0
            }
            return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v}</strong> : (v || '-')
          }
        },
        { title: '上门量', key: `${key}_上门量`, width: 55, align: 'center' as const,
          render: (_: any, r: ConsultantMonthRow) => {
            let v = 0
            if (isSpecial) {
              v = key === '网络小计' ? r.网络小计?.上门量 ?? 0 : 
                  key === '合计' ? r.合计?.上门量 ?? 0 : 0
            } else {
              v = r.sourceStats?.[key]?.上门量 ?? 0
            }
            return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v}</strong> : (v || '-')
          }
        },
        { title: '咨询量', key: `${key}_咨询量`, width: 55, align: 'center' as const,
          render: (_: any, r: ConsultantMonthRow) => {
            let v = 0
            if (isSpecial) {
              v = key === '网络小计' ? r.网络小计?.咨询量 ?? 0 : 
                  key === '合计' ? r.合计?.咨询量 ?? 0 : 0
            } else {
              v = r.sourceStats?.[key]?.咨询量 ?? 0
            }
            return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v}</strong> : (v || '-')
          }
        },
      ],
    })
    
    // 根据dynamicSourceTypes动态生成
    dynamicSourceTypes.forEach(sourceType => {
      if (sourceType === '网络小计') {
        columns.push(createStatsColumns('网络小计', '网络小计', '#ffff99', true))
      } else if (sourceType === '合计') {
        columns.push(createStatsColumns('合计', '合计', '#ffb3b3', true))
      } else {
        const color = colorPalette[colorIndex % colorPalette.length]
        columns.push(createStatsColumns(sourceType, sourceType, color))
        colorIndex++
      }
    })
    
    return columns
  }, [dynamicSourceTypes])

  // 动态生成转化率列
  const generateRateColumns = useCallback(() => {
    const children: any[] = [
      { title: '总转化率', dataIndex: '总转化率', key: '总转化率', width: 75, align: 'center' as const,
        render: (val: string) => <span style={{ color: '#52c41a', fontWeight: 'bold' }}>{val}</span>
      },
      { title: '网络转化率', dataIndex: '网络转化率', key: '网络转化率', width: 80, align: 'center' as const,
        render: (val: string) => <span style={{ color: '#52c41a' }}>{val}</span>
      },
    ]
    
    // 动态添加各来源转化率
    dynamicSourceTypes.forEach(sourceType => {
      if (sourceType !== '网络小计' && sourceType !== '合计') {
        children.push({
          title: `${sourceType}转化率`,
          key: `${sourceType}_转化率`,
          width: 85,
          align: 'center' as const,
          render: (_: any, r: ConsultantMonthRow) => {
            const rate = r.sourceRates?.[sourceType] || '-'
            return <span style={{ color: '#52c41a' }}>{rate}</span>
          }
        })
      }
    })
    
    // 动态添加重要来源转化率
    const allImportantSources = [...重要媒体来源列表, ...重要细分媒体列表]
    allImportantSources.forEach(source => {
      children.push({
        title: `⭐${source.name}转化率`,
        key: `important_${source.name}_rate_转化率`,
        width: 95,
        align: 'center' as const,
        render: (_: any, r: ConsultantMonthRow) => {
          const stats = r.importantSources?.[source.name]
          if (!stats || stats.咨询量 === 0) return '-'
          const rate = (stats.招生总数 / stats.咨询量 * 100).toFixed(2) + '%'
          return <span style={{ color: '#52c41a' }}>{rate}</span>
        }
      })
    })
    
    return {
      title: <span style={{ background: '#d4edda', padding: '2px 4px', fontWeight: 'bold' }}>总转化率</span>,
      children,
    }
  }, [dynamicSourceTypes, 重要媒体来源列表, 重要细分媒体列表])

  // 动态生成电转门率列
  const generateDoorRateColumns = useCallback(() => {
    const children: any[] = [
      { title: '总电转门率', dataIndex: '电转门率', key: '电转门率', width: 80, align: 'center' as const,
        render: (val: string) => <span style={{ color: '#1890ff', fontWeight: 'bold' }}>{val}</span>
      },
    ]
    
    // 动态添加各来源电转门率
    dynamicSourceTypes.forEach(sourceType => {
      if (sourceType !== '网络小计' && sourceType !== '合计') {
        children.push({
          title: `${sourceType}电转门率`,
          key: `${sourceType}_电转门率`,
          width: 90,
          align: 'center' as const,
          render: (_: any, r: ConsultantMonthRow) => {
            const rate = r.sourceDoorRates?.[sourceType] || '-'
            return <span style={{ color: '#1890ff' }}>{rate}</span>
          }
        })
      }
    })
    
    // 动态添加重要来源电转门率
    const allImportantSources = [...重要媒体来源列表, ...重要细分媒体列表]
    allImportantSources.forEach(source => {
      children.push({
        title: `⭐${source.name}电转门`,
        key: `important_${source.name}_rate_电转门率`,
        width: 95,
        align: 'center' as const,
        render: (_: any, r: ConsultantMonthRow) => {
          const stats = r.importantSources?.[source.name]
          if (!stats || stats.咨询量 === 0) return '-'
          const rate = (stats.上门量 / stats.咨询量 * 100).toFixed(2) + '%'
          return <span style={{ color: '#1890ff' }}>{rate}</span>
        }
      })
    })
    
    return {
      title: <span style={{ background: '#cce5ff', padding: '2px 4px', fontWeight: 'bold' }}>电转上门率</span>,
      children,
    }
  }, [dynamicSourceTypes, 重要媒体来源列表, 重要细分媒体列表])

  // 表格列定义 - 月度详细数据（完全动态）
  const monthlyColumns: ColumnsType<ConsultantMonthRow> = useMemo(() => {
    return [
      { 
        title: '序号', 
        dataIndex: '序号', 
        key: '序号', 
        width: 50, 
        fixed: 'left' as const,
        align: 'center' as const,
        render: (val: any, r: ConsultantMonthRow) => 
          r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : val
      },
      { 
        title: '咨询师', 
        dataIndex: '咨询师', 
        key: '咨询师', 
        width: 80, 
        fixed: 'left' as const,
        render: (val: string, r: ConsultantMonthRow) => 
          r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : val
      },
      // 所有媒体来源汇总列
      {
        title: <span style={{ background: '#e6fffb', padding: '2px 4px', fontWeight: 'bold' }}>所有媒体来源</span>,
        children: [
          { 
            title: '计划收入', 
            dataIndex: '计划收入', 
            key: '计划收入', 
            width: 100, 
            align: 'center' as const,
            render: (val: number, r: ConsultantMonthRow) => {
              if (r.isTotal) {
                return <strong style={{ color: '#ff4d4f' }}>{val > 0 ? val.toLocaleString() : '-'}</strong>
              }
              if (allCampusMode) {
                // 全部校区模式下不可编辑
                return val > 0 ? val.toLocaleString() : '-'
              }
              return (
                <InputNumber
                  size="small"
                  style={{ width: 90 }}
                  value={val || undefined}
                  min={0}
                  step={10000}
                  formatter={v => `${v}`.replace(/\B(?=(\d{3})+(?!\d))/g, ',')}
                  parser={v => Number(v?.replace(/,/g, '') || 0)}
                  onChange={(v) => selectedMonth && handlePlanChange(r.咨询师, selectedMonth, '计划收入', v)}
                />
              )
            }
          },
          { 
            title: '实际收入', 
            dataIndex: '实际收入', 
            key: '实际收入', 
            width: 80, 
            align: 'center' as const,
            render: (val: number, r: ConsultantMonthRow) => {
              const display = val > 0 ? val.toLocaleString() : '-'
              return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{display}</strong> : display
            }
          },
          { 
            title: '计划招生', 
            dataIndex: '计划招生', 
            key: '计划招生', 
            width: 80, 
            align: 'center' as const,
            render: (val: number, r: ConsultantMonthRow) => {
              if (r.isTotal) {
                return <strong style={{ color: '#ff4d4f' }}>{val || '-'}</strong>
              }
              if (allCampusMode) {
                // 全部校区模式下不可编辑
                return val || '-'
              }
              return (
                <InputNumber
                  size="small"
                  style={{ width: 60 }}
                  value={val || undefined}
                  min={0}
                  onChange={(v) => selectedMonth && handlePlanChange(r.咨询师, selectedMonth, '计划招生', v)}
                />
              )
            }
          },
          { 
            title: '实际招生', 
            dataIndex: '实际招生', 
            key: '实际招生', 
            width: 70, 
            align: 'center' as const,
            render: (val: number, r: ConsultantMonthRow) => 
              r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : (val || '-')
          },
          { 
            title: '退费数', 
            dataIndex: '退费数', 
            key: '退费数', 
            width: 60, 
            align: 'center' as const,
            render: (val: number, r: ConsultantMonthRow) => 
              r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : (val || '-')
          },
          { 
            title: '上门总量', 
            dataIndex: '上门总量', 
            key: '上门总量', 
            width: 70, 
            align: 'center' as const,
            render: (val: number, r: ConsultantMonthRow) => 
              r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : (val || '-')
          },
          { 
            title: '咨询总量', 
            dataIndex: '咨询总量', 
            key: '咨询总量', 
            width: 70, 
            align: 'center' as const,
            render: (val: number, r: ConsultantMonthRow) => 
              r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : (val || '-')
          },
        ],
      },
      // 动态来源列（根据配置中心）
      ...generateDynamicSourceColumns(),
      // 重要来源列（动态生成）
      ...generateImportantSourceColumns(),
      // 动态转化率组
      generateRateColumns(),
      // 动态电转门率组
      generateDoorRateColumns(),
      { 
        title: '当面转化率', 
        dataIndex: '当面转化率', 
        key: '当面转化率', 
        width: 90, 
        align: 'center' as const,
        render: (val: string) => <span style={{ color: '#fa8c16', fontWeight: 'bold' }}>{val}</span>
      },
    ]
  }, [generateDynamicSourceColumns, generateImportantSourceColumns, generateRateColumns, generateDoorRateColumns, allCampusMode, selectedMonth, handlePlanChange])

  // 简化版月度列（新4字段版本）
  const simpleMonthlyColumns: ColumnsType<ConsultantMonthRow> = [
    { 
      title: '序号', 
      dataIndex: '序号', 
      width: 50, 
      fixed: 'left' as const,
      align: 'center' as const,
      render: (val: any, r: ConsultantMonthRow) => 
        r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : val
    },
    { 
      title: '咨询师', 
      dataIndex: '咨询师', 
      width: 80, 
      fixed: 'left' as const,
      render: (val: string, r: ConsultantMonthRow) => 
        r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : val
    },
    // 所有媒体来源汇总列组
    {
      title: <span style={{ background: '#e6fffb', padding: '2px 4px', fontWeight: 'bold' }}>所有媒体来源</span>,
      children: [
        { title: '计划收入', dataIndex: '计划收入', key: '计划收入', width: 80, align: 'center' as const },
        { title: '实际收入', dataIndex: '实际收入', key: '实际收入', width: 80, align: 'center' as const },
        { title: '计划招生', dataIndex: '计划招生', key: '计划招生', width: 70, align: 'center' as const },
        { title: '实际招生', dataIndex: '实际招生', key: '实际招生', width: 70, align: 'center' as const },
        { title: '退费数', dataIndex: '退费数', key: '退费数', width: 60, align: 'center' as const },
        { title: '上门总量', dataIndex: '上门总量', key: '上门总量', width: 70, align: 'center' as const },
        { title: '咨询总量', dataIndex: '咨询总量', key: '咨询总量', width: 70, align: 'center' as const },
      ],
    },
    // 各来源类型合并列（简化版使用新4字段）
    {
      title: <span style={{ background: '#ffffcc', padding: '2px 4px', fontWeight: 'bold' }}>SEM</span>,
      children: [
        { title: '收入数', dataIndex: ['SEM', '收入数'], width: 70, align: 'right' as const },
        { title: '招生总数', dataIndex: ['SEM', '招生总数'], width: 60, align: 'center' as const },
        { title: '上门量', dataIndex: ['SEM', '上门量'], width: 55, align: 'center' as const },
        { title: '咨询量', dataIndex: ['SEM', '咨询量'], width: 55, align: 'center' as const },
      ],
    },
    {
      title: <span style={{ background: '#ccffcc', padding: '2px 4px', fontWeight: 'bold' }}>新媒体</span>,
      children: [
        { title: '收入数', dataIndex: ['新媒体', '收入数'], width: 70, align: 'right' as const },
        { title: '招生总数', dataIndex: ['新媒体', '招生总数'], width: 60, align: 'center' as const },
        { title: '上门量', dataIndex: ['新媒体', '上门量'], width: 55, align: 'center' as const },
        { title: '咨询量', dataIndex: ['新媒体', '咨询量'], width: 55, align: 'center' as const },
      ],
    },
    {
      title: <span style={{ background: '#ffd699', padding: '2px 4px', fontWeight: 'bold' }}>口碑</span>,
      children: [
        { title: '收入数', dataIndex: ['口碑', '收入数'], width: 70, align: 'right' as const },
        { title: '招生总数', dataIndex: ['口碑', '招生总数'], width: 60, align: 'center' as const },
        { title: '上门量', dataIndex: ['口碑', '上门量'], width: 55, align: 'center' as const },
        { title: '咨询量', dataIndex: ['口碑', '咨询量'], width: 55, align: 'center' as const },
      ],
    },
    {
      title: <span style={{ background: '#99d6ff', padding: '2px 4px', fontWeight: 'bold' }}>渠道</span>,
      children: [
        { title: '收入数', dataIndex: ['渠道', '收入数'], width: 70, align: 'right' as const },
        { title: '招生总数', dataIndex: ['渠道', '招生总数'], width: 60, align: 'center' as const },
        { title: '上门量', dataIndex: ['渠道', '上门量'], width: 55, align: 'center' as const },
        { title: '咨询量', dataIndex: ['渠道', '咨询量'], width: 55, align: 'center' as const },
      ],
    },
    {
      title: <span style={{ background: '#ffb3b3', padding: '2px 4px', fontWeight: 'bold' }}>合计</span>,
      children: [
        { title: '收入数', dataIndex: ['合计', '收入数'], width: 70, align: 'right' as const, render: (v: number) => <strong>{v > 0 ? v.toLocaleString() : '-'}</strong> },
        { title: '招生总数', dataIndex: ['合计', '招生总数'], width: 60, align: 'center' as const, render: (v: number) => <strong>{v}</strong> },
        { title: '上门量', dataIndex: ['合计', '上门量'], width: 55, align: 'center' as const, render: (v: number) => <strong>{v}</strong> },
        { title: '咨询量', dataIndex: ['合计', '咨询量'], width: 55, align: 'center' as const, render: (v: number) => <strong>{v}</strong> },
      ],
    },
    // 总转化率组（简化版）
    {
      title: <span style={{ background: '#d4edda', padding: '2px 4px', fontWeight: 'bold' }}>总转化率</span>,
      children: [
        { title: '总转化率', dataIndex: '总转化率', width: 75, align: 'center' as const,
          render: (val: string) => <span style={{ color: '#52c41a', fontWeight: 'bold' }}>{val}</span>
        },
        { title: '网络转化率', dataIndex: '网络转化率', width: 80, align: 'center' as const,
          render: (val: string) => <span style={{ color: '#52c41a' }}>{val}</span>
        },
        { title: 'SEM转化率', dataIndex: 'SEM转化率', width: 80, align: 'center' as const,
          render: (val: string) => <span style={{ color: '#52c41a' }}>{val}</span>
        },
        { title: '新媒体转化率', dataIndex: '新媒体转化率', width: 85, align: 'center' as const,
          render: (val: string) => <span style={{ color: '#52c41a' }}>{val}</span>
        },
        { title: '市场口碑转化率', dataIndex: '市场口碑转化率', width: 95, align: 'center' as const,
          render: (val: string) => <span style={{ color: '#52c41a' }}>{val}</span>
        },
        { title: '合作伙伴转化率', dataIndex: '合作伙伴转化率', width: 95, align: 'center' as const,
          render: (val: string) => <span style={{ color: '#52c41a' }}>{val}</span>
        },
        { title: '口碑转化率', dataIndex: '口碑转化率', width: 80, align: 'center' as const,
          render: (val: string) => <span style={{ color: '#52c41a' }}>{val}</span>
        },
        { title: '渠道转化率', dataIndex: '渠道转化率', width: 80, align: 'center' as const,
          render: (val: string) => <span style={{ color: '#52c41a' }}>{val}</span>
        },
      ],
    },
    // 电转上门率组（简化版）
    {
      title: <span style={{ background: '#cce5ff', padding: '2px 4px', fontWeight: 'bold' }}>电转上门率</span>,
      children: [
        { title: '总电转门率', dataIndex: '电转门率', width: 80, align: 'center' as const,
          render: (val: string) => <span style={{ color: '#1890ff', fontWeight: 'bold' }}>{val}</span>
        },
        { title: 'SEM电转门率', dataIndex: 'SEM电转门率', width: 85, align: 'center' as const,
          render: (val: string) => <span style={{ color: '#1890ff' }}>{val}</span>
        },
        { title: '新媒体电转门率', dataIndex: '新媒体电转门率', width: 95, align: 'center' as const,
          render: (val: string) => <span style={{ color: '#1890ff' }}>{val}</span>
        },
        { title: '市场口碑电转门率', dataIndex: '市场口碑电转门率', width: 105, align: 'center' as const,
          render: (val: string) => <span style={{ color: '#1890ff' }}>{val}</span>
        },
        { title: '合作伙伴电转门率', dataIndex: '合作伙伴电转门率', width: 105, align: 'center' as const,
          render: (val: string) => <span style={{ color: '#1890ff' }}>{val}</span>
        },
        { title: '口碑电转门率', dataIndex: '口碑电转门率', width: 90, align: 'center' as const,
          render: (val: string) => <span style={{ color: '#1890ff' }}>{val}</span>
        },
        { title: '渠道电转门率', dataIndex: '渠道电转门率', width: 90, align: 'center' as const,
          render: (val: string) => <span style={{ color: '#1890ff' }}>{val}</span>
        },
      ],
    },
    { 
      title: '当面转化率', 
      dataIndex: '当面转化率', 
      width: 90, 
      align: 'center' as const,
      render: (val: string) => <span style={{ color: '#fa8c16', fontWeight: 'bold' }}>{val}</span>
    },
  ]

  // 年度汇总表格列（支持动态来源）
  const yearlyColumns: ColumnsType<YearlySummary> = useMemo(() => {
    const cols: ColumnsType<YearlySummary> = [
      { 
        title: '咨询师', 
        dataIndex: '咨询师', 
        width: 80, 
        fixed: 'left' as const,
        render: (val: string, r: YearlySummary) => r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : val
      },
    ]
    
    // 各月列
    for (let m = 1; m <= 12; m++) {
      cols.push({
        title: `${m}月`,
        children: [
          { 
            title: '咨询', 
            key: `yearly_month_${m}_咨询`,
            width: 50, 
            align: 'center' as const,
            render: (_: any, r: YearlySummary) => {
              const v = r.各月数据?.[m]?.咨询量 || '-'
              return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v}</strong> : v
            }
          },
          { 
            title: '上门', 
            key: `yearly_month_${m}_上门`,
            width: 50, 
            align: 'center' as const,
            render: (_: any, r: YearlySummary) => {
              const v = r.各月数据?.[m]?.上门量 || '-'
              return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v}</strong> : v
            }
          },
          { 
            title: '报名', 
            key: `yearly_month_${m}_报名`,
            width: 50, 
            align: 'center' as const,
            render: (_: any, r: YearlySummary) => {
              const v = r.各月数据?.[m]?.招生总数 || '-'
              return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v}</strong> : v
            }
          },
        ],
      })
    }
    
    // 年度合计列
    cols.push({
      title: '年度合计',
      children: [
        { 
          title: '收入', 
          key: 'yearly_年度合计_收入',
          width: 80, 
          align: 'right' as const,
          render: (_: any, r: YearlySummary) => {
            const v = r.年度合计?.收入数 ?? 0
            const display = v > 0 ? v.toLocaleString() : '-'
            return <strong style={{ color: '#ff4d4f' }}>{display}</strong>
          }
        },
        { 
          title: '咨询量', 
          key: 'yearly_年度合计_咨询量',
          width: 70, 
          align: 'center' as const,
          render: (_: any, r: YearlySummary) => {
            const v = r.年度合计?.咨询量 ?? 0
            return <strong style={{ color: r.isTotal ? '#ff4d4f' : '#1890ff' }}>{v}</strong>
          }
        },
        { 
          title: '上门', 
          key: 'yearly_年度合计_上门',
          width: 60, 
          align: 'center' as const,
          render: (_: any, r: YearlySummary) => {
            const v = r.年度合计?.上门量 ?? 0
            return <strong style={{ color: r.isTotal ? '#ff4d4f' : '#52c41a' }}>{v}</strong>
          }
        },
        { 
          title: '报名', 
          key: 'yearly_年度合计_报名',
          width: 60, 
          align: 'center' as const,
          render: (_: any, r: YearlySummary) => {
            const v = r.年度合计?.招生总数 ?? 0
            return <strong style={{ color: r.isTotal ? '#ff4d4f' : '#fa8c16' }}>{v}</strong>
          }
        },
      ],
    })
    
    // 动态来源列 - 从配置中心读取
    const bgColors = ['#fff2e8', '#e6f7ff', '#f6ffed', '#fff7e6', '#f9f0ff', '#e6fffb']
    dynamicSourceTypes.forEach((type, index) => {
      const bgColor = bgColors[index % bgColors.length]
      cols.push({
        title: <span style={{ background: bgColor, padding: '2px 6px' }}>{type}</span>,
        children: [
          { 
            title: '收入', 
            key: `yearly_${type}_收入`,
            width: 70, 
            align: 'right' as const,
            render: (_: any, r: YearlySummary) => {
              const v = r.sourceStats?.[type]?.收入数 ?? 0
              const display = v > 0 ? v.toLocaleString() : '-'
              return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{display}</strong> : display
            }
          },
          { 
            title: '招生', 
            key: `yearly_${type}_招生`,
            width: 50, 
            align: 'center' as const,
            render: (_: any, r: YearlySummary) => {
              const v = r.sourceStats?.[type]?.招生总数 || '-'
              return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v}</strong> : v
            }
          },
          { 
            title: '上门', 
            key: `yearly_${type}_上门`,
            width: 50, 
            align: 'center' as const,
            render: (_: any, r: YearlySummary) => {
              const v = r.sourceStats?.[type]?.上门量 || '-'
              return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v}</strong> : v
            }
          },
          { 
            title: '咨询', 
            key: `yearly_${type}_咨询`,
            width: 50, 
            align: 'center' as const,
            render: (_: any, r: YearlySummary) => {
              const v = r.sourceStats?.[type]?.咨询量 || '-'
              return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v}</strong> : v
            }
          },
          { 
            title: '转化率', 
            key: `yearly_${type}_转化率`,
            width: 65, 
            align: 'center' as const,
            render: (_: any, r: YearlySummary) => {
              const rate = r.sourceRates?.[type] ?? '-'
              return <span style={{ color: '#52c41a', fontWeight: r.isTotal ? 'bold' : 'normal' }}>{rate}</span>
            }
          },
          { 
            title: '电转门', 
            key: `yearly_${type}_电转门`,
            width: 65, 
            align: 'center' as const,
            render: (_: any, r: YearlySummary) => {
              const rate = r.sourceDoorRates?.[type] ?? '-'
              return <span style={{ color: '#1890ff', fontWeight: r.isTotal ? 'bold' : 'normal' }}>{rate}</span>
            }
          },
        ],
      })
    })
    
    // 网络小计列
    cols.push({
      title: <span style={{ background: '#e6f7ff', padding: '2px 6px', fontWeight: 'bold' }}>网络小计</span>,
      children: [
        { 
          title: '收入', 
          key: 'yearly_网络小计_收入',
          width: 70, 
          align: 'right' as const,
          render: (_: any, r: YearlySummary) => {
            const v = r.网络小计?.收入数 ?? 0
            return <strong style={{ color: '#ff4d4f' }}>{v > 0 ? v.toLocaleString() : '-'}</strong>
          }
        },
        { 
          title: '招生', 
          key: 'yearly_网络小计_招生',
          width: 50, 
          align: 'center' as const,
          render: (_: any, r: YearlySummary) => {
            const v = r.网络小计?.招生总数 || '-'
            return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v}</strong> : <strong>{v}</strong>
          }
        },
        { 
          title: '上门', 
          key: 'yearly_网络小计_上门',
          width: 50, 
          align: 'center' as const,
          render: (_: any, r: YearlySummary) => {
            const v = r.网络小计?.上门量 || '-'
            return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v}</strong> : <strong>{v}</strong>
          }
        },
        { 
          title: '咨询', 
          key: 'yearly_网络小计_咨询',
          width: 50, 
          align: 'center' as const,
          render: (_: any, r: YearlySummary) => {
            const v = r.网络小计?.咨询量 || '-'
            return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v}</strong> : <strong>{v}</strong>
          }
        },
        { 
          title: '转化率', 
          key: 'yearly_网络小计_转化率',
          width: 65, 
          align: 'center' as const,
          render: (_: any, r: YearlySummary) => {
            const style = { color: '#52c41a', fontWeight: r.isTotal ? 'bold' as const : 'normal' as const }
            return <span style={style}>{r.网络转化率}</span>
          }
        },
        { 
          title: '电转门', 
          key: 'yearly_网络小计_电转门',
          width: 65, 
          align: 'center' as const,
          render: (_: any, r: YearlySummary) => {
            const style = { color: '#1890ff', fontWeight: r.isTotal ? 'bold' as const : 'normal' as const }
            return <span style={style}>{r.网络电转门率}</span>
          }
        },
      ],
    })
    
    // 重要来源列（带⭐标记）
    const allImportantSources = [...重要媒体来源列表, ...重要细分媒体列表]
    const importantColors = ['#fff2e8', '#e6f7ff', '#f6ffed', '#fff7e6', '#f9f0ff', '#e6fffb']
    allImportantSources.forEach((source, index) => {
      const bgColor = importantColors[index % importantColors.length]
      cols.push({
        title: <span style={{ background: bgColor, padding: '2px 6px', fontWeight: 'bold' }}>⭐{source.name}</span>,
        children: [
          { 
            title: '收入', 
            key: `yearly_important_${source.name}_收入`,
            width: 70, 
            align: 'right' as const,
            render: (_: any, r: YearlySummary) => {
              const v = r.importantSources?.[source.name]?.收入数 ?? 0
              const display = v > 0 ? v.toLocaleString() : '-'
              return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{display}</strong> : display
            }
          },
          { 
            title: '招生', 
            key: `yearly_important_${source.name}_招生`,
            width: 50, 
            align: 'center' as const,
            render: (_: any, r: YearlySummary) => {
              const v = r.importantSources?.[source.name]?.招生总数 || '-'
              return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v}</strong> : v
            }
          },
          { 
            title: '上门', 
            key: `yearly_important_${source.name}_上门`,
            width: 50, 
            align: 'center' as const,
            render: (_: any, r: YearlySummary) => {
              const v = r.importantSources?.[source.name]?.上门量 || '-'
              return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v}</strong> : v
            }
          },
          { 
            title: '咨询', 
            key: `yearly_important_${source.name}_咨询`,
            width: 50, 
            align: 'center' as const,
            render: (_: any, r: YearlySummary) => {
              const v = r.importantSources?.[source.name]?.咨询量 || '-'
              return r.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v}</strong> : v
            }
          },
          { 
            title: '转化率', 
            key: `yearly_important_${source.name}_转化率`,
            width: 65, 
            align: 'center' as const,
            render: (_: any, r: YearlySummary) => {
              const stats = r.importantSources?.[source.name]
              if (!stats || stats.咨询量 === 0) return '-'
              const rate = (stats.招生总数 / stats.咨询量 * 100).toFixed(2) + '%'
              return <span style={{ color: '#52c41a', fontWeight: r.isTotal ? 'bold' : 'normal' }}>{rate}</span>
            }
          },
          { 
            title: '电转门', 
            key: `yearly_important_${source.name}_电转门`,
            width: 65, 
            align: 'center' as const,
            render: (_: any, r: YearlySummary) => {
              const stats = r.importantSources?.[source.name]
              if (!stats || stats.咨询量 === 0) return '-'
              const rate = (stats.上门量 / stats.咨询量 * 100).toFixed(2) + '%'
              return <span style={{ color: '#1890ff', fontWeight: r.isTotal ? 'bold' : 'normal' }}>{rate}</span>
            }
          },
        ],
      })
    })
    
    // 总体指标列
    cols.push(
      { 
        title: '总电转门率', 
        dataIndex: '电转门率', 
        width: 85, 
        align: 'center' as const,
        render: (val: string, r: YearlySummary) => (
          <span style={{ color: '#1890ff', fontWeight: r.isTotal ? 'bold' : 'normal' }}>{val}</span>
        )
      },
      { 
        title: '总转化率', 
        dataIndex: '总转化率', 
        width: 80, 
        align: 'center' as const,
        render: (val: string, r: YearlySummary) => (
          <span style={{ color: '#52c41a', fontWeight: r.isTotal ? 'bold' : 'normal' }}>{val}</span>
        )
      },
      { 
        title: '当面转化率', 
        dataIndex: '当面转化率', 
        width: 90, 
        align: 'center' as const,
        render: (val: string, r: YearlySummary) => (
          <span style={{ color: '#fa8c16', fontWeight: r.isTotal ? 'bold' : 'normal' }}>{val}</span>
        )
      }
    )
    
    // 动态来源转化率列组
    cols.push({
      title: <span style={{ background: '#d4edda', padding: '2px 6px' }}>各来源转化率</span>,
      children: [
        ...dynamicSourceTypes.map(type => ({
          title: `${type}转化率`,
          key: `yearly_rate_${type}_转化率`,
          width: 85,
          align: 'center' as const,
          render: (_: any, r: YearlySummary) => {
            const rate = r.sourceRates?.[type] ?? '-'
            return <span style={{ color: '#52c41a', fontWeight: r.isTotal ? 'bold' : 'normal' }}>{rate}</span>
          }
        })),
        // 重要来源转化率
        ...allImportantSources.map(source => ({
          title: `⭐${source.name}转化率`,
          key: `yearly_rate_important_${source.name}_转化率`,
          width: 95,
          align: 'center' as const,
          render: (_: any, r: YearlySummary) => {
            const stats = r.importantSources?.[source.name]
            if (!stats || stats.咨询量 === 0) return '-'
            const rate = (stats.招生总数 / stats.咨询量 * 100).toFixed(2) + '%'
            return <span style={{ color: '#52c41a', fontWeight: r.isTotal ? 'bold' : 'normal' }}>{rate}</span>
          }
        })),
      ],
    })
    
    // 动态来源电转门率列组
    cols.push({
      title: <span style={{ background: '#cce5ff', padding: '2px 6px' }}>各来源电转门率</span>,
      children: [
        ...dynamicSourceTypes.map(type => ({
          title: `${type}电转门`,
          key: `yearly_rate_${type}_电转门`,
          width: 85,
          align: 'center' as const,
          render: (_: any, r: YearlySummary) => {
            const rate = r.sourceDoorRates?.[type] ?? '-'
            return <span style={{ color: '#1890ff', fontWeight: r.isTotal ? 'bold' : 'normal' }}>{rate}</span>
          }
        })),
        // 重要来源电转门率
        ...allImportantSources.map(source => ({
          title: `⭐${source.name}电转门`,
          key: `yearly_rate_important_${source.name}_电转门`,
          width: 95,
          align: 'center' as const,
          render: (_: any, r: YearlySummary) => {
            const stats = r.importantSources?.[source.name]
            if (!stats || stats.咨询量 === 0) return '-'
            const rate = (stats.上门量 / stats.咨询量 * 100).toFixed(2) + '%'
            return <span style={{ color: '#1890ff', fontWeight: r.isTotal ? 'bold' : 'normal' }}>{rate}</span>
          }
        })),
      ],
    })
    
    return cols
  }, [dynamicSourceTypes, 重要媒体来源列表, 重要细分媒体列表])

  // 月份选择Tab
  const monthTabs = Array.from({ length: 12 }, (_, i) => ({
    key: String(i + 1),
    label: `${i + 1}月`,
  }))

  return (
    <NoCopyContainer warningMessage="咨询部门数据禁止复制">
      <Card>
        {/* 标题和筛选 */}
        <div style={{ marginBottom: 16, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <Title level={4} style={{ margin: 0, color: '#52c41a' }}>
            清美教育集团{selectedYear}年度招生数据核心数据看板（月+咨询师+年）
            {!allCampusMode && activeCampus && ` - ${activeCampus}`}
          </Title>
          <Space>
            <Text>全部校区:</Text>
            <Switch checked={allCampusMode} onChange={setAllCampusMode} />
            <DatePicker
              picker="year"
              value={dayjs().year(selectedYear)}
              onChange={(date) => date && setSelectedYear(date.year())}
              allowClear={false}
            />
            <Button icon={<ReloadOutlined />} onClick={loadData}>刷新</Button>
            <Button icon={<SettingOutlined />} onClick={reloadConfig} disabled={configLoading}>重载配置</Button>
            {!allCampusMode && pendingPlanChanges.size > 0 && (
              <Button 
                type="primary" 
                icon={<SaveOutlined />} 
                onClick={savePlanData} 
                loading={savingPlan}
              >
                保存计划数据 ({pendingPlanChanges.size})
              </Button>
            )}
          </Space>
        </div>

        {/* 配置错误提示 */}
        {configError && (
          <Alert 
            message="配置加载失败" 
            description={`使用默认配置：${configError}`}
            type="warning" 
            showIcon 
            style={{ marginBottom: 16 }}
            closable
          />
        )}
        
        {/* 计划数据编辑提示 */}
        {!allCampusMode && activeTab === 'monthly' && (
          <Alert
            message="计划数据可编辑"
            description="您可以直接在表格中编辑「计划收入」和「计划招生」，编辑后点击右上角的「保存计划数据」按钮保存。"
            type="info"
            showIcon
            style={{ marginBottom: 16 }}
            closable
          />
        )}

        {/* 主Tab切换 */}
        <Tabs
          activeKey={activeTab}
          onChange={setActiveTab}
          items={[
            { key: 'monthly', label: '按月查看' },
            { key: 'yearly', label: '年度汇总' },
          ]}
        />

        <Spin spinning={loading || configLoading}>
          {activeTab === 'monthly' ? (
            <>
              {/* 月份选择 */}
              <Tabs
                activeKey={selectedMonth ? String(selectedMonth) : '1'}
                onChange={(key) => setSelectedMonth(Number(key))}
                items={monthTabs}
                size="small"
                style={{ marginBottom: 16 }}
              />
              
              {/* 月度数据表格 */}
              {selectedMonth && (
                <div>
                  <div style={{ 
                    background: '#90EE90', 
                    padding: '8px 16px', 
                    fontWeight: 'bold', 
                    marginBottom: 8 
                  }}>
                    {selectedYear}年{selectedMonth}月 咨询师数据汇总
                  </div>
                  <Table
                    columns={monthlyColumns}
                    dataSource={currentMonthData}
                    rowKey="key"
                    size="small"
                    scroll={{ x: 2500 }}
                    pagination={false}
                    bordered
                    rowClassName={(r) => r.isTotal ? 'total-row' : ''}
                  />
                </div>
              )}
            </>
          ) : (
            /* 年度汇总表格 */
            <div>
              <div style={{ 
                background: '#FFD700', 
                padding: '8px 16px', 
                fontWeight: 'bold', 
                marginBottom: 8 
              }}>
                {selectedYear}年度 咨询师数据汇总（按月）
              </div>
              <Table
                columns={yearlyColumns}
                dataSource={getYearlySummary}
                rowKey="咨询师"
                size="small"
                scroll={{ x: 4500 }}
                pagination={false}
                bordered
              />
            </div>
          )}
        </Spin>

        <style>{`
          .total-row td {
            background: #fff7e6 !important;
            font-weight: bold;
          }
        `}</style>
      </Card>
    </NoCopyContainer>
  )
}

export default ConsultantYearlyDashboard
