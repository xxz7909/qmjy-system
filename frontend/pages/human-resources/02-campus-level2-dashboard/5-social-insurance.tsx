//社保

import React, { useCallback, useEffect, useMemo, useState } from 'react'
import { Card, Table, Typography, InputNumber, DatePicker, Space } from 'antd'
import type { ColumnsType } from 'antd/es/table'
import dayjs from 'dayjs'

const { Title, Text } = Typography

// 社保管理（校区二级看板）
// 表头：月份、校区、应参保人数、实际参保人数、参保率、缴纳总额、单位缴纳总额、个人缴纳总额、服务费

// 校区列展示部门：咨询、渠道、学术、教质

type Dept = '咨询' | '渠道' | '学术' | '教质'

interface RowData {
  key: string
  month: number
  dept: Dept | '合计/平均'
  shouldInsured: number // 应参保人数
  actualInsured: number // 实际参保人数
  insuredRate?: number // 参保率 = 实际 / 应参
  totalPaid: number // 缴纳总额 = 单位 + 个人 + 服务费（自动汇总）
  companyPaid: number // 单位缴纳总额
  personalPaid: number // 个人缴纳总额
  serviceFee: number // 服务费
}

type EditableField =
  | 'shouldInsured'
  | 'actualInsured'
  | 'companyPaid'
  | 'personalPaid'
  | 'serviceFee'

const departments: Dept[] = ['咨询', '渠道', '学术', '教质']

function rate(n: number, d: number): number | undefined {
  if (!d) return undefined
  return Number(((n / d) * 100).toFixed(2))
}

function recalcRow(r: RowData): RowData {
  const insuredRate = rate(r.actualInsured, r.shouldInsured)
  const totalPaid = Number((r.companyPaid + r.personalPaid + r.serviceFee).toFixed(2))
  return { ...r, insuredRate, totalPaid }
}

function buildMonthRows(year: number, month: number): RowData[] {
  const base = departments.map<RowData>((d, i) =>
    recalcRow({
      key: `${year}-${month}-${i}`,
      month,
      dept: d,
      shouldInsured: 0,
      actualInsured: 0,
      totalPaid: 0,
      companyPaid: 0,
      personalPaid: 0,
      serviceFee: 0,
    }),
  )
  const total = calcMonthTotal(base, month, `${year}-${month}-total`)
  return [...base, total]
}

function calcMonthTotal(rows: RowData[], month: number, key?: string): RowData {
  const depts = rows.filter((r) => r.dept !== '合计/平均' && r.month === month)
  const sumShould = depts.reduce((s, r) => s + r.shouldInsured, 0)
  const sumActual = depts.reduce((s, r) => s + r.actualInsured, 0)
  const sumCompany = depts.reduce((s, r) => s + r.companyPaid, 0)
  const sumPersonal = depts.reduce((s, r) => s + r.personalPaid, 0)
  const sumService = depts.reduce((s, r) => s + r.serviceFee, 0)
  const t: RowData = {
    key: key ?? `${month}-total`,
    month,
    dept: '合计/平均',
    shouldInsured: sumShould,
    actualInsured: sumActual,
    insuredRate: rate(sumActual, sumShould),
    companyPaid: Number(sumCompany.toFixed(2)),
    personalPaid: Number(sumPersonal.toFixed(2)),
    serviceFee: Number(sumService.toFixed(2)),
    totalPaid: Number((sumCompany + sumPersonal + sumService).toFixed(2)),
  }
  return t
}

const SocialInsurancePage: React.FC = () => {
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
      next[idx] = recalcRow(row)
      const month = row.month
      const totalIdx = (month - 1) * (departments.length + 1) + departments.length
      next[totalIdx] = calcMonthTotal(next, month)
      return next
    })
  }, [])

  const numInput = (value: number, record: RowData, field: EditableField, step?: number) => (
    <InputNumber
      min={0}
      step={step ?? 1}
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
      title: '应参保人数',
      dataIndex: 'shouldInsured',
      width: 120,
      align: 'center',
      render: (v, r) => (r.dept === '合计/平均' ? v : numInput(v, r, 'shouldInsured')),
    },
    {
      title: '实际参保人数',
      dataIndex: 'actualInsured',
      width: 120,
      align: 'center',
      render: (v, r) => (r.dept === '合计/平均' ? v : numInput(v, r, 'actualInsured')),
    },
    {
      title: '参保率',
      dataIndex: 'insuredRate',
      width: 90,
      align: 'center',
      render: (v?: number) => (v === undefined ? '-' : `${v}%`),
    },
    {
      title: '缴纳总额',
      dataIndex: 'totalPaid',
      width: 120,
      align: 'center',
      render: (v: number) => v,
    },
    {
      title: '单位缴纳总额',
      dataIndex: 'companyPaid',
      width: 140,
      align: 'center',
      render: (v, r) => (r.dept === '合计/平均' ? v : numInput(v, r, 'companyPaid', 100)),
    },
    {
      title: '个人缴纳总额',
      dataIndex: 'personalPaid',
      width: 140,
      align: 'center',
      render: (v, r) => (r.dept === '合计/平均' ? v : numInput(v, r, 'personalPaid', 100)),
    },
    {
      title: '服务费',
      dataIndex: 'serviceFee',
      width: 100,
      align: 'center',
      render: (v, r) => (r.dept === '合计/平均' ? v : numInput(v, r, 'serviceFee', 50)),
    },
  ]

  return (
    <Card className="social-security">
      <Space style={{ marginBottom: 12, display: 'flex', justifyContent: 'space-between' }}>
        <Title level={4} style={{ margin: 0 }}>
          人资部年度核心数据看板-社保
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
        .social-security .summary-row td { background: #fafafa !important; font-weight: 500; }
        .social-security .ant-input-number-input { text-align: center; }
      `}</style>
    </Card>
  )
}

export default SocialInsurancePage
