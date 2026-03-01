//薪酬及福利

import React, { useCallback, useEffect, useMemo, useState } from 'react'
import { Card, Table, Typography, InputNumber, DatePicker, Space } from 'antd'
import type { ColumnsType } from 'antd/es/table'
import dayjs from 'dayjs'

const { Title, Text } = Typography

// 薪酬及福利（校区二级看板）
// 表头：月份、校区、年度薪酬总额、人均年度薪酬、干部平均薪酬、干部薪酬占比、核心平均薪酬、核心薪酬占比、年度福利总额、人均年度福利总额、月度激励总额、临时奖励总额

// 部门（与其他页面保持一致：咨询/渠道/学术/教质）
type Dept = '咨询' | '渠道' | '学术' | '教质'

interface RowData {
  key: string
  month: number
  dept: Dept | '合计/平均'
  // 统计字段
  salaryTotal: number // 年度薪酬总额
  salaryAvg: number // 人均年度薪酬
  cadreAvg: number // 干部平均薪酬
  cadreShare?: number // 干部薪酬占比（%）
  coreAvg: number // 核心平均薪酬
  coreShare?: number // 核心薪酬占比（%）
  welfareTotal: number // 年度福利总额
  welfareAvg: number // 人均年度福利总额
  monthlyIncentiveTotal: number // 月度激励总额
  tempRewardTotal: number // 临时奖励总额
}

type EditableField =
  | 'salaryTotal'
  | 'salaryAvg'
  | 'cadreAvg'
  | 'cadreShare'
  | 'coreAvg'
  | 'coreShare'
  | 'welfareTotal'
  | 'welfareAvg'
  | 'monthlyIncentiveTotal'
  | 'tempRewardTotal'

const departments: Dept[] = ['咨询', '渠道', '学术', '教质']

// 生成某年某月的部门行 + 合计/平均行
function buildMonthRows(year: number, month: number): RowData[] {
  const base = departments.map<RowData>((d, i) => ({
    key: `${year}-${month}-${i}`,
    month,
    dept: d,
    salaryTotal: 0,
    salaryAvg: 0,
    cadreAvg: 0,
    cadreShare: undefined,
    coreAvg: 0,
    coreShare: undefined,
    welfareTotal: 0,
    welfareAvg: 0,
    monthlyIncentiveTotal: 0,
    tempRewardTotal: 0,
  }))

  const total = calcMonthSummary(base, month, `${year}-${month}-total`)
  return [...base, total]
}

function average(nums: number[]): number {
  if (!nums.length) return 0
  const sum = nums.reduce((a, b) => a + b, 0)
  return Number((sum / nums.length).toFixed(2))
}

function avgDefined(nums: Array<number | undefined>): number | undefined {
  const valid = nums.filter((n): n is number => typeof n === 'number')
  if (!valid.length) return undefined
  return Number((valid.reduce((a, b) => a + b, 0) / valid.length).toFixed(2))
}

function calcMonthSummary(rows: RowData[], month: number, key?: string): RowData {
  const depts = rows.filter((r) => r.dept !== '合计/平均' && r.month === month)
  const total: RowData = {
    key: key ?? `${month}-total`,
    month,
    dept: '合计/平均',
    salaryTotal: depts.reduce((s, r) => s + r.salaryTotal, 0),
    salaryAvg: average(depts.map((r) => r.salaryAvg)),
    cadreAvg: average(depts.map((r) => r.cadreAvg)),
    cadreShare: avgDefined(depts.map((r) => r.cadreShare)),
    coreAvg: average(depts.map((r) => r.coreAvg)),
    coreShare: avgDefined(depts.map((r) => r.coreShare)),
    welfareTotal: depts.reduce((s, r) => s + r.welfareTotal, 0),
    welfareAvg: average(depts.map((r) => r.welfareAvg)),
    monthlyIncentiveTotal: depts.reduce((s, r) => s + r.monthlyIncentiveTotal, 0),
    tempRewardTotal: depts.reduce((s, r) => s + r.tempRewardTotal, 0),
  }
  return total
}

