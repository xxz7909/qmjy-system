/**
 * 清美教育集团年度招生数据核心数据看板（咨询师年度）
 * 
 * 显示各校区各咨询师年度招生核心数据：
 * - 按来源类型分类统计（新媒体、合作伙伴、免费推广、SEM、口碑等）
 * - 年度转化率统计
 * 
 * 咨询师列表从 public.users 表动态获取（根据部门=咨询部判断）
 * 来源分类规则从配置中心动态获取（useMediaSourceConfig Hook）
 * 支持全部校区/各校区筛选，与全局校区选择器联动
 * 
 * 计算公式：
 * - 总转化率 = 报名数/咨询量
 * - 电转门率 = 上门量/咨询量
 * - 当面转化率 = 报名数/上门量（上门转化率）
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
  Alert,
  Select,
} from 'antd'
import { ReloadOutlined } from '@ant-design/icons'
import type { ColumnsType } from 'antd/es/table'
import dayjs from 'dayjs'
import { useCampusStore } from '@/stores/campusStore'
import { NoCopyContainer } from '@/components/common'
import * as consultApi from '@/pages/consult/type-count-system/api'
import type { ConsultationRecord, ConsultationQueryParams } from '@/pages/consult/type-count-system/types'
import { useMediaSourceConfig } from '@/hooks/useMediaSourceConfig'
import { getConsultantsByCampus, type ConsultantsByCampusResponse } from '@/services/consult/consultantList'

const { Title } = Typography

// 来源类型统计数据（每个一级来源都有这4个字段）
interface SourceTypeStats {
  收入数: number
  招生总数: number
  上门量: number
  咨询量: number
}

// 咨询师年度数据行（使用动态来源类型）
interface ConsultantYearlyRow {
  key: string
  序号: number | string
  校区: string
  咨询师: string
  isTotal?: boolean
  isCampusTotal?: boolean  // 校区小计
  // 所有媒体来源汇总字段（在来源类型列之前显示）
  计划收入: number
  实际收入: number
  计划招生: number
  实际招生: number
  退费数: number
  上门总量: number
  咨询总量: number
  // 各来源类型数据（动态key）
  来源数据: Record<string, SourceTypeStats>
  // 重要来源数据（is_important=true的媒体来源和细分媒体）
  importantSources: Record<string, SourceTypeStats>
  // 年度汇总
  年度咨询量: number
  年度上门: number
  年度报名: number
  上门转化率: string  // 当面转化率 = 报名/上门
  总转化率: string    // 报名/咨询量
  电转门率: string    // 上门/咨询量
  // 动态来源转化率
  来源转化率: Record<string, string>  // 各来源的总转化率(招生/咨询量)
  来源电转门率: Record<string, string>  // 各来源的电转门率(上门/咨询量)
}

// 计算百分比
const calcRate = (numerator: number, denominator: number): string => {
  if (denominator === 0) return '-'
  return (numerator / denominator * 100).toFixed(2) + '%'
}

// 创建空来源类型数据
const createEmptySourceStats = (): SourceTypeStats => ({
  收入数: 0,
  招生总数: 0,
  上门量: 0,
  咨询量: 0,
})

const ConsultantYearlyBoard: React.FC = () => {
  const { currentCampus, getAllCampuses, setCampus } = useCampusStore()
  const allCampuses = getAllCampuses()
  
  const { loading: configLoading, fullConfigTree, getMediaSourcesByCategory, 重要媒体来源列表, 重要细分媒体列表 } = useMediaSourceConfig()

  // 动态生成来源类型列表（按sort_order排序）- 完全从配置中心获取
  // 网络来源需要展开为其下的媒体来源
  // 其他一级量来源直接作为分类
  const dynamicSourceTypes = useMemo(() => {
    // 保护：配置为空时返回空数组，等待配置加载
    if (!fullConfigTree.categories || fullConfigTree.categories.length === 0) {
      return [] // 返回空数组，等待配置加载
    }
    
    const types: string[] = []
    fullConfigTree.categories.forEach(category => {
      if (category.name === '网络') {
        // 网络下的媒体来源展开为独立分类（使用原始名称）
        category.sources.forEach(source => {
          if (!types.includes(source.name)) {
            types.push(source.name)
          }
        })
      } else {
        // 其他量来源直接添加
        if (!types.includes(category.name)) {
          types.push(category.name)
        }
      }
    })
    return types
  }, [fullConfigTree])

  // 创建空行数据（使用动态来源类型和重要来源）
  const createEmptyRow = useCallback((key: string, campus: string, consultant: string, idx: number | string): ConsultantYearlyRow => {
    const row: ConsultantYearlyRow = {
      key,
      序号: idx,
      校区: campus,
      咨询师: consultant,
      // 固定汇总字段
      计划收入: 0,
      实际收入: 0,
      计划招生: 0,
      实际招生: 0,
      退费数: 0,
      上门总量: 0,
      咨询总量: 0,
      来源数据: {},
      importantSources: {},
      年度咨询量: 0,
      年度上门: 0,
      年度报名: 0,
      上门转化率: '-',
      总转化率: '-',
      电转门率: '-',
      来源转化率: {},
      来源电转门率: {},
    }
    // 初始化动态来源类型
    dynamicSourceTypes.forEach(type => {
      row.来源数据[type] = createEmptySourceStats()
      row.来源转化率[type] = '-'
      row.来源电转门率[type] = '-'
    })
    // 初始化重要来源
    重要媒体来源列表.forEach(source => {
      row.importantSources[source.name] = createEmptySourceStats()
    })
    重要细分媒体列表.forEach(detail => {
      row.importantSources[detail.name] = createEmptySourceStats()
    })
    return row
  }, [dynamicSourceTypes, 重要媒体来源列表, 重要细分媒体列表])

  const [loading, setLoading] = useState(false)
  const [rawData, setRawData] = useState<ConsultationRecord[]>([])
  const [selectedYear, setSelectedYear] = useState<number>(dayjs().year())
  const [selectedCampus, setSelectedCampus] = useState<string | undefined>(currentCampus || undefined)
  
  // 咨询师列表数据
  const [consultantsData, setConsultantsData] = useState<ConsultantsByCampusResponse[]>([])
  const [consultantsLoading, setConsultantsLoading] = useState(false)

  // 监听全局校区变化
  useEffect(() => {
    setSelectedCampus(currentCampus || undefined)
  }, [currentCampus])

  // 校区变化时同步到全局选择器
  const handleCampusChange = useCallback((campus: string | undefined) => {
    setSelectedCampus(campus)
    if (campus) {
      setCampus(campus)
    }
  }, [setCampus])

  // 加载咨询师列表
  const loadConsultants = useCallback(async () => {
    setConsultantsLoading(true)
    try {
      const data = await getConsultantsByCampus()
      setConsultantsData(data)
    } catch (error) {
      console.error('加载咨询师列表失败:', error)
      message.error('加载咨询师列表失败')
    } finally {
      setConsultantsLoading(false)
    }
  }, [])

  // 加载全年数据
  const loadData = useCallback(async () => {
    setLoading(true)
    try {
      const params: ConsultationQueryParams = {
        start_date: `${selectedYear}-01-01`,
        end_date: `${selectedYear}-12-31`,
        page: 1,
        page_size: 1000,
        ...(selectedCampus ? { campus: selectedCampus } : {}),
      }
      
      const response = await consultApi.getConsultationRecords(params)
      setRawData(response.数据列表)
    } catch (error) {
      console.error('加载数据失败:', error)
      message.error('加载数据失败')
    } finally {
      setLoading(false)
    }
  }, [selectedYear, selectedCampus])

  useEffect(() => {
    loadConsultants()
  }, [loadConsultants])

  useEffect(() => {
    loadData()
  }, [loadData])

  // 获取校区选项列表
  const campusOptions = useMemo(() => {
    const options = [{ value: '', label: '全部校区' }]
    // 从咨询师数据中获取有咨询师的校区
    const campusesWithConsultants = consultantsData.map(c => c.campus)
    
    // 合并系统校区和有咨询师的校区
    const allCampusNames = new Set([
      ...allCampuses.map(c => c.name),
      ...campusesWithConsultants
    ])
    
    Array.from(allCampusNames).sort().forEach(name => {
      options.push({ value: name, label: name })
    })
    return options
  }, [allCampuses, consultantsData])

  // 获取当前筛选校区的咨询师列表
  const currentCampusConsultants = useMemo(() => {
    if (!selectedCampus) {
      // 全部校区：返回所有咨询师
      const all: Record<string, string[]> = {}
      consultantsData.forEach(c => {
        all[c.campus] = c.consultants
      })
      return all
    }
    // 特定校区
    const campusData = consultantsData.find(c => c.campus === selectedCampus)
    return campusData ? { [selectedCampus]: campusData.consultants } : {}
  }, [selectedCampus, consultantsData])

  // 根据记录判断来源类型（返回动态类型名称）- 从配置树中查找
  // 注意：record.媒体来源 实际存的是"细分媒体"名称（如"视频"、"百度推广"）
  const getSourceType = useCallback((record: ConsultationRecord): string => {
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
              return mediaSource.name // 返回媒体来源名称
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

  // 按咨询师汇总年度数据
  const consultantYearlyData = useMemo((): ConsultantYearlyRow[] => {
    // 排除无效量和不算量
    const validData = rawData.filter(r => r.是否无效量 !== 1 && r.是否不算量 !== 1)
    
    // 按校区+咨询师分组
    const consultantMap = new Map<string, ConsultationRecord[]>()
    validData.forEach(r => {
      const campus = r.校区 || '未分配'
      const consultant = r.咨询师 || '未分配'
      const key = `${campus}__${consultant}`
      if (!consultantMap.has(key)) consultantMap.set(key, [])
      consultantMap.get(key)!.push(r)
    })

    const result: ConsultantYearlyRow[] = []
    const totalRow = createEmptyRow('total', '', '合计', '合计')
    totalRow.isTotal = true

    let globalIdx = 1

    // 按校区分组处理
    const campusOrder = Object.keys(currentCampusConsultants).sort()

    campusOrder.forEach(campus => {
      const consultants = currentCampusConsultants[campus] || []
      const campusTotal = createEmptyRow(`campus_total_${campus}`, campus, '小计', '')
      campusTotal.isCampusTotal = true

      consultants.forEach(consultant => {
        const key = `${campus}__${consultant}`
        const records = consultantMap.get(key) || []
        
        const row = createEmptyRow(`row_${campus}_${consultant}`, campus, consultant, globalIdx++)

        // 按来源类型统计数据
        records.forEach(record => {
          const sourceType = getSourceType(record)
          
          // 确保该来源类型存在于行数据中
          if (!row.来源数据[sourceType]) {
            row.来源数据[sourceType] = createEmptySourceStats()
          }
          if (!campusTotal.来源数据[sourceType]) {
            campusTotal.来源数据[sourceType] = createEmptySourceStats()
          }
          if (!totalRow.来源数据[sourceType]) {
            totalRow.来源数据[sourceType] = createEmptySourceStats()
          }
          
          // 来源类型统计（新4字段：收入数、招生总数、上门量、咨询量）
          row.来源数据[sourceType].咨询量++
          campusTotal.来源数据[sourceType].咨询量++
          totalRow.来源数据[sourceType].咨询量++
          
          if (record.是否上门 === 1) {
            row.来源数据[sourceType].上门量++
            campusTotal.来源数据[sourceType].上门量++
            totalRow.来源数据[sourceType].上门量++
          }
          if (record.是否报名 === 1) {
            row.来源数据[sourceType].招生总数++
            campusTotal.来源数据[sourceType].招生总数++
            totalRow.来源数据[sourceType].招生总数++
          }
          // 收入数 = 缴费金额 + 订座金额（仅统计已报名且未退费的记录）
          if (record.是否报名 === 1 && record.是否退费 !== 1) {
            const income = (record.缴费金额 || 0) + (record.订座金额 || 0)
            row.来源数据[sourceType].收入数 += income
            campusTotal.来源数据[sourceType].收入数 += income
            totalRow.来源数据[sourceType].收入数 += income
          }
          
          // 重要来源统计（按媒体来源和细分媒体匹配）
          const 媒体来源 = record.媒体来源 || ''
          const 细分媒体 = (record as any).细分媒体 || ''
          const recordIncome = (record.是否报名 === 1 && record.是否退费 !== 1) 
            ? (record.缴费金额 || 0) + (record.订座金额 || 0) : 0
          
          // 匹配重要媒体来源
          if (媒体来源 && row.importantSources[媒体来源]) {
            row.importantSources[媒体来源].咨询量++
            campusTotal.importantSources[媒体来源].咨询量++
            totalRow.importantSources[媒体来源].咨询量++
            row.importantSources[媒体来源].收入数 += recordIncome
            campusTotal.importantSources[媒体来源].收入数 += recordIncome
            totalRow.importantSources[媒体来源].收入数 += recordIncome
            if (record.是否上门 === 1) {
              row.importantSources[媒体来源].上门量++
              campusTotal.importantSources[媒体来源].上门量++
              totalRow.importantSources[媒体来源].上门量++
            }
            if (record.是否报名 === 1) {
              row.importantSources[媒体来源].招生总数++
              campusTotal.importantSources[媒体来源].招生总数++
              totalRow.importantSources[媒体来源].招生总数++
            }
          }
          
          // 匹配重要细分媒体
          if (细分媒体 && row.importantSources[细分媒体]) {
            row.importantSources[细分媒体].咨询量++
            campusTotal.importantSources[细分媒体].咨询量++
            totalRow.importantSources[细分媒体].咨询量++
            row.importantSources[细分媒体].收入数 += recordIncome
            campusTotal.importantSources[细分媒体].收入数 += recordIncome
            totalRow.importantSources[细分媒体].收入数 += recordIncome
            if (record.是否上门 === 1) {
              row.importantSources[细分媒体].上门量++
              campusTotal.importantSources[细分媒体].上门量++
              totalRow.importantSources[细分媒体].上门量++
            }
            if (record.是否报名 === 1) {
              row.importantSources[细分媒体].招生总数++
              campusTotal.importantSources[细分媒体].招生总数++
              totalRow.importantSources[细分媒体].招生总数++
            }
          }
          
          // 年度合计
          row.年度咨询量++
          campusTotal.年度咨询量++
          totalRow.年度咨询量++
          
          // 咨询总量（与年度咨询量相同）
          row.咨询总量++
          campusTotal.咨询总量++
          totalRow.咨询总量++
          
          if (record.是否上门 === 1) {
            row.年度上门++
            campusTotal.年度上门++
            totalRow.年度上门++
            // 上门总量
            row.上门总量++
            campusTotal.上门总量++
            totalRow.上门总量++
          }
          if (record.是否报名 === 1) {
            row.年度报名++
            campusTotal.年度报名++
            totalRow.年度报名++
            // 实际招生（报名数）
            row.实际招生++
            campusTotal.实际招生++
            totalRow.实际招生++
          }
        })

        // 计算总体转化率
        row.总转化率 = calcRate(row.年度报名, row.年度咨询量)
        row.电转门率 = calcRate(row.年度上门, row.年度咨询量)
        row.上门转化率 = calcRate(row.年度报名, row.年度上门)
        
        // 计算各来源的转化率
        dynamicSourceTypes.forEach(type => {
          const stats = row.来源数据[type]
          if (stats) {
            row.来源转化率[type] = calcRate(stats.招生总数, stats.咨询量)
            row.来源电转门率[type] = calcRate(stats.上门量, stats.咨询量)
          }
        })

        result.push(row)
      })

      // 校区小计转化率
      campusTotal.总转化率 = calcRate(campusTotal.年度报名, campusTotal.年度咨询量)
      campusTotal.电转门率 = calcRate(campusTotal.年度上门, campusTotal.年度咨询量)
      campusTotal.上门转化率 = calcRate(campusTotal.年度报名, campusTotal.年度上门)
      // 校区小计各来源转化率
      dynamicSourceTypes.forEach(type => {
        const stats = campusTotal.来源数据[type]
        if (stats) {
          campusTotal.来源转化率[type] = calcRate(stats.招生总数, stats.咨询量)
          campusTotal.来源电转门率[type] = calcRate(stats.上门量, stats.咨询量)
        }
      })

      // 如果显示多个校区，添加校区小计行
      if (campusOrder.length > 1) {
        result.push(campusTotal)
      }
    })

    // 计算总计行转化率
    totalRow.总转化率 = calcRate(totalRow.年度报名, totalRow.年度咨询量)
    totalRow.电转门率 = calcRate(totalRow.年度上门, totalRow.年度咨询量)
    totalRow.上门转化率 = calcRate(totalRow.年度报名, totalRow.年度上门)
    // 总计各来源转化率
    dynamicSourceTypes.forEach(type => {
      const stats = totalRow.来源数据[type]
      if (stats) {
        totalRow.来源转化率[type] = calcRate(stats.招生总数, stats.咨询量)
        totalRow.来源电转门率[type] = calcRate(stats.上门量, stats.咨询量)
      }
    })

    result.push(totalRow)
    return result
  }, [rawData, currentCampusConsultants, getSourceType, dynamicSourceTypes, createEmptyRow])

  // 生成来源类型列（动态生成，按配置中心的sort_order排序）
  // 每个一级来源都有合并列标题，包含4个子列：收入数、招生总数、上门量、咨询量
  const sourceTypeColumns = useMemo(() => {
    const cols: any[] = []
    // 来源类型的背景色映射
    const sourceColors: Record<string, string> = {
      'SEM': '#ffffcc',
      '新媒体': '#ccffcc',
      '合作伙伴': '#ffcccc',
      '免费推广': '#e6ccff',
      '口碑': '#ffd699',
      '渠道': '#99d6ff',
      '校区新媒体': '#d9b3ff',
    }
    
    dynamicSourceTypes.forEach((sourceType, index) => {
      const bgColor = sourceColors[sourceType] || `hsl(${(index * 40) % 360}, 70%, 85%)`
      cols.push({
        title: <span style={{ background: bgColor, padding: '2px 6px', fontWeight: 'bold' }}>{sourceType}</span>,
        children: [
          { 
            title: '收入数', 
            dataIndex: ['来源数据', sourceType, '收入数'], 
            key: `source_${sourceType}_income`, 
            width: 70, 
            align: 'right' as const,
            render: (_val: number, row: ConsultantYearlyRow) => {
              const v = row.来源数据[sourceType]?.收入数 ?? 0
              const display = v > 0 ? v.toLocaleString() : '-'
              const style = row.isTotal || row.isCampusTotal ? { color: '#ff4d4f', fontWeight: 'bold' as const } : {}
              return <span style={style}>{display}</span>
            }
          },
          { 
            title: '招生总数', 
            dataIndex: ['来源数据', sourceType, '招生总数'], 
            key: `source_${sourceType}_enroll`, 
            width: 60, 
            align: 'center' as const,
            render: (_val: number, row: ConsultantYearlyRow) => {
              const v = row.来源数据[sourceType]?.招生总数 ?? 0
              const style = row.isTotal || row.isCampusTotal ? { color: '#ff4d4f', fontWeight: 'bold' as const } : {}
              return <span style={style}>{v}</span>
            }
          },
          { 
            title: '上门量', 
            dataIndex: ['来源数据', sourceType, '上门量'], 
            key: `source_${sourceType}_visit`, 
            width: 55, 
            align: 'center' as const,
            render: (_val: number, row: ConsultantYearlyRow) => {
              const v = row.来源数据[sourceType]?.上门量 ?? 0
              const style = row.isTotal || row.isCampusTotal ? { color: '#ff4d4f', fontWeight: 'bold' as const } : {}
              return <span style={style}>{v}</span>
            }
          },
          { 
            title: '咨询量', 
            dataIndex: ['来源数据', sourceType, '咨询量'], 
            key: `source_${sourceType}_consult`, 
            width: 55, 
            align: 'center' as const,
            render: (_val: number, row: ConsultantYearlyRow) => {
              const v = row.来源数据[sourceType]?.咨询量 ?? 0
              const style = row.isTotal || row.isCampusTotal ? { color: '#ff4d4f', fontWeight: 'bold' as const } : {}
              return <span style={style}>{v}</span>
            }
          },
        ],
      })
    })
    return cols
  }, [dynamicSourceTypes])

  // 生成重要来源的动态列
  const importantSourceColumns = useMemo(() => {
    const cols: any[] = []
    const allImportantSources = [...重要媒体来源列表, ...重要细分媒体列表]
    
    if (allImportantSources.length === 0) {
      return []
    }
    
    const bgColors = ['#fff2e8', '#e6f7ff', '#f6ffed', '#fff7e6', '#f9f0ff', '#e6fffb']
    
    allImportantSources.forEach((source, index) => {
      const bgColor = bgColors[index % bgColors.length]
      cols.push({
        title: <span style={{ background: bgColor, padding: '2px 6px', fontWeight: 'bold' }}>⭐{source.name}</span>,
        children: [
          { 
            title: '收入数', 
            key: `important_${source.name}_收入数`, 
            width: 70, 
            align: 'right' as const,
            render: (_: any, row: ConsultantYearlyRow) => {
              const v = row.importantSources?.[source.name]?.收入数 ?? 0
              const display = v > 0 ? v.toLocaleString() : '-'
              const style = row.isTotal || row.isCampusTotal ? { color: '#ff4d4f', fontWeight: 'bold' as const } : {}
              return <span style={style}>{display}</span>
            }
          },
          { 
            title: '招生数', 
            key: `important_${source.name}_招生总数`, 
            width: 60, 
            align: 'center' as const,
            render: (_: any, row: ConsultantYearlyRow) => {
              const v = row.importantSources?.[source.name]?.招生总数 ?? 0
              const style = row.isTotal || row.isCampusTotal ? { color: '#ff4d4f', fontWeight: 'bold' as const } : {}
              return <span style={style}>{v || '-'}</span>
            }
          },
          { 
            title: '上门量', 
            key: `important_${source.name}_上门量`, 
            width: 55, 
            align: 'center' as const,
            render: (_: any, row: ConsultantYearlyRow) => {
              const v = row.importantSources?.[source.name]?.上门量 ?? 0
              const style = row.isTotal || row.isCampusTotal ? { color: '#ff4d4f', fontWeight: 'bold' as const } : {}
              return <span style={style}>{v || '-'}</span>
            }
          },
          { 
            title: '咨询量', 
            key: `important_${source.name}_咨询量`, 
            width: 55, 
            align: 'center' as const,
            render: (_: any, row: ConsultantYearlyRow) => {
              const v = row.importantSources?.[source.name]?.咨询量 ?? 0
              const style = row.isTotal || row.isCampusTotal ? { color: '#ff4d4f', fontWeight: 'bold' as const } : {}
              return <span style={style}>{v || '-'}</span>
            }
          },
          { 
            title: '转化率', 
            key: `important_${source.name}_转化率`, 
            width: 70, 
            align: 'center' as const,
            render: (_: any, row: ConsultantYearlyRow) => {
              const stats = row.importantSources?.[source.name]
              if (!stats || stats.咨询量 === 0) return '-'
              const rate = (stats.招生总数 / stats.咨询量 * 100).toFixed(2) + '%'
              return <span style={{ color: '#52c41a', fontWeight: row.isTotal || row.isCampusTotal ? 'bold' : 'normal' }}>{rate}</span>
            }
          },
          { 
            title: '电转门', 
            key: `important_${source.name}_电转门率`, 
            width: 70, 
            align: 'center' as const,
            render: (_: any, row: ConsultantYearlyRow) => {
              const stats = row.importantSources?.[source.name]
              if (!stats || stats.咨询量 === 0) return '-'
              const rate = (stats.上门量 / stats.咨询量 * 100).toFixed(2) + '%'
              return <span style={{ color: '#1890ff', fontWeight: row.isTotal || row.isCampusTotal ? 'bold' : 'normal' }}>{rate}</span>
            }
          },
        ],
      })
    })
    
    return cols
  }, [重要媒体来源列表, 重要细分媒体列表])

  // 表格列定义
  const columns: ColumnsType<ConsultantYearlyRow> = useMemo(() => [
    { 
      title: '序号', 
      dataIndex: '序号', 
      key: '序号', 
      width: 50, 
      fixed: 'left' as const,
      align: 'center' as const,
      render: (val, row) => {
        if (row.isTotal) return <strong style={{ color: '#ff4d4f' }}>合计</strong>
        if (row.isCampusTotal) return <strong style={{ color: '#fa8c16' }}>小计</strong>
        return val
      }
    },
    { 
      title: '校区', 
      dataIndex: '校区', 
      key: '校区', 
      width: 80, 
      fixed: 'left' as const,
      render: (val, row) => {
        if (row.isTotal) return <strong style={{ color: '#ff4d4f' }}>{selectedCampus || '全部校区'}</strong>
        if (row.isCampusTotal) return <strong style={{ color: '#fa8c16' }}>{val}</strong>
        return val
      }
    },
    { 
      title: '咨询师', 
      dataIndex: '咨询师', 
      key: '咨询师', 
      width: 80, 
      fixed: 'left' as const,
      render: (val, row) => {
        if (row.isTotal) return <strong style={{ color: '#ff4d4f' }}>{val}</strong>
        if (row.isCampusTotal) return <strong style={{ color: '#fa8c16' }}>{val}</strong>
        return val
      }
    },
    // 所有媒体来源汇总列组
    {
      title: <span style={{ background: '#e6fffb', padding: '2px 6px', fontWeight: 'bold' }}>所有媒体来源</span>,
      children: [
        { 
          title: '计划收入', 
          dataIndex: '计划收入', 
          key: '计划收入', 
          width: 80, 
          align: 'right' as const,
          render: (val: number, row: ConsultantYearlyRow) => {
            const display = val > 0 ? val.toLocaleString() : '-'
            const style = row.isTotal || row.isCampusTotal ? { color: '#ff4d4f', fontWeight: 'bold' as const } : {}
            return <span style={style}>{display}</span>
          }
        },
        { 
          title: '实际收入', 
          dataIndex: '实际收入', 
          key: '实际收入', 
          width: 80, 
          align: 'right' as const,
          render: (val: number, row: ConsultantYearlyRow) => {
            const display = val > 0 ? val.toLocaleString() : '-'
            const style = row.isTotal || row.isCampusTotal ? { color: '#ff4d4f', fontWeight: 'bold' as const } : {}
            return <span style={style}>{display}</span>
          }
        },
        { 
          title: '计划招生', 
          dataIndex: '计划招生', 
          key: '计划招生', 
          width: 70, 
          align: 'center' as const,
          render: (val: number, row: ConsultantYearlyRow) => {
            const display = val > 0 ? val : '-'
            const style = row.isTotal || row.isCampusTotal ? { color: '#ff4d4f', fontWeight: 'bold' as const } : {}
            return <span style={style}>{display}</span>
          }
        },
        { 
          title: '实际招生', 
          dataIndex: '实际招生', 
          key: '实际招生', 
          width: 70, 
          align: 'center' as const,
          render: (val: number, row: ConsultantYearlyRow) => {
            const style = row.isTotal || row.isCampusTotal ? { color: '#ff4d4f', fontWeight: 'bold' as const } : {}
            return <span style={style}>{val}</span>
          }
        },
        { 
          title: '退费数', 
          dataIndex: '退费数', 
          key: '退费数', 
          width: 60, 
          align: 'center' as const,
          render: (val: number, row: ConsultantYearlyRow) => {
            const style = row.isTotal || row.isCampusTotal ? { color: '#ff4d4f', fontWeight: 'bold' as const } : {}
            return <span style={style}>{val}</span>
          }
        },
        { 
          title: '上门总量', 
          dataIndex: '上门总量', 
          key: '上门总量', 
          width: 70, 
          align: 'center' as const,
          render: (val: number, row: ConsultantYearlyRow) => {
            const style = row.isTotal || row.isCampusTotal ? { color: '#ff4d4f', fontWeight: 'bold' as const } : {}
            return <span style={style}>{val}</span>
          }
        },
        { 
          title: '咨询总量', 
          dataIndex: '咨询总量', 
          key: '咨询总量', 
          width: 70, 
          align: 'center' as const,
          render: (val: number, row: ConsultantYearlyRow) => {
            const style = row.isTotal || row.isCampusTotal ? { color: '#ff4d4f', fontWeight: 'bold' as const } : {}
            return <span style={style}>{val}</span>
          }
        },
      ],
    },
    ...sourceTypeColumns,
    // 重要来源列（动态生成）
    ...importantSourceColumns,
    {
      title: '年度汇总',
      children: [
        { 
          title: '咨询量', 
          dataIndex: '年度咨询量', 
          key: '年度咨询量', 
          width: 60, 
          align: 'center' as const,
          render: (val: number, row) => {
            const style = row.isTotal || row.isCampusTotal ? { color: '#ff4d4f', fontWeight: 'bold' as const } : {}
            return <span style={style}>{val}</span>
          }
        },
        { 
          title: '上门量', 
          dataIndex: '年度上门', 
          key: '年度上门', 
          width: 60, 
          align: 'center' as const,
          render: (val: number, row) => {
            const style = row.isTotal || row.isCampusTotal ? { color: '#ff4d4f', fontWeight: 'bold' as const } : {}
            return <span style={style}>{val}</span>
          }
        },
        { 
          title: '报名数', 
          dataIndex: '年度报名', 
          key: '年度报名', 
          width: 60, 
          align: 'center' as const,
          render: (val: number, row) => {
            const style = row.isTotal || row.isCampusTotal ? { color: '#ff4d4f', fontWeight: 'bold' as const } : {}
            return <span style={style}>{val}</span>
          }
        },
        { 
          title: '上门转化率', 
          dataIndex: '上门转化率', 
          key: '上门转化率', 
          width: 80, 
          align: 'center' as const,
          render: (val: string, row) => (
            <span style={{ color: '#fa8c16', fontWeight: row.isTotal || row.isCampusTotal ? 'bold' : 'normal' }}>{val}</span>
          )
        },
        { 
          title: '总转化率', 
          dataIndex: '总转化率', 
          key: '总转化率', 
          width: 80, 
          align: 'center' as const,
          render: (val: string, row) => (
            <span style={{ color: '#52c41a', fontWeight: row.isTotal || row.isCampusTotal ? 'bold' : 'normal' }}>{val}</span>
          )
        },
        { 
          title: '电转门率', 
          dataIndex: '电转门率', 
          key: '电转门率', 
          width: 80, 
          align: 'center' as const,
          render: (val: string, row) => (
            <span style={{ color: '#1890ff', fontWeight: row.isTotal || row.isCampusTotal ? 'bold' : 'normal' }}>{val}</span>
          )
        },
      ],
    },
    // 动态来源转化率列组
    {
      title: <span style={{ background: '#e6f7ff', padding: '2px 6px' }}>总转化率</span>,
      children: [
        ...dynamicSourceTypes.map(type => ({
          title: `${type}转化率`,
          key: `${type}_转化率`,
          width: 80,
          align: 'center' as const,
          render: (_: any, row: ConsultantYearlyRow) => {
            const val = row.来源转化率?.[type] ?? '-'
            return <span style={{ color: '#52c41a', fontWeight: row.isTotal || row.isCampusTotal ? 'bold' : 'normal' }}>{val}</span>
          }
        })),
        // 动态添加重要来源转化率
        ...[...重要媒体来源列表, ...重要细分媒体列表].map(source => ({
          title: `⭐${source.name}转化率`,
          key: `important_${source.name}_rate_转化率`,
          width: 95,
          align: 'center' as const,
          render: (_: any, row: ConsultantYearlyRow) => {
            const stats = row.importantSources?.[source.name]
            if (!stats || stats.咨询量 === 0) return '-'
            const rate = (stats.招生总数 / stats.咨询量 * 100).toFixed(2) + '%'
            return <span style={{ color: '#52c41a', fontWeight: row.isTotal || row.isCampusTotal ? 'bold' : 'normal' }}>{rate}</span>
          }
        })),
      ],
    },
    // 动态来源电转门率列组
    {
      title: <span style={{ background: '#fff7e6', padding: '2px 6px' }}>电话转上门率</span>,
      children: [
        ...dynamicSourceTypes.map(type => ({
          title: `${type}电转门`,
          key: `${type}_电转门率`,
          width: 80,
          align: 'center' as const,
          render: (_: any, row: ConsultantYearlyRow) => {
            const val = row.来源电转门率?.[type] ?? '-'
            return <span style={{ color: '#1890ff', fontWeight: row.isTotal || row.isCampusTotal ? 'bold' : 'normal' }}>{val}</span>
          }
        })),
        // 动态添加重要来源电转门率
        ...[...重要媒体来源列表, ...重要细分媒体列表].map(source => ({
          title: `⭐${source.name}电转门`,
          key: `important_${source.name}_rate_电转门率`,
          width: 95,
          align: 'center' as const,
          render: (_: any, row: ConsultantYearlyRow) => {
            const stats = row.importantSources?.[source.name]
            if (!stats || stats.咨询量 === 0) return '-'
            const rate = (stats.上门量 / stats.咨询量 * 100).toFixed(2) + '%'
            return <span style={{ color: '#1890ff', fontWeight: row.isTotal || row.isCampusTotal ? 'bold' : 'normal' }}>{rate}</span>
          }
        })),
      ],
    },
  ], [sourceTypeColumns, importantSourceColumns, selectedCampus, dynamicSourceTypes, 重要媒体来源列表, 重要细分媒体列表])

  const handleRefresh = useCallback(() => {
    loadConsultants()
    loadData()
  }, [loadConsultants, loadData])

  return (
    <NoCopyContainer warningMessage="咨询部门数据禁止复制">
      <Card>
        {/* 标题和筛选 */}
        <div style={{ marginBottom: 16, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <Title level={4} style={{ margin: 0, color: '#52c41a' }}>
            清美教育集团{selectedYear}年度招生数据核心数据看板（咨询师年度）
          </Title>
          <Space>
            <Select
              style={{ width: 150 }}
              placeholder="选择校区"
              value={selectedCampus || ''}
              onChange={(val) => handleCampusChange(val || undefined)}
              options={campusOptions}
              allowClear
              onClear={() => handleCampusChange(undefined)}
            />
            <DatePicker
              picker="year"
              value={dayjs().year(selectedYear)}
              onChange={(date) => date && setSelectedYear(date.year())}
              allowClear={false}
            />
            <Button icon={<ReloadOutlined />} onClick={handleRefresh}>刷新</Button>
          </Space>
        </div>

        {/* 公式说明 */}
        <Alert
          type="info"
          showIcon
          style={{ marginBottom: 16 }}
          message={
            <Space split="|">
              <span><strong>总转化率</strong> = 报名数 / 咨询量</span>
              <span><strong>电转门率</strong> = 上门量 / 咨询量</span>
              <span><strong>上门转化率(当面转化率)</strong> = 报名数 / 上门量</span>
            </Space>
          }
        />

        {/* 咨询师来源说明 */}
        <Alert
          type="success"
          showIcon
          style={{ marginBottom: 16 }}
          message={
            <span>
              咨询师列表动态获取自 <strong>public.users</strong> 表（部门=咨询部），
              当前共 <strong>{consultantsData.reduce((sum, c) => sum + c.consultants.length, 0)}</strong> 名咨询师，
              分布在 <strong>{consultantsData.length}</strong> 个校区
            </span>
          }
        />

        {/* 数据表格 */}
        <Spin spinning={loading || configLoading || consultantsLoading}>
          <Table
            columns={columns}
            dataSource={consultantYearlyData}
            rowKey="key"
            size="small"
            pagination={false}
            bordered
            scroll={{ x: 1400 }}
            rowClassName={(record) => {
              if (record.isTotal) return 'total-row'
              if (record.isCampusTotal) return 'campus-total-row'
              return ''
            }}
          />
        </Spin>

        <style>{`
          .total-row {
            background-color: #fffbe6 !important;
          }
          .total-row:hover > td {
            background-color: #fff1b8 !important;
          }
          .campus-total-row {
            background-color: #e6f7ff !important;
          }
          .campus-total-row:hover > td {
            background-color: #bae7ff !important;
          }
        `}</style>
      </Card>
    </NoCopyContainer>
  )
}

export default ConsultantYearlyBoard
