/**
 * 清美教育集团年度招生数据核心数据看板（逐月+年度）
 * 
 * 按月份展示年度数据：
 * - 每行为一个月份（1月-12月 + 合计）
 * - 列包含：财务数据、各来源（SEM、新媒体、合作伙伴、口碑、渠道等）的咨询/上门/报名
 * - 转化率指标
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

const { Title, Text } = Typography
const { Option } = Select

// 来源统计数据
// 来源类型统计数据（每个一级来源都有这4个字段）
interface SourceStats {
  收入数: number
  招生总数: number
  上门量: number
  咨询量: number
}

// 月度数据行（动态来源类型）
interface MonthlyRow {
  key: string
  月份: string
  月份数字: number
  isTotal?: boolean
  // 所有媒体来源汇总字段
  计划收入: number
  实际收入: number
  计划招生: number
  实际招生: number
  退费数: number
  上门总量: number
  咨询总量: number
  // 动态来源数据
  来源数据: Record<string, SourceStats>
  // 重要来源数据（is_important=true的媒体来源和细分媒体）
  importantSources: Record<string, SourceStats>
  网络小计: SourceStats
  合计: SourceStats
  // 转化率
  电转门率: string
  总转化率: string
  当面转化率: string
  // 各来源转化率（动态）
  来源转化率: Record<string, { 电转门率: string; 总转化率: string }>
}

// 计算百分比
const calcRate = (numerator: number, denominator: number): string => {
  if (denominator === 0) return '-'
  return (numerator / denominator * 100).toFixed(2) + '%'
}

// 创建空来源统计
const createEmptySourceStats = (): SourceStats => ({
  收入数: 0,
  招生总数: 0,
  上门量: 0,
  咨询量: 0,
})

// 累加来源统计
const addSourceStats = (target: SourceStats, source: SourceStats) => {
  target.收入数 += source.收入数
  target.招生总数 += source.招生总数
  target.上门量 += source.上门量
  target.咨询量 += source.咨询量
}

const MonthlyYearlyBoard: React.FC = () => {
  const { currentCampus, getAllCampuses } = useCampusStore()
  const allCampuses = getAllCampuses()
  
  const { 
    loading: configLoading,
    fullConfigTree,
    重要媒体来源列表,
    重要细分媒体列表,
  } = useMediaSourceConfig()

  // 动态生成来源类型列表（按sort_order排序）- 完全从配置中心获取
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
        if (!types.includes(category.name)) {
          types.push(category.name)
        }
      }
    })
    return types
  }, [fullConfigTree])

  const [loading, setLoading] = useState(false)
  const [rawData, setRawData] = useState<ConsultationRecord[]>([])
  const [selectedYear, setSelectedYear] = useState<number>(dayjs().year())
  const [selectedCampus, setSelectedCampus] = useState<string | undefined>(currentCampus || undefined)

  // 加载全年数据
  const loadData = useCallback(async () => {
    setLoading(true)
    try {
      const params: ConsultationQueryParams = {
        ...(selectedCampus ? { campus: selectedCampus } : {}),
        start_date: `${selectedYear}-01-01`,
        end_date: `${selectedYear}-12-31`,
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
  }, [selectedYear, selectedCampus])

  useEffect(() => {
    loadData()
  }, [loadData])

  // 判断子来源类型 - 从配置树中动态查找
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

  // 创建空月度行（使用动态来源类型）
  const createEmptyRow = useCallback((key: string, 月份: string, 月份数字: number, isTotal = false): MonthlyRow => {
    const row: MonthlyRow = {
      key,
      月份,
      月份数字,
      isTotal,
      // 所有媒体来源汇总字段
      计划收入: 0,
      实际收入: 0,
      计划招生: 0,
      实际招生: 0,
      退费数: 0,
      上门总量: 0,
      咨询总量: 0,
      来源数据: {},
      importantSources: {},
      网络小计: createEmptySourceStats(),
      合计: createEmptySourceStats(),
      电转门率: '-',
      总转化率: '-',
      当面转化率: '-',
      来源转化率: {},
    }
    // 初始化动态来源数据
    dynamicSourceTypes.forEach(type => {
      row.来源数据[type] = createEmptySourceStats()
      row.来源转化率[type] = { 电转门率: '-', 总转化率: '-' }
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

  // 按月份汇总数据
  const monthlyData = useMemo((): MonthlyRow[] => {
    // 排除无效量和不算量
    const validData = rawData.filter(r => r.是否无效量 !== 1 && r.是否不算量 !== 1)
    
    // 初始化12个月 + 合计行
    const rows: MonthlyRow[] = []
    for (let m = 1; m <= 12; m++) {
      rows.push(createEmptyRow(`month_${m}`, `${m}月`, m))
    }
    const totalRow = createEmptyRow('total', '合计', 0, true)

    // 统计各月数据
    validData.forEach(record => {
      const month = record.登记日期 ? dayjs(record.登记日期).month() + 1 : 0
      if (month < 1 || month > 12) return

      const row = rows[month - 1]
      const subSource = getSubSourceType(record)
      
      // 根据子来源累加（使用动态来源数据，新4字段）
      if (!row.来源数据[subSource]) {
        row.来源数据[subSource] = createEmptySourceStats()
      }
      row.来源数据[subSource].咨询量++
      if (record.是否上门 === 1) row.来源数据[subSource].上门量++
      if (record.是否报名 === 1) row.来源数据[subSource].招生总数++
      // 收入数 = 缴费金额 + 订座金额（仅统计已报名且未退费的记录）
      const income = (record.是否报名 === 1 && record.是否退费 !== 1) 
        ? (record.缴费金额 || 0) + (record.订座金额 || 0) 
        : 0
      row.来源数据[subSource].收入数 += income

      // 重要来源统计（按媒体来源和细分媒体匹配）
      const 媒体来源 = record.媒体来源 || ''
      const 细分媒体 = (record as any).细分媒体 || ''
      
      // 匹配重要媒体来源
      if (媒体来源 && row.importantSources[媒体来源]) {
        row.importantSources[媒体来源].咨询量++
        row.importantSources[媒体来源].收入数 += income
        if (record.是否上门 === 1) row.importantSources[媒体来源].上门量++
        if (record.是否报名 === 1) row.importantSources[媒体来源].招生总数++
      }
      
      // 匹配重要细分媒体
      if (细分媒体 && row.importantSources[细分媒体]) {
        row.importantSources[细分媒体].咨询量++
        row.importantSources[细分媒体].收入数 += income
        if (record.是否上门 === 1) row.importantSources[细分媒体].上门量++
        if (record.是否报名 === 1) row.importantSources[细分媒体].招生总数++
      }

      // 网络小计
      if (record.量来源 === '网络') {
        row.网络小计.咨询量++
        if (record.是否上门 === 1) row.网络小计.上门量++
        if (record.是否报名 === 1) row.网络小计.招生总数++
        row.网络小计.收入数 += income
      }

      // 合计和汇总字段
      row.合计.咨询量++
      row.咨询总量++
      if (record.是否上门 === 1) {
        row.合计.上门量++
        row.上门总量++
      }
      if (record.是否报名 === 1) {
        row.合计.招生总数++
        row.实际招生++
      }
      row.合计.收入数 += income
    })

    // 计算各月转化率并累加到合计行
    rows.forEach(row => {
      // 总体转化率
      row.电转门率 = calcRate(row.合计.上门量, row.合计.咨询量)
      row.总转化率 = calcRate(row.合计.招生总数, row.合计.咨询量)
      row.当面转化率 = calcRate(row.合计.招生总数, row.合计.上门量)
      
      // 各来源转化率（动态）
      dynamicSourceTypes.forEach(type => {
        const stats = row.来源数据[type]
        if (stats) {
          row.来源转化率[type] = {
            电转门率: calcRate(stats.上门量, stats.咨询量),
            总转化率: calcRate(stats.招生总数, stats.咨询量),
          }
        }
      })

      // 累加到合计行
      addSourceStats(totalRow.网络小计, row.网络小计)
      addSourceStats(totalRow.合计, row.合计)
      dynamicSourceTypes.forEach(type => {
        if (row.来源数据[type]) {
          if (!totalRow.来源数据[type]) {
            totalRow.来源数据[type] = createEmptySourceStats()
          }
          addSourceStats(totalRow.来源数据[type], row.来源数据[type])
        }
      })
      // 重要来源累加到合计行
      const allImportantNames = [...重要媒体来源列表.map(s => s.name), ...重要细分媒体列表.map(d => d.name)]
      allImportantNames.forEach(name => {
        if (row.importantSources[name]) {
          if (!totalRow.importantSources[name]) {
            totalRow.importantSources[name] = createEmptySourceStats()
          }
          addSourceStats(totalRow.importantSources[name], row.importantSources[name])
        }
      })
      // 汇总字段累加
      totalRow.实际招生 += row.实际招生
      totalRow.上门总量 += row.上门总量
      totalRow.咨询总量 += row.咨询总量
    })

    // 计算合计行转化率
    totalRow.电转门率 = calcRate(totalRow.合计.上门量, totalRow.合计.咨询量)
    totalRow.总转化率 = calcRate(totalRow.合计.招生总数, totalRow.合计.咨询量)
    totalRow.当面转化率 = calcRate(totalRow.合计.招生总数, totalRow.合计.上门量)
    
    // 各来源转化率（动态）
    dynamicSourceTypes.forEach(type => {
      const stats = totalRow.来源数据[type]
      if (stats) {
        totalRow.来源转化率[type] = {
          电转门率: calcRate(stats.上门量, stats.咨询量),
          总转化率: calcRate(stats.招生总数, stats.咨询量),
        }
      }
    })

    rows.push(totalRow)
    return rows
  }, [rawData, createEmptyRow, getSubSourceType, dynamicSourceTypes, 重要媒体来源列表, 重要细分媒体列表])

  // 创建动态来源统计列（新4字段：收入数、招生总数、上门量、咨询量）
  const createSourceColumns = useCallback((title: string, key: string, bgColor?: string): any => ({
    title: <span style={{ background: bgColor, padding: '2px 6px', fontWeight: 'bold' }}>{title}</span>,
    children: [
      { 
        title: '收入数', 
        dataIndex: ['来源数据', key, '收入数'], 
        key: `${key}_收入数`, 
        width: 70, 
        align: 'right' as const,
        render: (_: any, row: MonthlyRow) => {
          const val = row.来源数据[key]?.收入数 ?? 0
          const display = val > 0 ? val.toLocaleString() : '-'
          return row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{display}</strong> : display
        }
      },
      { 
        title: '招生总数', 
        dataIndex: ['来源数据', key, '招生总数'], 
        key: `${key}_招生总数`, 
        width: 60, 
        align: 'center' as const,
        render: (_: any, row: MonthlyRow) => {
          const val = row.来源数据[key]?.招生总数 ?? 0
          return row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : val
        }
      },
      { 
        title: '上门量', 
        dataIndex: ['来源数据', key, '上门量'], 
        key: `${key}_上门量`, 
        width: 55, 
        align: 'center' as const,
        render: (_: any, row: MonthlyRow) => {
          const val = row.来源数据[key]?.上门量 ?? 0
          return row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : val
        }
      },
      { 
        title: '咨询量', 
        dataIndex: ['来源数据', key, '咨询量'], 
        key: `${key}_咨询量`, 
        width: 55, 
        align: 'center' as const,
        render: (_: any, row: MonthlyRow) => {
          const val = row.来源数据[key]?.咨询量 ?? 0
          return row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : val
        }
      },
    ],
  }), [])

  // 来源类型的背景色映射
  const sourceColors: Record<string, string> = useMemo(() => ({
    'SEM': '#ffffcc',
    '新媒体': '#ccffcc',
    '合作伙伴': '#ffcccc',
    '免费推广': '#e6ccff',
    '口碑': '#ffd699',
    '渠道': '#99d6ff',
    '校区新媒体': '#d9b3ff',
  }), [])

  // 动态生成来源类型列
  const dynamicSourceColumns = useMemo(() => {
    return dynamicSourceTypes.map((type, index) => {
      const bgColor = sourceColors[type] || `hsl(${(index * 40) % 360}, 70%, 85%)`
      return createSourceColumns(type, type, bgColor)
    })
  }, [dynamicSourceTypes, createSourceColumns, sourceColors])

  // 生成重要来源的动态列（标记⭐）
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
            render: (_: any, row: MonthlyRow) => {
              const v = row.importantSources?.[source.name]?.收入数 ?? 0
              const display = v > 0 ? v.toLocaleString() : '-'
              return row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{display}</strong> : display
            }
          },
          { 
            title: '招生数', 
            key: `important_${source.name}_招生总数`, 
            width: 60, 
            align: 'center' as const,
            render: (_: any, row: MonthlyRow) => {
              const v = row.importantSources?.[source.name]?.招生总数 ?? 0
              return row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v || '-'}</strong> : (v || '-')
            }
          },
          { 
            title: '上门量', 
            key: `important_${source.name}_上门量`, 
            width: 55, 
            align: 'center' as const,
            render: (_: any, row: MonthlyRow) => {
              const v = row.importantSources?.[source.name]?.上门量 ?? 0
              return row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v || '-'}</strong> : (v || '-')
            }
          },
          { 
            title: '咨询量', 
            key: `important_${source.name}_咨询量`, 
            width: 55, 
            align: 'center' as const,
            render: (_: any, row: MonthlyRow) => {
              const v = row.importantSources?.[source.name]?.咨询量 ?? 0
              return row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{v || '-'}</strong> : (v || '-')
            }
          },
          { 
            title: '转化率', 
            key: `important_${source.name}_转化率`, 
            width: 70, 
            align: 'center' as const,
            render: (_: any, row: MonthlyRow) => {
              const stats = row.importantSources?.[source.name]
              if (!stats || stats.咨询量 === 0) return '-'
              const rate = (stats.招生总数 / stats.咨询量 * 100).toFixed(2) + '%'
              return <span style={{ color: '#52c41a', fontWeight: row.isTotal ? 'bold' : 'normal' }}>{rate}</span>
            }
          },
          { 
            title: '电转门', 
            key: `important_${source.name}_电转门率`, 
            width: 70, 
            align: 'center' as const,
            render: (_: any, row: MonthlyRow) => {
              const stats = row.importantSources?.[source.name]
              if (!stats || stats.咨询量 === 0) return '-'
              const rate = (stats.上门量 / stats.咨询量 * 100).toFixed(2) + '%'
              return <span style={{ color: '#1890ff', fontWeight: row.isTotal ? 'bold' : 'normal' }}>{rate}</span>
            }
          },
        ],
      })
    })
    
    return cols
  }, [重要媒体来源列表, 重要细分媒体列表])

  // 创建网络小计和合计的固定列（新4字段）
  const createFixedSourceColumns = useCallback((title: string, dataKey: 'network' | 'total', bgColor: string): any => ({
    title: <span style={{ background: bgColor, padding: '2px 6px', fontWeight: 'bold' }}>{title}</span>,
    children: [
      { 
        title: '收入数', 
        key: `${dataKey}_收入数`, 
        width: 70, 
        align: 'right' as const,
        render: (_: any, row: MonthlyRow) => {
          const val = dataKey === 'network' ? row.网络小计.收入数 : row.合计.收入数
          const display = val > 0 ? val.toLocaleString() : '-'
          return row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{display}</strong> : display
        }
      },
      { 
        title: '招生总数', 
        key: `${dataKey}_招生总数`, 
        width: 60, 
        align: 'center' as const,
        render: (_: any, row: MonthlyRow) => {
          const val = dataKey === 'network' ? row.网络小计.招生总数 : row.合计.招生总数
          return row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : val
        }
      },
      { 
        title: '上门量', 
        key: `${dataKey}_上门量`, 
        width: 55, 
        align: 'center' as const,
        render: (_: any, row: MonthlyRow) => {
          const val = dataKey === 'network' ? row.网络小计.上门量 : row.合计.上门量
          return row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : val
        }
      },
      { 
        title: '咨询量', 
        key: `${dataKey}_咨询量`, 
        width: 55, 
        align: 'center' as const,
        render: (_: any, row: MonthlyRow) => {
          const val = dataKey === 'network' ? row.网络小计.咨询量 : row.合计.咨询量
          return row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : val
        }
      },
    ],
  }), [])

  // 表格列定义（动态生成）
  const columns: ColumnsType<MonthlyRow> = useMemo(() => [
    { 
      title: '月份', 
      dataIndex: '月份', 
      key: '月份', 
      width: 60, 
      fixed: 'left' as const,
      align: 'center' as const,
      render: (val, row) => row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : val
    },
    {
      title: '校区',
      dataIndex: 'campus',
      key: 'campus',
      width: 80,
      align: 'center' as const,
      render: () => selectedCampus || '全部校区'
    },
    // 所有媒体来源汇总
    {
      title: <span style={{ background: '#e6f7ff', padding: '2px 6px' }}>所有媒体来源</span>,
      children: [
        { 
          title: '计划收入', 
          dataIndex: '计划收入', 
          key: '计划收入', 
          width: 80, 
          align: 'right' as const,
          render: (val: number, row) => {
            const display = val > 0 ? val.toLocaleString() : '-'
            return row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{display}</strong> : display
          }
        },
        { 
          title: '实际收入', 
          dataIndex: '实际收入', 
          key: '实际收入', 
          width: 80, 
          align: 'right' as const,
          render: (val: number, row) => {
            const display = val > 0 ? val.toLocaleString() : '-'
            return row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{display}</strong> : display
          }
        },
        { 
          title: '计划招生', 
          dataIndex: '计划招生', 
          key: '计划招生', 
          width: 70, 
          align: 'center' as const,
          render: (val: number, row) => {
            const display = val > 0 ? val : '-'
            return row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{display}</strong> : display
          }
        },
        { 
          title: '实际招生', 
          dataIndex: '实际招生', 
          key: '实际招生', 
          width: 70, 
          align: 'center' as const,
          render: (val: number, row) => row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : val
        },
        { 
          title: '退费数', 
          dataIndex: '退费数', 
          key: '退费数', 
          width: 60, 
          align: 'center' as const,
          render: (val: number, row) => row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : val
        },
        { 
          title: '上门总量', 
          dataIndex: '上门总量', 
          key: '上门总量', 
          width: 70, 
          align: 'center' as const,
          render: (val: number, row) => row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : val
        },
        { 
          title: '咨询总量', 
          dataIndex: '咨询总量', 
          key: '咨询总量', 
          width: 70, 
          align: 'center' as const,
          render: (val: number, row) => row.isTotal ? <strong style={{ color: '#ff4d4f' }}>{val}</strong> : val
        },
      ],
    },
    // 动态来源类型列
    ...dynamicSourceColumns,
    // 重要来源列（带⭐标记）
    ...importantSourceColumns,
    // 网络小计和合计
    createFixedSourceColumns('网络小计', 'network', '#ffff99'),
    createFixedSourceColumns('合计', 'total', '#ffb3b3'),
    // 动态来源转化率列组
    {
      title: <span style={{ background: '#e6f7ff', padding: '2px 6px' }}>总转化率</span>,
      children: [
        ...dynamicSourceTypes.map(type => ({
          title: `${type}转化率`,
          key: `${type}_总转化率`,
          width: 80,
          align: 'center' as const,
          render: (_: any, row: MonthlyRow) => {
            const val = row.来源转化率[type]?.总转化率 ?? '-'
            return <span style={{ color: '#52c41a', fontWeight: row.isTotal ? 'bold' : 'normal' }}>{val}</span>
          }
        })),
        // 动态添加重要来源转化率
        ...[...重要媒体来源列表, ...重要细分媒体列表].map(source => ({
          title: `⭐${source.name}转化率`,
          key: `important_${source.name}_rate_总转化率`,
          width: 95,
          align: 'center' as const,
          render: (_: any, row: MonthlyRow) => {
            const stats = row.importantSources?.[source.name]
            if (!stats || stats.咨询量 === 0) return '-'
            const rate = (stats.招生总数 / stats.咨询量 * 100).toFixed(2) + '%'
            return <span style={{ color: '#52c41a', fontWeight: row.isTotal ? 'bold' : 'normal' }}>{rate}</span>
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
          render: (_: any, row: MonthlyRow) => {
            const val = row.来源转化率[type]?.电转门率 ?? '-'
            return <span style={{ color: '#1890ff', fontWeight: row.isTotal ? 'bold' : 'normal' }}>{val}</span>
          }
        })),
        // 动态添加重要来源电转门率
        ...[...重要媒体来源列表, ...重要细分媒体列表].map(source => ({
          title: `⭐${source.name}电转门`,
          key: `important_${source.name}_rate_电转门率`,
          width: 95,
          align: 'center' as const,
          render: (_: any, row: MonthlyRow) => {
            const stats = row.importantSources?.[source.name]
            if (!stats || stats.咨询量 === 0) return '-'
            const rate = (stats.上门量 / stats.咨询量 * 100).toFixed(2) + '%'
            return <span style={{ color: '#1890ff', fontWeight: row.isTotal ? 'bold' : 'normal' }}>{rate}</span>
          }
        })),
      ],
    },
    // 总体指标数据
    {
      title: '指标数据',
      children: [
        { 
          title: '总电转门率', 
          dataIndex: '电转门率', 
          key: '电转门率', 
          width: 80, 
          align: 'center' as const,
          render: (val: string, row) => (
            <span style={{ color: '#1890ff', fontWeight: row.isTotal ? 'bold' : 'normal' }}>{val}</span>
          )
        },
        { 
          title: '总转化率', 
          dataIndex: '总转化率', 
          key: '总转化率', 
          width: 80, 
          align: 'center' as const,
          render: (val: string, row) => (
            <span style={{ color: '#52c41a', fontWeight: row.isTotal ? 'bold' : 'normal' }}>{val}</span>
          )
        },
        { 
          title: '当面转化率', 
          dataIndex: '当面转化率', 
          key: '当面转化率', 
          width: 85, 
          align: 'center' as const,
          render: (val: string, row) => (
            <span style={{ color: '#fa8c16', fontWeight: row.isTotal ? 'bold' : 'normal' }}>{val}</span>
          )
        },
      ],
    },
  ], [selectedCampus, dynamicSourceColumns, importantSourceColumns, dynamicSourceTypes, createFixedSourceColumns, 重要媒体来源列表, 重要细分媒体列表])

  return (
    <NoCopyContainer warningMessage="咨询部门数据禁止复制">
      <Card>
        {/* 标题和筛选 */}
        <div style={{ marginBottom: 16, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <Title level={4} style={{ margin: 0, color: '#52c41a' }}>
            清美教育集团{selectedYear}年度招生数据核心数据看板（逐月+年度）
          </Title>
          <Space>
            <Text>校区:</Text>
            <Select
              value={selectedCampus}
              onChange={setSelectedCampus}
              style={{ width: 140 }}
              allowClear
              placeholder="全部校区"
            >
              {allCampuses.map(campus => (
                <Option key={campus.name} value={campus.name}>{campus.name}</Option>
              ))}
            </Select>
            <DatePicker
              picker="year"
              value={dayjs().year(selectedYear)}
              onChange={(date) => date && setSelectedYear(date.year())}
              allowClear={false}
            />
            <Button icon={<ReloadOutlined />} onClick={loadData}>刷新</Button>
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
              <span><strong>当面转化率</strong> = 报名数 / 上门量</span>
            </Space>
          }
        />

        {/* 数据表格 */}
        <Spin spinning={loading || configLoading}>
          <Table
            columns={columns}
            dataSource={monthlyData}
            rowKey="key"
            size="small"
            pagination={false}
            bordered
            scroll={{ x: 2000 }}
            rowClassName={(record) => record.isTotal ? 'total-row' : ''}
          />
        </Spin>

        <style>{`
          .total-row {
            background-color: #fffbe6 !important;
          }
          .total-row:hover > td {
            background-color: #fff1b8 !important;
          }
        `}</style>
      </Card>
    </NoCopyContainer>
  )
}

export default MonthlyYearlyBoard
