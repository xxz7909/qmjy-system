// 人力资源规划

import React, { useCallback, useEffect, useMemo, useState } from 'react'
import { Card, Table, Typography, InputNumber, Input, DatePicker, Space } from 'antd'
import type { ColumnsType } from 'antd/es/table'
import dayjs from 'dayjs'

const { Title, Text } = Typography

// 人力资源规划（校区二级看板）
// 表头顺序：月份、校区、现有人数、调岗人数、前端调岗人数、后端调岗人数、计划优化人数、实际优化人数、被优化人名单、前端优化人数、被优化人名单、后端优化人数、被优化人名单、离职人数、离职人员名单、离职率
// 第二列展示部门列表（咨询/渠道/学术/教质）

type Dept = '咨询' | '渠道' | '学术' | '教质'

interface RowData {
  key: string
  month: number
  dept: Dept | '合计/平均'
  currentCount: number // 现有人数
  transferCount: number // 调岗人数
  transferFront: number // 前端调岗人数
  transferBack: number // 后端调岗人数
  planOptimize: number // 计划优化人数
  actualOptimize: number // 实际优化人数
  optimizedList: string // 被优化人名单（总体）
  frontOptimizeCount: number // 前端优化人数
  frontOptimizedList: string // 前端被优化人名单
  backOptimizeCount: number // 后端优化人数
  backOptimizedList: string // 后端被优化人名单
  resignCount: number // 离职人数
  resignPeopleList: string // 离职人员名单
  resignRate?: number // 离职率 = 离职人数 / 现有人数
}

type EditableNumField =
  | 'currentCount'
  | 'transferCount'
  | 'transferFront'
  | 'transferBack'
  | 'planOptimize'
  | 'actualOptimize'
  | 'frontOptimizeCount'
  | 'backOptimizeCount'
  | 'resignCount'

type EditableTextField =
  | 'optimizedList'
  | 'frontOptimizedList'
  | 'backOptimizedList'
  | 'resignPeopleList'

const departments: Dept[] = ['咨询', '渠道', '学术', '教质']

function rate(numerator: number, denominator: number): number | undefined {
  if (!denominator) return undefined
  return Number(((numerator / denominator) * 100).toFixed(2))
}

function buildMonthRows(year: number, month: number): RowData[] {
  const base = departments.map<RowData>((d, i) => ({
    key: `${year}-${month}-${i}`,
    month,
    dept: d,
    currentCount: 0,
    transferCount: 0,
    transferFront: 0,
    transferBack: 0,
    planOptimize: 0,
    actualOptimize: 0,
    optimizedList: '',
    frontOptimizeCount: 0,
    frontOptimizedList: '',
    backOptimizeCount: 0,
    backOptimizedList: '',
    resignCount: 0,
    resignPeopleList: '',
    resignRate: undefined,
  }))

  const sum = base.reduce(
    (acc, r) => {
      acc.currentCount += r.currentCount
      acc.transferCount += r.transferCount
      acc.transferFront += r.transferFront
      acc.transferBack += r.transferBack
      acc.planOptimize += r.planOptimize
      acc.actualOptimize += r.actualOptimize
      acc.frontOptimizeCount += r.frontOptimizeCount
      acc.backOptimizeCount += r.backOptimizeCount
      acc.resignCount += r.resignCount
      // 名单类：合并字符串（初始为空）
      acc.optimizedList = acc.optimizedList
      acc.frontOptimizedList = acc.frontOptimizedList
      acc.backOptimizedList = acc.backOptimizedList
      acc.resignPeopleList = acc.resignPeopleList
      return acc
    },
    {
      currentCount: 0,
      transferCount: 0,
      transferFront: 0,
      transferBack: 0,
      planOptimize: 0,
      actualOptimize: 0,
      frontOptimizeCount: 0,
      backOptimizeCount: 0,
      resignCount: 0,
      optimizedList: '',
      frontOptimizedList: '',
      backOptimizedList: '',
      resignPeopleList: '',
    },
  )

  const total: RowData = {
    key: `${year}-${month}-total`,
    month,
    dept: '合计/平均',
    ...sum,
    resignRate: rate(sum.resignCount, sum.currentCount),
  }

  return [...base, total]
}