const CompensationBenefitsPage: React.FC = () => {
  const [year, setYear] = useState<number>(dayjs().year())

  const generate = useCallback((yr: number) => {
    const rows: RowData[] = []
    for (let m = 1; m <= 12; m += 1) rows.push(...buildMonthRows(yr, m))
    return rows
  }, [])

  const [data, setData] = useState<RowData[]>(() => generate(year))

  useEffect(() => {
    setData(generate(year))
  }, [year, generate])

  const onChange = useCallback((key: string, field: EditableField, value: number | null) => {
    const v = Math.max(Number(value ?? 0), 0)
    setData((prev) => {
      const next = [...prev]
      const idx = next.findIndex((r) => r.key === key)
      if (idx === -1) return prev
      const row = { ...next[idx], [field]: v }
      if (row.dept === '合计/平均') return prev
      next[idx] = row
      const month = row.month
      const totalIdx = (month - 1) * (departments.length + 1) + departments.length
      next[totalIdx] = calcMonthSummary(next, month)
      return next
    })
  }, [])

  const percentInput = (
    value: number | undefined,
    record: RowData,
    field: Extract<EditableField, 'cadreShare' | 'coreShare'>,
  ) => (
    <InputNumber
      min={0}
      max={100}
      value={value ?? null}
      formatter={(v) => (v === undefined || v === null ? '' : `${v}%`)}
      parser={(v) => Number((v || '').replace(/%/g, ''))}
      onChange={(v) => onChange(record.key, field, typeof v === 'number' ? v : Number(v))}
      style={{ width: '100%' }}
    />
  )

  const numInput = (value: number, record: RowData, field: EditableField) => (
    <InputNumber
      min={0}
      value={value}
      onChange={(v) => onChange(record.key, field, typeof v === 'number' ? v : Number(v))}
      style={{ width: '100%' }}
    />
  )

  const columns: ColumnsType<RowData> = [
    {
      title: '月份',
      dataIndex: 'month',
      width: 70,
      align: 'center',
      onCell: (record, index) => {
        const start = (record.month - 1) * (departments.length + 1)
        if (index === start) return { rowSpan: departments.length + 1 }
        return { rowSpan: 0 }
      },
    },
    {
      title: '校区', // 展示部门
      dataIndex: 'dept',
      width: 100,
      align: 'center',
      render: (v) => <Text type={v === '合计/平均' ? 'secondary' : undefined}>{v}</Text>,
    },
    {
      title: '年度薪酬总额',
      dataIndex: 'salaryTotal',
      width: 130,
      align: 'center',
      render: (value: number, record) => (record.dept === '合计/平均' ? value : numInput(value, record, 'salaryTotal')),
    },
    {
      title: '人均年度薪酬',
      dataIndex: 'salaryAvg',
      width: 130,
      align: 'center',
      render: (value: number, record) => (record.dept === '合计/平均' ? value : numInput(value, record, 'salaryAvg')),
    },
    {
      title: '干部平均薪酬',
      dataIndex: 'cadreAvg',
      width: 130,
      align: 'center',
      render: (value: number, record) => (record.dept === '合计/平均' ? value : numInput(value, record, 'cadreAvg')),
    },
    {
      title: '干部薪酬占比',
      dataIndex: 'cadreShare',
      width: 120,
      align: 'center',
      render: (value: number | undefined, record) =>
        record.dept === '合计/平均' ? (value === undefined ? '-' : `${value}%`) : percentInput(value as number, record, 'cadreShare'),
    },
    {
      title: '基层平均薪酬',
      dataIndex: 'coreAvg',
      width: 130,
      align: 'center',
      render: (value: number, record) => (record.dept === '合计/平均' ? value : numInput(value, record, 'coreAvg')),
    },
    {
      title: '基层薪酬占比',
      dataIndex: 'coreShare',
      width: 120,
      align: 'center',
      render: (value: number | undefined, record) =>
        record.dept === '合计/平均' ? (value === undefined ? '-' : `${value}%`) : percentInput(value as number, record, 'coreShare'),
    },
    {
      title: '年度福利总额',
      dataIndex: 'welfareTotal',
      width: 130,
      align: 'center',
      render: (value: number, record) => (record.dept === '合计/平均' ? value : numInput(value, record, 'welfareTotal')),
    },
    {
      title: '人均年度福利总额',
      dataIndex: 'welfareAvg',
      width: 150,
      align: 'center',
      render: (value: number, record) => (record.dept === '合计/平均' ? value : numInput(value, record, 'welfareAvg')),
    },
    {
      title: '月度激励总额',
      dataIndex: 'monthlyIncentiveTotal',
      width: 130,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? value : numInput(value, record, 'monthlyIncentiveTotal'),
    },
    {
      title: '临时奖励总额',
      dataIndex: 'tempRewardTotal',
      width: 130,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? value : numInput(value, record, 'tempRewardTotal'),
    },
  ]

  return (
    <Card className="compensation-benefits">
      <Space style={{ marginBottom: 12, display: 'flex', justifyContent: 'space-between' }}>
        <Title level={4} style={{ margin: 0 }}>
          人资部年度核心数据看板-薪酬及福利
        </Title>
        <Space>
          <Text>年份：</Text>
          <DatePicker
            picker="year"
            allowClear={false}
            disabledDate={(current) => current && current.year() > dayjs().year()}
            value={dayjs(String(year), 'YYYY')}
            onChange={(d) => d && setYear(d.year())}
          />
        </Space>
      </Space>
      <Table<RowData>
        bordered
        size="small"
        columns={columns}
        dataSource={data}
        pagination={false}
        rowClassName={(record) => (record.dept === '合计/平均' ? 'summary-row' : '')}
      />
      <style>{`
        .compensation-benefits .summary-row td { background: #fafafa !important; font-weight: 500; }
        .compensation-benefits .ant-input-number-input { text-align: center; }
      `}</style>
    </Card>
  )
}

export default CompensationBenefitsPage
