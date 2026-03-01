import React from 'react'
import {
  Button,
  Card,
  Collapse,
  DatePicker,
  Descriptions,
  Drawer,
  Empty,
  Form,
  message,
  Select,
  Space,
  Table,
  Tag,
  Typography,
} from 'antd'
import type { ColumnsType } from 'antd/es/table'
import dayjs, { type Dayjs } from 'dayjs'

import { getAuditLog, listAuditLogs, type AuditLogEntry } from '@/services/auditLog'

import './index.css'

const { RangePicker } = DatePicker
const { Panel } = Collapse
const { Text } = Typography

type FilterValues = {
  timeRange?: [Dayjs, Dayjs]
  username?: string
  user_id?: number
  action?: string
  action_category?: string
  module?: string
  table_name?: string
  record_id?: string
  success?: 'all' | 'success' | 'fail'
}

const actionCategoryOptions = [
  { label: '全部', value: 'all' },
  { label: '认证', value: 'auth' },
  { label: '读取', value: 'read' },
  { label: '写入', value: 'write' },
  { label: '导出', value: 'export' },
  { label: '管理', value: 'admin' },
]

const successOptions = [
  { label: '全部', value: 'all' },
  { label: '成功', value: 'success' },
  { label: '失败', value: 'fail' },
]

const defaultRange: [Dayjs, Dayjs] = [dayjs().subtract(6, 'day'), dayjs()]
const selectFilterOption = (input: string, option?: { label?: string }) =>
  (option?.label || '').toLowerCase().includes(input.toLowerCase())

