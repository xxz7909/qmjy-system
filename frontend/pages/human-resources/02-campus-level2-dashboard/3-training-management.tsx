//培训管理

import React, { useCallback, useEffect, useMemo, useState } from 'react'
import { Card, Table, Typography, InputNumber, DatePicker, Space, Input } from 'antd'
import type { ColumnsType } from 'antd/es/table'
import dayjs from 'dayjs'

const { Title, Text } = Typography

// 培训管理（校区二级看板）
// 表头：部门、培训场次、培训人次、平均培训时长、平均分、培训合格人次、合格名单、不合格人次、不合格名单、培训合格率、第一名人员、倒数第一名人员、培训满意度平均分、培训投入总费用、人均成本

type Dept = '咨询' | '渠道' | '学术' | '教质'

interface RowData {
  key: string
  month: number
  dept: Dept | '合计/平均'
  sessions: number // 培训场次
  trainees: number // 培训人次
  avgDuration: number // 平均培训时长（小时）
  avgScore: number // 平均分
  passCount: number // 培训合格人次
  passList: string // 合格名单
  failCount: number // 不合格人次
  failList: string // 不合格名单
  trainingPassRate?: number // 培训合格率
  firstPlaceNames: string // 第一名人员
  lastPlaceNames: string // 倒数第一名人员
  satisfactionAvg: number // 培训满意度平均分
  totalCost: number // 培训投入总费用
  costPerCapita?: number // 人均成本 = 总费用/培训人次
}

type EditableNumField =
  | 'sessions'
  | 'trainees'
  | 'avgDuration'
  | 'avgScore'
  | 'passCount'
  | 'failCount'
  | 'satisfactionAvg'
  | 'totalCost'

type EditableTextField = 'passList' | 'failList' | 'firstPlaceNames' | 'lastPlaceNames'

const departments: Dept[] = ['咨询', '渠道', '学术', '教质']

function rate(n: number, d: number): number | undefined {
  if (!d) return undefined
  return Number(((n / d) * 100).toFixed(2))
}

function avg(nums: number[]): number {
  if (!nums.length) return 0
  return Number((nums.reduce((a, b) => a + b, 0) / nums.length).toFixed(2))
}

function recalcRow(r: RowData): RowData {
  const trainingPassRate = rate(r.passCount, r.trainees)
  const costPerCapita = r.trainees ? Number((r.totalCost / r.trainees).toFixed(2)) : undefined
  return { ...r, trainingPassRate, costPerCapita }
}

function buildMonthRows(year: number, month: number): RowData[] {
  const base = departments.map<RowData>((d, i) =>
    recalcRow({
      key: `${year}-${month}-${i}`,
      month,
      dept: d,
      sessions: 0,
      trainees: 0,
      avgDuration: 0,
      avgScore: 0,
      passCount: 0,
      passList: '',
      failCount: 0,
      failList: '',
      firstPlaceNames: '',
      lastPlaceNames: '',
      satisfactionAvg: 0,
      totalCost: 0,
    }),
  )
  const total = calcMonthTotal(base, month, `${year}-${month}-total`)
  return [...base, total]
}

function calcMonthTotal(rows: RowData[], month: number, key?: string): RowData {
  const depts = rows.filter((r) => r.dept !== '合计/平均' && r.month === month)
  const sumSessions = depts.reduce((s, r) => s + r.sessions, 0)
  const sumTrainees = depts.reduce((s, r) => s + r.trainees, 0)
  const sumPass = depts.reduce((s, r) => s + r.passCount, 0)
  const sumFail = depts.reduce((s, r) => s + r.failCount, 0)
  const sumCost = depts.reduce((s, r) => s + r.totalCost, 0)
  const join = (arr: string[]) => arr.filter(Boolean).join('；')
  const t: RowData = {
    key: key ?? `${month}-total`,
    month,
    dept: '合计/平均',
    sessions: sumSessions,
    trainees: sumTrainees,
    avgDuration: avg(depts.map((r) => r.avgDuration)),
    avgScore: avg(depts.map((r) => r.avgScore)),
    passCount: sumPass,
    passList: join(depts.map((r) => r.passList)),
    failCount: sumFail,
    failList: join(depts.map((r) => r.failList)),
    firstPlaceNames: join(depts.map((r) => r.firstPlaceNames)),
    lastPlaceNames: join(depts.map((r) => r.lastPlaceNames)),
    satisfactionAvg: avg(depts.map((r) => r.satisfactionAvg)),
    totalCost: sumCost,
  }
  return recalcRow(t)
}