function recalcRow(r: RowData): RowData {
  return {
    ...r,
    resignRate: rate(r.resignCount, r.currentCount),
  }
}

function recalcMonthTotal(rows: RowData[], month: number): RowData {
  const start = (month - 1) * (departments.length + 1)
  const group = rows.slice(start, start + departments.length)
  const totalIndex = start + departments.length
  const existingKey = rows[totalIndex]?.key ?? `${month}-total`

  const agg = group.reduce(
    (acc, r) => {
      acc.currentCount += r.currentCount
      acc.transferCount += r.transferCount
      acc.transferFront += r.transferFront
      acc.transferBack += r.transferBack
      acc.planOptimize += r.planOptimize
      acc.actualOptimize += r.actualOptimize
      acc.frontOptimizeCount += r.frontOptimizeCount
      acc.backOptimizeCount += r.backOptimizeCount
      acc.resignCount += r.resignCount
      acc.optimizedList.push(r.optimizedList)
      acc.frontOptimizedList.push(r.frontOptimizedList)
      acc.backOptimizedList.push(r.backOptimizedList)
      acc.resignPeopleList.push(r.resignPeopleList)
      return acc
    },
    {
      currentCount: 0,
      transferCount: 0,
      transferFront: 0,
      transferBack: 0,
      planOptimize: 0,
      actualOptimize: 0,
      frontOptimizeCount: 0,
      backOptimizeCount: 0,
      resignCount: 0,
      optimizedList: [] as string[],
      frontOptimizedList: [] as string[],
      backOptimizedList: [] as string[],
      resignPeopleList: [] as string[],
    },
  )

  const join = (arr: string[]) => arr.filter(Boolean).join('；')

  const sum: RowData = {
    key: existingKey,
    month,
    dept: '合计/平均',
    currentCount: agg.currentCount,
    transferCount: agg.transferCount,
    transferFront: agg.transferFront,
    transferBack: agg.transferBack,
    planOptimize: agg.planOptimize,
    actualOptimize: agg.actualOptimize,
    optimizedList: join(agg.optimizedList),
    frontOptimizeCount: agg.frontOptimizeCount,
    frontOptimizedList: join(agg.frontOptimizedList),
    backOptimizeCount: agg.backOptimizeCount,
    backOptimizedList: join(agg.backOptimizedList),
    resignCount: agg.resignCount,
    resignPeopleList: join(agg.resignPeopleList),
    resignRate: rate(agg.resignCount, agg.currentCount),
  }

  return sum
}