const LogsPage: React.FC = () => {
  const [form] = Form.useForm<FilterValues>()
  const [loading, setLoading] = React.useState(false)
  const [detailLoading, setDetailLoading] = React.useState(false)
  const [items, setItems] = React.useState<AuditLogEntry[]>([])
  const [total, setTotal] = React.useState(0)
  const [page, setPage] = React.useState(1)
  const [pageSize, setPageSize] = React.useState(20)
  const [filters, setFilters] = React.useState<FilterValues>({
    timeRange: defaultRange,
    success: 'all',
    action_category: 'all',
  })
  const [activeLog, setActiveLog] = React.useState<AuditLogEntry | null>(null)
  const [drawerOpen, setDrawerOpen] = React.useState(false)

  const filterOptions = React.useMemo(() => {
    const usernames = new Set<string>()
    const userIds = new Set<number>()
    const actions = new Set<string>()
    const modules = new Set<string>()
    const tableNames = new Set<string>()
    const recordIds = new Set<string>()

    items.forEach((item) => {
      if (item.username) {
        usernames.add(item.username)
      }
      if (typeof item.user_id === 'number') {
        userIds.add(item.user_id)
      }
      if (item.action) {
        actions.add(item.action)
      }
      if (item.module) {
        modules.add(item.module)
      }

      const summary = item.resource_summary as
        | { tables?: string[]; record_ids?: Array<string | number> }
        | undefined
      summary?.tables?.forEach((table) => {
        const name = table?.split('.').pop()
        if (name) {
          tableNames.add(name)
        }
      })
      summary?.record_ids?.forEach((recordId) => {
        if (recordId === null || recordId === undefined || recordId === '') return
        recordIds.add(String(recordId))
      })
    })

    return {
      usernames: Array.from(usernames).sort(),
      userIds: Array.from(userIds).sort((a, b) => a - b),
      actions: Array.from(actions).sort(),
      modules: Array.from(modules).sort(),
      tableNames: Array.from(tableNames).sort(),
      recordIds: Array.from(recordIds).sort(),
    }
  }, [items])

  const toOptions = React.useCallback(
    (values: Array<string | number>) =>
      values.map((value) => ({
        label: String(value),
        value,
      })),
    [],
  )

  const buildParams = React.useCallback(
    (values: FilterValues, nextPage = page, nextPageSize = pageSize) => {
      const params: Record<string, any> = {
        limit: nextPageSize,
        offset: (nextPage - 1) * nextPageSize,
        include_resources: false,
      }

      if (values.username?.trim()) {
        params.username = values.username.trim()
      }
      if (typeof values.user_id === 'number') {
        params.user_id = values.user_id
      }
      if (values.action?.trim()) {
        params.action = values.action.trim()
      }
      if (values.action_category && values.action_category !== 'all') {
        params.action_category = values.action_category
      }
      if (values.module?.trim()) {
        params.module = values.module.trim()
      }
      if (values.table_name?.trim()) {
        params.table_name = values.table_name.trim()
      }
      if (values.record_id?.trim()) {
        params.record_id = values.record_id.trim()
      }
      if (values.success === 'success') {
        params.success = true
      } else if (values.success === 'fail') {
        params.success = false
      }
      if (values.timeRange?.length === 2) {
        params.start_time = values.timeRange[0].startOf('day').toISOString()
        params.end_time = values.timeRange[1].endOf('day').toISOString()
      }

      return params
    },
    [page, pageSize],
  )

  const fetchLogs = React.useCallback(
    async (values: FilterValues, nextPage = page, nextPageSize = pageSize) => {
      setLoading(true)
      try {
        const params = buildParams(values, nextPage, nextPageSize)
        const res = await listAuditLogs(params)
        setItems(res.items || [])
        setTotal(res.total || 0)
      } catch (error: any) {
        message.error(error?.message || '日志加载失败')
      } finally {
        setLoading(false)
      }
    },
    [buildParams, page, pageSize],
  )

  React.useEffect(() => {
    form.setFieldsValue(filters)
    fetchLogs(filters, 1, pageSize)
  }, [])

  const handleSearch = async () => {
    const values = form.getFieldsValue(true)
    setFilters(values)
    setPage(1)
    await fetchLogs(values, 1, pageSize)
  }

  const handleReset = async () => {
    const nextValues: FilterValues = {
      timeRange: defaultRange,
      success: 'all',
      action_category: 'all',
    }
    form.resetFields()
    form.setFieldsValue(nextValues)
    setFilters(nextValues)
    setPage(1)
    await fetchLogs(nextValues, 1, pageSize)
  }

  const handlePageChange = async (nextPage: number, nextPageSize: number) => {
    setPage(nextPage)
    setPageSize(nextPageSize)
    await fetchLogs(filters, nextPage, nextPageSize)
  }

  const handleViewDetail = async (record: AuditLogEntry) => {
    setDrawerOpen(true)
    setDetailLoading(true)
    setActiveLog(null)
    try {
      const detail = await getAuditLog(record.id, true)
      setActiveLog(detail)
    } catch (error: any) {
      message.error(error?.message || '日志详情加载失败')
    } finally {
      setDetailLoading(false)
    }
  }

  const formatText = (value?: any) => {
    if (value === null || value === undefined || value === '') return '-'
    return String(value)
  }

  const renderJson = (value?: any) => {
    if (!value) return '-'
    try {
      return JSON.stringify(value, null, 2)
    } catch {
      return String(value)
    }
  }

  const columns: ColumnsType<AuditLogEntry> = [
    {
      title: '操作时间',
      dataIndex: 'ts',
      width: 180,
      render: (value: string) => (value ? dayjs(value).format('YYYY-MM-DD HH:mm:ss') : '-'),
    },
    {
      title: '操作人',
      dataIndex: 'username',
      width: 140,
      render: (_value, record) => record.real_name || record.username || record.user_id || '-',
    },
    {
      title: '动作',
      dataIndex: 'action_display',
      width: 200,
      render: (_value, record) => (
        <Space direction="vertical" size={4}>
          <Text strong>{record.action_display || record.action}</Text>
          {record.action_category ? (
            <Tag color="blue">{record.action_category}</Tag>
          ) : null}
        </Space>
      ),
    },
    {
      title: '操作对象',
      dataIndex: 'resource_summary',
      width: 240,
      render: (_value, record) => {
        const summary = record.resource_summary as { tables?: string[]; record_ids?: string[] } | undefined
        const tables = summary?.tables?.length
          ? summary.tables.join(', ')
          : record.resources?.map((r) => `${r.schema_name}.${r.table_name}`).join(', ')
        const recordIds = summary?.record_ids?.length ? summary.record_ids.join(', ') : ''
        return (
          <Space direction="vertical" size={2}>
            <Text>{tables || '-'}</Text>
            {recordIds ? <Text type="secondary">ID: {recordIds}</Text> : null}
          </Space>
        )
      },
    },
    {
      title: '结果',
      dataIndex: 'success',
      width: 120,
      render: (value: boolean, record) => (
        <Space size={6}>
          <Tag color={value ? 'green' : 'red'}>{value ? '成功' : '失败'}</Tag>
          {record.status_code ? <Text type="secondary">{record.status_code}</Text> : null}
        </Space>
      ),
    },
    {
      title: 'IP',
      dataIndex: 'ip',
      width: 140,
      render: (value) => formatText(value),
    },
    {
      title: '耗时',
      dataIndex: 'latency_ms',
      width: 100,
      render: (value) => (value ? `${value} ms` : '-'),
    },
    {
      title: '详情',
      key: 'detail',
      width: 100,
      fixed: 'right',
      render: (_value, record) => (
        <Button size="small" onClick={() => handleViewDetail(record)}>
          查看
        </Button>
      ),
    },
  ]

  return (
    <div className="logs-page">
      <div className="logs-header">
        <div>
          <div className="logs-title">历史操作记录</div>
          <Text type="secondary">支持按用户、时间、表名、动作等维度筛选日志</Text>
        </div>
        <div className="logs-actions">
          <Button onClick={handleReset}>恢复默认</Button>
          <Button type="primary" onClick={handleSearch} loading={loading}>
            查询
          </Button>
        </div>
      </div>

      <Card className="logs-filter-card">
        <Form form={form} layout="vertical" initialValues={filters}>
          <div className="logs-filter-grid">
            <Form.Item label="操作时间" name="timeRange" className="logs-filter-item">
              <RangePicker style={{ width: '100%' }} />
            </Form.Item>
            <Form.Item label="用户名" name="username" className="logs-filter-item">
              <Select
                options={toOptions(filterOptions.usernames)}
                placeholder="选择用户名"
                showSearch
                allowClear
                filterOption={selectFilterOption}
              />
            </Form.Item>
            <Form.Item label="用户ID" name="user_id" className="logs-filter-item">
              <Select
                options={toOptions(filterOptions.userIds)}
                placeholder="选择用户ID"
                showSearch
                allowClear
                filterOption={selectFilterOption}
              />
            </Form.Item>
            <Form.Item label="动作类别" name="action_category" className="logs-filter-item">
              <Select options={actionCategoryOptions} />
            </Form.Item>
            <Form.Item label="动作编码" name="action" className="logs-filter-item">
              <Select
                options={toOptions(filterOptions.actions)}
                placeholder="选择动作编码"
                showSearch
                allowClear
                filterOption={selectFilterOption}
              />
            </Form.Item>
            <Form.Item label="模块" name="module" className="logs-filter-item">
              <Select
                options={toOptions(filterOptions.modules)}
                placeholder="选择模块"
                showSearch
                allowClear
                filterOption={selectFilterOption}
              />
            </Form.Item>
            <Form.Item label="表名" name="table_name" className="logs-filter-item">
              <Select
                options={toOptions(filterOptions.tableNames)}
                placeholder="选择表名"
                showSearch
                allowClear
                filterOption={selectFilterOption}
              />
            </Form.Item>
            <Form.Item label="记录ID" name="record_id" className="logs-filter-item">
              <Select
                options={toOptions(filterOptions.recordIds)}
                placeholder="选择记录ID"
                showSearch
                allowClear
                filterOption={selectFilterOption}
              />
            </Form.Item>
            <Form.Item label="结果" name="success" className="logs-filter-item">
              <Select options={successOptions} />
            </Form.Item>
          </div>
        </Form>
      </Card>

      <Card className="logs-table-card">
        <div className="logs-summary">
          共 <Text strong>{total}</Text> 条记录
        </div>
        <Table<AuditLogEntry>
          columns={columns}
          dataSource={items}
          rowKey="id"
          loading={loading}
          scroll={{ x: 1200 }}
          pagination={{
            current: page,
            pageSize,
            total,
            showSizeChanger: true,
            showTotal: (totalCount) => `共 ${totalCount} 条`,
            onChange: handlePageChange,
          }}
        />
      </Card>

      <Drawer
        title="日志详情"
        open={drawerOpen}
        onClose={() => setDrawerOpen(false)}
        width={720}
      >
        {detailLoading ? (
          <div style={{ padding: 24 }}>加载中...</div>
        ) : activeLog ? (
          <div>
            <Descriptions bordered column={1} size="small">
              <Descriptions.Item label="操作时间">
                {activeLog.ts ? dayjs(activeLog.ts).format('YYYY-MM-DD HH:mm:ss') : '-'}
              </Descriptions.Item>
              <Descriptions.Item label="操作人">
                {formatText(activeLog.real_name || activeLog.username || activeLog.user_id)}
              </Descriptions.Item>
              <Descriptions.Item label="动作">
                {formatText(activeLog.action_display || activeLog.action)}
              </Descriptions.Item>
              <Descriptions.Item label="模块">
                {formatText(activeLog.module)}
              </Descriptions.Item>
              <Descriptions.Item label="接口">
                {formatText(activeLog.endpoint)}
              </Descriptions.Item>
              <Descriptions.Item label="结果">
                <Space size={6}>
                  <Tag color={activeLog.success ? 'green' : 'red'}>
                    {activeLog.success ? '成功' : '失败'}
                  </Tag>
                  {activeLog.status_code ? (
                    <Text type="secondary">{activeLog.status_code}</Text>
                  ) : null}
                </Space>
              </Descriptions.Item>
              <Descriptions.Item label="IP">{formatText(activeLog.ip)}</Descriptions.Item>
              <Descriptions.Item label="UA">{formatText(activeLog.user_agent)}</Descriptions.Item>
              <Descriptions.Item label="请求ID">{formatText(activeLog.request_id)}</Descriptions.Item>
              <Descriptions.Item label="错误信息">
                {formatText(activeLog.error_message)}
              </Descriptions.Item>
            </Descriptions>

            <div style={{ marginTop: 16 }}>
              <div className="logs-section-title">数据变更</div>
              {activeLog.resources && activeLog.resources.length > 0 ? (
                <Collapse>
                  {activeLog.resources.map((resource, index) => (
                    <Panel
                      header={`${resource.schema_name}.${resource.table_name} (${resource.op})`}
                      key={`${resource.id}-${index}`}
                    >
                      <Descriptions bordered column={1} size="small">
                        <Descriptions.Item label="记录ID">
                          {formatText(resource.record_id)}
                        </Descriptions.Item>
                        <Descriptions.Item label="业务主键">
                          <pre className="logs-json">{renderJson(resource.record_pk)}</pre>
                        </Descriptions.Item>
                        <Descriptions.Item label="差异">
                          <pre className="logs-json">{renderJson(resource.diff)}</pre>
                        </Descriptions.Item>
                        <Descriptions.Item label="变更前">
                          <pre className="logs-json">{renderJson(resource.before)}</pre>
                        </Descriptions.Item>
                        <Descriptions.Item label="变更后">
                          <pre className="logs-json">{renderJson(resource.after)}</pre>
                        </Descriptions.Item>
                      </Descriptions>
                    </Panel>
                  ))}
                </Collapse>
              ) : (
                <Empty description="暂无变更明细" />
              )}
            </div>
          </div>
        ) : (
          <Empty description="暂无详情" />
        )}
      </Drawer>
    </div>
  )
}

export default LogsPage
