// 招聘及入职

import React, { useCallback, useEffect, useMemo, useState } from 'react'
import { Card, Table, Typography, InputNumber, DatePicker, Space } from 'antd'
import type { ColumnsType } from 'antd/es/table'
import dayjs from 'dayjs'

const { Title, Text } = Typography

// 招聘及入职（校区二级看板）
// 参照示例图片，按月份分组，部门为行，包含统计与占比列

type Dept = '咨询部' | '教务部' | '就业部' | '餐饮后勤'

interface RowData {
  key: string
  month: number
  dept: Dept | '合计/平均'
  quota: number // 编制职数
  current: number // 现有职数
  vacancy: number // 需招聘职数（缺岗）
  resumes: number // 简历数
  invited: number // 邀约人数
  interviewed: number // 面试人数
  visitRate?: number // 面试上门率 = 面试 / 邀约
  onboard: number // 入职人数
  completeRate?: number // 招聘完成率 = 入职 / 待招聘
  totalOnboardRate?: number // 总入职率 = 入职 / 编制
  retention: number // 新员工留存数
  retentionRate?: number // 新员工留存率 = 留存 / 入职
}

type EditableField =
  | 'quota'
  | 'current'
  | 'resumes'
  | 'invited'
  | 'interviewed'
  | 'vacancy'
  | 'onboard'
  | 'retention'

const departments: Dept[] = ['咨询部', '教务部', '就业部', '餐饮后勤']

function rate(numerator: number, denominator: number): number | undefined {
  if (!denominator) return undefined
  return Number(((numerator / denominator) * 100).toFixed(2))
}

function buildMonthRows(year: number, month: number, depts: Dept[]): RowData[] {
  // 在没有真实数据前，默认以 0 填充，便于结构展示
  const baseRows: RowData[] = depts.map((d, idx) => {
    const quota = 0
    const current = 0
    const vacancy = 0 // 需招聘职数手动录入
    const resumes = 0
    const invited = 0
    const interviewed = 0
    const onboard = 0
    const retention = 0

    return {
      key: `${year}-${month}-${idx}`,
      month,
      dept: d,
      quota,
      current,
      vacancy,
      resumes,
      invited,
      interviewed,
      visitRate: rate(interviewed, invited),
      onboard,
      completeRate: rate(onboard, vacancy),
      totalOnboardRate: rate(onboard, quota),
      retention,
      retentionRate: rate(retention, onboard),
    }
  })

  // 合计/平均行
  const sum = baseRows.reduce(
    (acc, r) => {
      acc.quota += r.quota
      acc.current += r.current
      acc.vacancy += r.vacancy
      acc.resumes += r.resumes
      acc.invited += r.invited
      acc.interviewed += r.interviewed
      acc.onboard += r.onboard
      acc.retention += r.retention
      return acc
    },
    {
      quota: 0,
      current: 0,
      vacancy: 0,
      resumes: 0,
      invited: 0,
      interviewed: 0,
      onboard: 0,
      retention: 0,
    },
  )

  const totalRow: RowData = {
    key: `${year}-${month}-total`,
    month,
    dept: '合计/平均',
    quota: sum.quota,
    current: sum.current,
    vacancy: sum.vacancy,
    resumes: sum.resumes,
    invited: sum.invited,
    interviewed: sum.interviewed,
    visitRate: rate(sum.interviewed, sum.invited),
    onboard: sum.onboard,
    completeRate: rate(sum.onboard, sum.vacancy),
    totalOnboardRate: rate(sum.onboard, sum.quota),
    retention: sum.retention,
    retentionRate: rate(sum.retention, sum.onboard),
  }

  return [...baseRows, totalRow]
}

function recalcRowDerived(r: RowData): RowData {
  return {
    ...r,
    visitRate: rate(r.interviewed, r.invited),
    completeRate: rate(r.onboard, r.vacancy),
    totalOnboardRate: rate(r.onboard, r.quota),
    retentionRate: rate(r.retention, r.onboard),
  }
}

function recalcMonthTotal(rows: RowData[], month: number): RowData {
  const start = (month - 1) * (departments.length + 1)
  const group = rows.slice(start, start + departments.length) // 不含合计
  const totalIndex = start + departments.length
  const existingKey = rows[totalIndex]?.key ?? `${month}-total`
  const sum = group.reduce(
    (acc, r) => {
      acc.quota += r.quota
      acc.current += r.current
      acc.vacancy += r.vacancy
      acc.resumes += r.resumes
      acc.invited += r.invited
      acc.interviewed += r.interviewed
      acc.onboard += r.onboard
      acc.retention += r.retention
      return acc
    },
    {
      quota: 0,
      current: 0,
      vacancy: 0,
      resumes: 0,
      invited: 0,
      interviewed: 0,
      onboard: 0,
      retention: 0,
    },
  )
  return {
    key: existingKey,
    month,
    dept: '合计/平均',
    quota: sum.quota,
    current: sum.current,
    vacancy: sum.vacancy,
    resumes: sum.resumes,
    invited: sum.invited,
    interviewed: sum.interviewed,
    visitRate: rate(sum.interviewed, sum.invited),
    onboard: sum.onboard,
    completeRate: rate(sum.onboard, sum.vacancy),
    totalOnboardRate: rate(sum.onboard, sum.quota),
    retention: sum.retention,
    retentionRate: rate(sum.retention, sum.onboard),
  }
}

