/**
 * 003校区各咨询师数据汇总新版
 * 
 * 功能：
 * 1. 按月份展示各咨询师的业务数据
 * 2. 分来源统计（SEM、新媒体、市场口碑、合作伙伴、口碑、渠道）
 * 3. 自动计算转化率
 * 4. 支持计划数据录入
 * 
 * 数据来源：
 * - 实际数据：自动从咨询量录入系统获取
 * - 计划数据：用户手动填写
 */
import React, { useState, useEffect, useCallback, useMemo } from 'react'
import {
  Card,
  Table,
  DatePicker,
  Select,
  Space,
  Typography,
  message,
  Spin,
  Button,
  Tabs,
  InputNumber,
  Tooltip,
} from 'antd'
import { ReloadOutlined } from '@ant-design/icons'
import type { ColumnsType } from 'antd/es/table'
import dayjs from 'dayjs'
import { useCampusStore } from '@/stores/campusStore'
import { NoCopyContainer } from '@/components/common'
import {
  getConsultantDataSummary,
  getMonthlySummary,
  getConsultantList,
  calcRate,
  formatMoney,
  groupByConsultant,
  aggregateYearlyData,
  type ConsultantMonthData,
  type ConsultantSourceStats,
  type CampusMonthlyResponse,
} from '@/services/consult/consultantDataSummary'
import {
  getConsultantPlanList,
  buildPlanMap,
  getPlanFromMap,
  type ConsultantMonthlyPlan,
} from '@/pages/consult/002-campus-yearly-monthly-media-source/003-consultant-data-summary/api'

const { Title, Text } = Typography

// 来源分类
const SOURCE_TYPES = ['SEM', '新媒体', '市场口碑', '合作伙伴', '口碑', '渠道'] as const
type SourceType = typeof SOURCE_TYPES[number]

// 表格行数据
interface TableRow {
  key: string
  序号: number | string
  月份: number | string
  咨询师: string
  // 所有媒体来源
  计划收入: number
  实际收入: number
  计划招生: number
  实际招生: number
  退费数: number
  上门总量: number
  咨询总量: number
  // 转化率
  收入完成率: string
  总转化率: string
  电转门率: string
  // 各来源数据
  SEM: ConsultantSourceStats
  新媒体: ConsultantSourceStats
  市场口碑: ConsultantSourceStats
  合作伙伴: ConsultantSourceStats
  口碑: ConsultantSourceStats
  渠道: ConsultantSourceStats
  // 网络汇总
  网络小计: ConsultantSourceStats
  // 标记
  isTotal?: boolean
  isYearlyTotal?: boolean
}

// 生成来源统计列
const generateSourceColumns = (sourceName: string): ColumnsType<TableRow> => {
  const sourceKey = sourceName as SourceType
  return [
    {
      title: '收入数',
      dataIndex: [sourceKey, '收入数'],
      key: `${sourceKey}_收入数`,
      width: 90,
      align: 'right',
      render: (_, record) => {
        const val = record[sourceKey]?.收入数 || 0
        return val > 0 ? formatMoney(val) : '-'
      },
    },
    {
      title: '招生数',
      dataIndex: [sourceKey, '招生总数'],
      key: `${sourceKey}_招生数`,
      width: 70,
      align: 'right',
      render: (_, record) => {
        const val = record[sourceKey]?.招生总数 || 0
        return val > 0 ? val : '-'
      },
    },
    {
      title: '上门量',
      dataIndex: [sourceKey, '上门量'],
      key: `${sourceKey}_上门量`,
      width: 70,
      align: 'right',
      render: (_, record) => {
        const val = record[sourceKey]?.上门量 || 0
        return val > 0 ? val : '-'
      },
    },
    {
      title: '咨询量',
      dataIndex: [sourceKey, '咨询量'],
      key: `${sourceKey}_咨询量`,
      width: 70,
      align: 'right',
      render: (_, record) => {
        const val = record[sourceKey]?.咨询量 || 0
        return val > 0 ? val : '-'
      },
    },
  ]
}