const TrainingManagementPage: React.FC = () => {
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

  const onNumChange = useCallback((key: string, field: EditableNumField, value: number | null) => {
    const v = Math.max(Number(value ?? 0), 0)
    setData((prev) => {
      const next = [...prev]
      const idx = next.findIndex((r) => r.key === key)
      if (idx === -1) return prev
      const row = { ...next[idx], [field]: v }
      if (row.dept === '合计/平均') return prev
      next[idx] = recalcRow(row)
      const month = row.month
      const totalIdx = (month - 1) * (departments.length + 1) + departments.length
      next[totalIdx] = calcMonthTotal(next, month)
      return next
    })
  }, [])

  const onTextChange = useCallback((key: string, field: EditableTextField, value: string) => {
    setData((prev) => {
      const next = [...prev]
      const idx = next.findIndex((r) => r.key === key)
      if (idx === -1) return prev
      const row = { ...next[idx], [field]: value }
      if (row.dept === '合计/平均') return prev
      next[idx] = row
      const month = row.month
      const totalIdx = (month - 1) * (departments.length + 1) + departments.length
      next[totalIdx] = calcMonthTotal(next, month)
      return next
    })
  }, [])

  const numInput = (value: number, record: RowData, field: EditableNumField, step?: number) => (
    <InputNumber
      min={0}
      step={step ?? 1}
      value={value}
      onChange={(v) => onNumChange(record.key, field, typeof v === 'number' ? v : Number(v))}
      style={{ width: '100%' }}
    />
  )

  const textInput = (value: string, record: RowData, field: EditableTextField) => (
    <Input value={value} onChange={(e) => onTextChange(record.key, field, e.target.value)} />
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
      title: '部门',
      dataIndex: 'dept',
      width: 100,
      align: 'center',
      render: (v) => <Text type={v === '合计/平均' ? 'secondary' : undefined}>{v}</Text>,
    },
    { title: '培训场次', dataIndex: 'sessions', width: 100, align: 'center', render: (v, r) => (r.dept === '合计/平均' ? v : numInput(v, r, 'sessions')) },
    { title: '培训人次', dataIndex: 'trainees', width: 100, align: 'center', render: (v, r) => (r.dept === '合计/平均' ? v : numInput(v, r, 'trainees')) },
    { title: '平均培训时长', dataIndex: 'avgDuration', width: 120, align: 'center', render: (v, r) => (r.dept === '合计/平均' ? v : numInput(v, r, 'avgDuration', 0.5)) },
    { title: '平均分', dataIndex: 'avgScore', width: 100, align: 'center', render: (v, r) => (r.dept === '合计/平均' ? v : numInput(v, r, 'avgScore', 0.1)) },
    { title: '培训合格人次', dataIndex: 'passCount', width: 120, align: 'center', render: (v, r) => (r.dept === '合计/平均' ? v : numInput(v, r, 'passCount')) },
    { title: '合格名单', dataIndex: 'passList', width: 160, align: 'center', render: (v, r) => (r.dept === '合计/平均' ? v : textInput(v, r, 'passList')) },
    { title: '不合格人次', dataIndex: 'failCount', width: 120, align: 'center', render: (v, r) => (r.dept === '合计/平均' ? v : numInput(v, r, 'failCount')) },
    { title: '不合格名单', dataIndex: 'failList', width: 160, align: 'center', render: (v, r) => (r.dept === '合计/平均' ? v : textInput(v, r, 'failList')) },
    { title: '培训合格率', dataIndex: 'trainingPassRate', width: 110, align: 'center', render: (v?: number) => (v === undefined ? '-' : `${v}%`) },
    { title: '第一名人员', dataIndex: 'firstPlaceNames', width: 160, align: 'center', render: (v, r) => (r.dept === '合计/平均' ? v : textInput(v, r, 'firstPlaceNames')) },
    { title: '倒数第一名人员', dataIndex: 'lastPlaceNames', width: 180, align: 'center', render: (v, r) => (r.dept === '合计/平均' ? v : textInput(v, r, 'lastPlaceNames')) },
    { title: '培训满意度平均分', dataIndex: 'satisfactionAvg', width: 150, align: 'center', render: (v, r) => (r.dept === '合计/平均' ? v : numInput(v, r, 'satisfactionAvg', 0.1)) },
    { title: '培训投入总费用', dataIndex: 'totalCost', width: 140, align: 'center', render: (v, r) => (r.dept === '合计/平均' ? v : numInput(v, r, 'totalCost', 100)) },
    { title: '人均成本', dataIndex: 'costPerCapita', width: 110, align: 'center', render: (v?: number) => (v === undefined ? '-' : v) },
  ]

  return (
    <Card className="training-management">
      <Space style={{ marginBottom: 12, display: 'flex', justifyContent: 'space-between' }}>
        <Title level={4} style={{ margin: 0 }}>
          人资部年度核心数据看板-培训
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
        .training-management .summary-row td { background: #fafafa !important; font-weight: 500; }
        .training-management .ant-input-number-input { text-align: center; }
        .training-management .ant-input { text-align: center; }
      `}</style>
    </Card>
  )
}

export default TrainingManagementPage