const HRPlanningPage: React.FC = () => {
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

  const onNumChange = useCallback(
    (key: string, field: EditableNumField, value: number | null) => {
      const v = Math.max(Number(value ?? 0), 0)
      setData((prev) => {
        const next = [...prev]
        const idx = next.findIndex((r) => r.key === key)
        if (idx === -1) return prev
        const row = { ...next[idx], [field]: v }
        if (row.dept === '合计/平均') return prev
        next[idx] = recalcRow(row)
        const totalIdx = (row.month - 1) * (departments.length + 1) + departments.length
        next[totalIdx] = recalcMonthTotal(next, row.month)
        return next
      })
    },
    [],
  )

  const onTextChange = useCallback((key: string, field: EditableTextField, value: string) => {
    setData((prev) => {
      const next = [...prev]
      const idx = next.findIndex((r) => r.key === key)
      if (idx === -1) return prev
      const row = { ...next[idx], [field]: value }
      if (row.dept === '合计/平均') return prev
      next[idx] = row
      const totalIdx = (row.month - 1) * (departments.length + 1) + departments.length
      next[totalIdx] = recalcMonthTotal(next, row.month)
      return next
    })
  }, [])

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
      title: '校区', // 本列展示部门（咨询/渠道/学术/教质）
      dataIndex: 'dept',
      width: 100,
      align: 'center',
      render: (v) => <Text type={v === '合计/平均' ? 'secondary' : undefined}>{v}</Text>,
    },
    {
      title: '现有人数',
      dataIndex: 'currentCount',
      width: 100,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <InputNumber min={0} value={value} onChange={(v) => onNumChange(record.key, 'currentCount', v as number)} style={{ width: '100%' }} />
        ),
    },
    {
      title: '调岗人数',
      dataIndex: 'transferCount',
      width: 100,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <InputNumber min={0} value={value} onChange={(v) => onNumChange(record.key, 'transferCount', v as number)} style={{ width: '100%' }} />
        ),
    },
    {
      title: '前端调岗人数',
      dataIndex: 'transferFront',
      width: 120,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <InputNumber min={0} value={value} onChange={(v) => onNumChange(record.key, 'transferFront', v as number)} style={{ width: '100%' }} />
        ),
    },
    {
      title: '后端调岗人数',
      dataIndex: 'transferBack',
      width: 120,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <InputNumber min={0} value={value} onChange={(v) => onNumChange(record.key, 'transferBack', v as number)} style={{ width: '100%' }} />
        ),
    },
    {
      title: '计划优化人数',
      dataIndex: 'planOptimize',
      width: 110,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <InputNumber min={0} value={value} onChange={(v) => onNumChange(record.key, 'planOptimize', v as number)} style={{ width: '100%' }} />
        ),
    },
    {
      title: '实际优化人数',
      dataIndex: 'actualOptimize',
      width: 110,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <InputNumber min={0} value={value} onChange={(v) => onNumChange(record.key, 'actualOptimize', v as number)} style={{ width: '100%' }} />
        ),
    },
    {
      title: '被优化人名单',
      dataIndex: 'optimizedList',
      width: 180,
      align: 'center',
      render: (value: string, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <Input value={value} onChange={(e) => onTextChange(record.key, 'optimizedList', e.target.value)} />
        ),
    },
    {
      title: '前端优化人数',
      dataIndex: 'frontOptimizeCount',
      width: 120,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <InputNumber min={0} value={value} onChange={(v) => onNumChange(record.key, 'frontOptimizeCount', v as number)} style={{ width: '100%' }} />
        ),
    },
    {
      title: '被优化人名单',
      dataIndex: 'frontOptimizedList',
      width: 180,
      align: 'center',
      render: (value: string, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <Input value={value} onChange={(e) => onTextChange(record.key, 'frontOptimizedList', e.target.value)} />
        ),
    },
    {
      title: '后端优化人数',
      dataIndex: 'backOptimizeCount',
      width: 120,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <InputNumber min={0} value={value} onChange={(v) => onNumChange(record.key, 'backOptimizeCount', v as number)} style={{ width: '100%' }} />
        ),
    },
    {
      title: '被优化人名单',
      dataIndex: 'backOptimizedList',
      width: 180,
      align: 'center',
      render: (value: string, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <Input value={value} onChange={(e) => onTextChange(record.key, 'backOptimizedList', e.target.value)} />
        ),
    },
    {
      title: '离职人数',
      dataIndex: 'resignCount',
      width: 100,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <InputNumber min={0} value={value} onChange={(v) => onNumChange(record.key, 'resignCount', v as number)} style={{ width: '100%' }} />
        ),
    },
    {
      title: '离职人员名单',
      dataIndex: 'resignPeopleList',
      width: 180,
      align: 'center',
      render: (value: string, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <Input value={value} onChange={(e) => onTextChange(record.key, 'resignPeopleList', e.target.value)} />
        ),
    },
    {
      title: '离职率',
      dataIndex: 'resignRate',
      width: 90,
      align: 'center',
      render: (v?: number) => (v === undefined ? '-' : `${v}%`),
    },
  ]

  return (
    <Card className="hr-planning">
      <Space style={{ marginBottom: 12, display: 'flex', justifyContent: 'space-between' }}>
        <Title level={4} style={{ margin: 0 }}>
          人资部年度核心数据看板-人力资源规划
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
        .hr-planning .summary-row td { background: #fafafa !important; font-weight: 500; }
        .hr-planning .ant-input-number-input, .hr-planning .ant-input { text-align: center; }
      `}</style>
    </Card>
  )
}

export default HRPlanningPage