const ConsultantDataSummaryNew: React.FC = () => {
  const { currentCampus, getAllCampuses } = useCampusStore()
  const allCampuses = getAllCampuses()
  const defaultCampus = allCampuses[0]?.name ?? '盛邦校区'
  const activeCampus = currentCampus ?? defaultCampus

  // 状态
  const [loading, setLoading] = useState(false)
  const [selectedYear, setSelectedYear] = useState<number>(dayjs().year())
  const [selectedMonth, setSelectedMonth] = useState<number | null>(dayjs().month() + 1)
  const [activeTab, setActiveTab] = useState<string>('monthly')
  
  // 数据
  const [monthlyData, setMonthlyData] = useState<CampusMonthlyResponse | null>(null)
  const [consultantList, setConsultantList] = useState<string[]>([])
  
  // 计划数据 - 从数据库读取（只读）
  const [planDataMap, setPlanDataMap] = useState<Map<string, ConsultantMonthlyPlan>>(new Map())

  // 加载计划数据
  const loadPlanData = useCallback(async () => {
    try {
      console.log('[003页面] 开始加载计划数据...', { year: selectedYear, campus: activeCampus })
      const response = await getConsultantPlanList({
        year: selectedYear,
        campus: activeCampus,
      })
      console.log('[003页面] 计划数据API响应:', response)
      const plans = response.data.数据列表 || []
      console.log('[003页面] 计划数据列表:', plans)
      const planMap = buildPlanMap(plans)
      console.log('[003页面] 计划数据Map:', planMap)
      setPlanDataMap(planMap)
    } catch (error) {
      console.error('[003页面] 加载计划数据失败:', error)
    }
  }, [selectedYear, activeCampus])

  // 加载数据
  const loadData = useCallback(async () => {
    setLoading(true)
    try {
      // 获取月度汇总数据
      const data = await getMonthlySummary(selectedYear, activeCampus)
      setMonthlyData(data)
      
      // 获取咨询师列表
      const listResponse = await getConsultantList(activeCampus, selectedYear)
      setConsultantList(listResponse.咨询师列表)
      
      // 加载计划数据
      await loadPlanData()
    } catch (error) {
      console.error('加载数据失败:', error)
      message.error('加载数据失败')
    } finally {
      setLoading(false)
    }
  }, [selectedYear, activeCampus, loadPlanData])

  useEffect(() => {
    loadData()
  }, [loadData])

  // 计算网络小计
  const calcNetworkTotal = (row: ConsultantMonthData): ConsultantSourceStats => {
    const networkSources = ['SEM', '新媒体', '市场口碑', '合作伙伴'] as const
    const result = { 收入数: 0, 招生总数: 0, 上门量: 0, 咨询量: 0 }
    for (const source of networkSources) {
      const data = row[source]
      result.收入数 += data.收入数
      result.招生总数 += data.招生总数
      result.上门量 += data.上门量
      result.咨询量 += data.咨询量
    }
    return result
  }

  // 生成表格数据
  const tableData = useMemo(() => {
    if (!monthlyData) return []
    
    const rows: TableRow[] = []
    let globalIndex = 1
    
    // 筛选月份
    const monthsToShow = selectedMonth 
      ? monthlyData.月度汇总列表.filter(m => m.月份 === selectedMonth)
      : monthlyData.月度汇总列表
    
    for (const monthSummary of monthsToShow) {
      const { 月份, 咨询师数据, 月度合计 } = monthSummary
      
      // 各咨询师行
      for (const item of 咨询师数据) {
        // 从数据库获取计划数据
        const plan = getPlanFromMap(planDataMap, item.咨询师, 月份)
        console.log(`[003页面] 获取计划数据: ${item.咨询师}_${月份}`, plan)
        
        const planIncome = plan?.计划收入 ?? 0
        const planEnroll = plan?.计划招生 ?? 0
        console.log(`[003页面] 计划值: 收入=${planIncome}, 招生=${planEnroll}`)
        
        const networkTotal = calcNetworkTotal(item)
        
        rows.push({
          key: `${月份}_${item.咨询师}`,
          序号: globalIndex++,
          月份,
          咨询师: item.咨询师,
          计划收入: planIncome,
          实际收入: item.实际收入,
          计划招生: planEnroll,
          实际招生: item.实际招生,
          退费数: item.退费数,
          上门总量: item.上门总量,
          咨询总量: item.咨询总量,
          收入完成率: calcRate(item.实际收入, planIncome),
          总转化率: item.总转化率 ? `${item.总转化率}%` : '-',
          电转门率: item.电转门率 ? `${item.电转门率}%` : '-',
          SEM: item.SEM,
          新媒体: item.新媒体,
          市场口碑: item.市场口碑,
          合作伙伴: item.合作伙伴,
          口碑: item.口碑,
          渠道: item.渠道,
          网络小计: networkTotal,
        })
      }
      
      // 月度合计行 - 计划数据汇总
      let monthTotalPlanIncome = 0
      let monthTotalPlanEnroll = 0
      咨询师数据.forEach(item => {
        const plan = getPlanFromMap(planDataMap, item.咨询师, 月份)
        monthTotalPlanIncome += plan?.计划收入 ?? 0
        monthTotalPlanEnroll += plan?.计划招生 ?? 0
      })
      
      const totalNetworkTotal = calcNetworkTotal(月度合计)
      rows.push({
        key: `${月份}_total`,
        序号: '合计',
        月份,
        咨询师: '合计',
        计划收入: monthTotalPlanIncome,
        实际收入: 月度合计.实际收入,
        计划招生: monthTotalPlanEnroll,
        实际招生: 月度合计.实际招生,
        退费数: 月度合计.退费数,
        上门总量: 月度合计.上门总量,
        咨询总量: 月度合计.咨询总量,
        收入完成率: calcRate(月度合计.实际收入, monthTotalPlanIncome),
        总转化率: 月度合计.总转化率 ? `${月度合计.总转化率}%` : '-',
        电转门率: 月度合计.电转门率 ? `${月度合计.电转门率}%` : '-',
        SEM: 月度合计.SEM,
        新媒体: 月度合计.新媒体,
        市场口碑: 月度合计.市场口碑,
        合作伙伴: 月度合计.合作伙伴,
        口碑: 月度合计.口碑,
        渠道: 月度合计.渠道,
        网络小计: totalNetworkTotal,
        isTotal: true,
      })
    }
    
    return rows
  }, [monthlyData, selectedMonth, planDataMap])

  // 表格列定义
  const columns: ColumnsType<TableRow> = useMemo(() => [
    {
      title: '序号',
      dataIndex: '序号',
      key: '序号',
      width: 60,
      fixed: 'left',
      align: 'center',
    },
    {
      title: '月份',
      dataIndex: '月份',
      key: '月份',
      width: 60,
      fixed: 'left',
      align: 'center',
      render: (val, record) => record.isTotal ? '' : `${val}月`,
    },
    {
      title: '咨询师',
      dataIndex: '咨询师',
      key: '咨询师',
      width: 80,
      fixed: 'left',
    },
    {
      title: '所有媒体来源',
      children: [
        {
          title: '计划收入',
          dataIndex: '计划收入',
          key: '计划收入',
          width: 110,
          align: 'right',
          render: (val, record) => {
            const display = val > 0 ? formatMoney(val) : '-'
            return record.isTotal ? 
              <strong style={{ color: '#1890ff' }}>{display}</strong> : 
              <Tooltip title="计划数据来自数据库，只读显示">
                <span style={{ color: '#666' }}>{display}</span>
              </Tooltip>
          },
        },
        {
          title: '实际收入',
          dataIndex: '实际收入',
          key: '实际收入',
          width: 100,
          align: 'right',
          render: (val) => val > 0 ? formatMoney(val) : '-',
        },
        {
          title: '完成率',
          dataIndex: '收入完成率',
          key: '收入完成率',
          width: 80,
          align: 'right',
        },
        {
          title: '计划招生',
          dataIndex: '计划招生',
          key: '计划招生',
          width: 90,
          align: 'right',
          render: (val, record) => {
            const display = val > 0 ? val : '-'
            return record.isTotal ? 
              <strong style={{ color: '#1890ff' }}>{display}</strong> : 
              <Tooltip title="计划数据来自数据库，只读显示">
                <span style={{ color: '#666' }}>{display}</span>
              </Tooltip>
          },
        },
        {
          title: '实际招生',
          dataIndex: '实际招生',
          key: '实际招生',
          width: 80,
          align: 'right',
          render: (val) => val > 0 ? val : '-',
        },
        {
          title: '总转化率',
          dataIndex: '总转化率',
          key: '总转化率',
          width: 80,
          align: 'right',
        },
        {
          title: '退费数',
          dataIndex: '退费数',
          key: '退费数',
          width: 70,
          align: 'right',
          render: (val) => val > 0 ? val : '-',
        },
        {
          title: '上门量',
          dataIndex: '上门总量',
          key: '上门总量',
          width: 70,
          align: 'right',
          render: (val) => val > 0 ? val : '-',
        },
        {
          title: '电转门率',
          dataIndex: '电转门率',
          key: '电转门率',
          width: 80,
          align: 'right',
        },
        {
          title: '咨询量',
          dataIndex: '咨询总量',
          key: '咨询总量',
          width: 70,
          align: 'right',
          render: (val) => val > 0 ? val : '-',
        },
      ],
    },
    {
      title: 'SEM',
      children: generateSourceColumns('SEM'),
    },
    {
      title: '新媒体',
      children: generateSourceColumns('新媒体'),
    },
    {
      title: '市场口碑',
      children: generateSourceColumns('市场口碑'),
    },
    {
      title: '合作伙伴',
      children: generateSourceColumns('合作伙伴'),
    },
    {
      title: '口碑',
      children: generateSourceColumns('口碑'),
    },
    {
      title: '渠道',
      children: generateSourceColumns('渠道'),
    },
  ], [])

  return (
    <NoCopyContainer>
      <Card>
        <Space direction="vertical" style={{ width: '100%' }} size="middle">
          {/* 标题和筛选 */}
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <Title level={4} style={{ margin: 0 }}>
              {activeCampus} {selectedYear}年度招生数据核心数据看板
            </Title>
            <Space>
              <DatePicker
                picker="year"
                value={dayjs().year(selectedYear)}
                onChange={(date) => date && setSelectedYear(date.year())}
                allowClear={false}
              />
              <Select
                value={selectedMonth}
                onChange={setSelectedMonth}
                style={{ width: 100 }}
                allowClear
                placeholder="全部月份"
              >
                {Array.from({ length: 12 }, (_, i) => i + 1).map(m => (
                  <Select.Option key={m} value={m}>{m}月</Select.Option>
                ))}
              </Select>
              <Button 
                icon={<ReloadOutlined />} 
                onClick={loadData}
                loading={loading}
              >
                刷新
              </Button>
            </Space>
          </div>

          {/* 数据表格 */}
          <Spin spinning={loading}>
            <Table
              columns={columns}
              dataSource={tableData}
              bordered
              size="small"
              scroll={{ x: 2000 }}
              pagination={false}
              rowClassName={(record) => {
                if (record.isTotal) return 'ant-table-row-total'
                if (record.isYearlyTotal) return 'ant-table-row-yearly-total'
                return ''
              }}
            />
          </Spin>

          {/* 说明 */}
          <div style={{ color: '#666', fontSize: 12 }}>
            <p>说明：</p>
            <ul style={{ margin: 0, paddingLeft: 20 }}>
              <li>实际数据（实际收入、实际招生、上门量、咨询量等）自动从咨询量录入系统获取</li>
              <li>计划数据（计划收入、计划招生）从数据库 consult.咨询师月度计划数据 表读取（只读显示）</li>
              <li>转化率自动计算：总转化率=招生/咨询量，电转门率=上门量/咨询量</li>
            </ul>
          </div>
        </Space>
      </Card>

      <style>{`
        .ant-table-row-total {
          background-color: #fafafa;
          font-weight: 600;
        }
        .ant-table-row-total:hover > td {
          background-color: #f0f0f0 !important;
        }
        .ant-table-row-yearly-total {
          background-color: #e6f7ff;
          font-weight: 600;
        }
        .ant-table-row-yearly-total:hover > td {
          background-color: #d6f0ff !important;
        }
      `}</style>
    </NoCopyContainer>
  )
}

export default ConsultantDataSummaryNew