const RecruitmentOnboardingPage: React.FC = () => {
  const [year, setYear] = useState<number>(dayjs().year())

  const generate = useCallback((yr: number) => {
    const rows: RowData[] = []
    for (let m = 1; m <= 12; m += 1) {
      rows.push(...buildMonthRows(yr, m, departments))
    }
    return rows
  }, [])

  const [data, setData] = useState<RowData[]>(() => generate(year))

  useEffect(() => {
    // 切换年份时重置为该年的空白数据
    setData(generate(year))
  }, [year, generate])

  const handleChange = useCallback((key: string, field: EditableField, value: number | null) => {
    const v = Math.max(Number(value ?? 0), 0)
    setData((prev) => {
      const next = [...prev]
      const idx = next.findIndex((r) => r.key === key)
      if (idx === -1) return prev
      const row = { ...next[idx], [field]: v }
      // 只允许编辑普通部门行
      if (row.dept === '合计/平均') return prev
      // 先重算本行
      next[idx] = recalcRowDerived(row)
      // 再重算该月合计行
      const month = row.month
      const totalIndex = (month - 1) * (departments.length + 1) + departments.length
      next[totalIndex] = recalcMonthTotal(next, month)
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
        const monthStartIndex = (record.month - 1) * (departments.length + 1)
        if (index === monthStartIndex) {
          return { rowSpan: departments.length + 1 }
        }
        return { rowSpan: 0 }
      },
    },
    {
      title: '部门',
      dataIndex: 'dept',
      width: 120,
      align: 'center',
      render: (v: RowData['dept']) => (
        <Text type={v === '合计/平均' ? 'secondary' : undefined}>{v}</Text>
      ),
    },
    {
      title: '编制职数',
      dataIndex: 'quota',
      width: 110,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <InputNumber
            min={0}
            value={value}
            onChange={(v) => handleChange(record.key, 'quota', typeof v === 'number' ? v : Number(v))}
            style={{ width: '100%' }}
          />
        ),
    },
    {
      title: '现有职数',
      dataIndex: 'current',
      width: 110,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <InputNumber
            min={0}
            value={value}
            onChange={(v) => handleChange(record.key, 'current', typeof v === 'number' ? v : Number(v))}
            style={{ width: '100%' }}
          />
        ),
    },
    {
      title: '需招聘职数',
      dataIndex: 'vacancy',
      width: 120,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <InputNumber
            min={0}
            value={value}
            onChange={(v) => handleChange(record.key, 'vacancy', typeof v === 'number' ? v : Number(v))}
            style={{ width: '100%' }}
          />
        ),
    },
    {
      title: '简历数',
      dataIndex: 'resumes',
      width: 90,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <InputNumber
            min={0}
            value={value}
            onChange={(v) => handleChange(record.key, 'resumes', typeof v === 'number' ? v : Number(v))}
            style={{ width: '100%' }}
          />
        ),
    },
    {
      title: '邀约人数',
      dataIndex: 'invited',
      width: 100,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <InputNumber
            min={0}
            value={value}
            onChange={(v) => handleChange(record.key, 'invited', typeof v === 'number' ? v : Number(v))}
            style={{ width: '100%' }}
          />
        ),
    },
    {
      title: '面试人数',
      dataIndex: 'interviewed',
      width: 100,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <InputNumber
            min={0}
            value={value}
            onChange={(v) =>
              handleChange(
                record.key,
                'interviewed',
                typeof v === 'number' ? v : Number(v),
              )
            }
            style={{ width: '100%' }}
          />
        ),
    },
    {
      title: '面试上门率',
      dataIndex: 'visitRate',
      width: 110,
      align: 'center',
      render: (v?: number) => (v === undefined ? '-' : `${v}%`),
    },
    {
      title: '入职人数',
      dataIndex: 'onboard',
      width: 100,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <InputNumber
            min={0}
            value={value}
            onChange={(v) => handleChange(record.key, 'onboard', typeof v === 'number' ? v : Number(v))}
            style={{ width: '100%' }}
          />
        ),
    },
    {
      title: '招聘完成率',
      dataIndex: 'completeRate',
      width: 110,
      align: 'center',
      render: (v?: number) => (v === undefined ? '-' : `${v}%`),
    },
    {
      title: '总入职率',
      dataIndex: 'totalOnboardRate',
      width: 100,
      align: 'center',
      render: (v?: number) => (v === undefined ? '-' : `${v}%`),
    },
    {
      title: '新员工留存数',
      dataIndex: 'retention',
      width: 120,
      align: 'center',
      render: (value: number, record) =>
        record.dept === '合计/平均' ? (
          value
        ) : (
          <InputNumber
            min={0}
            value={value}
            onChange={(v) => handleChange(record.key, 'retention', typeof v === 'number' ? v : Number(v))}
            style={{ width: '100%' }}
          />
        ),
    },
    {
      title: '新员工留存率',
      dataIndex: 'retentionRate',
      width: 120,
      align: 'center',
      render: (v?: number) => (v === undefined ? '-' : `${v}%`),
    },
  ]

  return (
    <Card className="recruit-onboard">
      <Space style={{ marginBottom: 12, display: 'flex', justifyContent: 'space-between' }}>
        <Title level={4} style={{ margin: 0 }}>
          人资部年度核心数据看板-招聘及入职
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
        // 为了上下部分完全展示，不设置垂直滚动，让页面随内容滚动
        // 如需横向滚动，可按需开启：scroll={{ x: 'max-content' }}
        rowClassName={(record) => (record.dept === '合计/平均' ? 'summary-row' : '')}
      />
      <style>{`
        .recruit-onboard .summary-row td {
          background: #fafafa !important;
          font-weight: 500;
        }
        /* 输入框内文字居中 */
        .recruit-onboard .ant-input-number-input {
          text-align: center;
        }
      `}</style>
    </Card>
  )
}

export default RecruitmentOnboardingPage
