/**
 * 新生流失明细表组件
 * 按照图片要求实现：按月份分组，每个月份下有多个教员，每个教员下有多个学生记录，包含汇总行和合计行
 */

import React, { useState, useEffect, useCallback, useMemo } from 'react'
import {
  Card,
  Button,
  Space,
  message,
  Select,
  Spin,
  Modal,
  Form,
  Input,
  Row,
  Col,
  AutoComplete,
} from 'antd'
import {
  SaveOutlined,
  ReloadOutlined,
  PlusOutlined,
  EditOutlined,
  DeleteOutlined,
} from '@ant-design/icons'
import dayjs from 'dayjs'
import { useCampusStore } from '@/stores/campusStore'
import CampusSelector from '@/components/common/CampusSelector'
import api from '@/services/api'
import { fetchTeachers, type TeacherProfile } from '@/services/configMaster'

// Excel风格的单元格样式
const cellStyle: React.CSSProperties = {
  border: '1px solid #000',
  padding: '6px 8px',
  textAlign: 'center',
  fontSize: 13,
  minWidth: 80,
}

const headerCellStyle: React.CSSProperties = {
  ...cellStyle,
  backgroundColor: '#FFD700', // 金黄色（根据图片中的表头颜色）
  fontWeight: 'bold',
}

const titleCellStyle: React.CSSProperties = {
  ...cellStyle,
  backgroundColor: '#FFD700', // 金黄色
  fontWeight: 'bold',
  textAlign: 'center',
  fontSize: 14,
}

const totalRowStyle: React.CSSProperties = {
  ...cellStyle,
  fontWeight: 'bold',
  color: '#c00', // 红色（根据图片中的合计行颜色）
}


// 数据接口定义
interface StudentRecord {
  id?: string
  教员姓名: string
  交接学生姓名: string
  是否入学: string // "是" | "否"
  是否过课时: string // "是" | "否" | ""
  是否退费: string // "是" | "否" | ""
}

interface TeacherSummary {
  教员姓名: string
  学生列表: StudentRecord[]
  交接人数: number
  入学人数: number
  退费人数: number
}

interface MonthData {
  月份: number
  教员列表: TeacherSummary[]
  合计: {
    交接人数: number
    入学人数: number
    退费人数: number
  }
}

interface LossDetailData {
  年份: number
  月份数据列表: MonthData[]
}

const NewStudentLossDetail: React.FC = () => {
  const { currentCampus, getAllCampuses } = useCampusStore()
  const [selectedCampus, setSelectedCampus] = useState<string>(
    currentCampus || getAllCampuses()[0]?.name || '盛邦校区'
  )
  const [year, setYear] = useState<number>(dayjs().year())
  const [month, setMonth] = useState<number | null>(dayjs().month() + 1)
  const [loading, setLoading] = useState(false)
  const [saving, setSaving] = useState(false)
  const [data, setData] = useState<LossDetailData | null>(null)
  const [isModalVisible, setIsModalVisible] = useState(false)
  const [editingRecord, setEditingRecord] = useState<{ monthIndex: number; teacherIndex: number; studentIndex: number; student: StudentRecord } | null>(null)
  const [form] = Form.useForm()
  const [allTeachers, setAllTeachers] = useState<TeacherProfile[]>([])
  const [teachersLoading, setTeachersLoading] = useState(false)

  // 加载数据
  const loadData = useCallback(async () => {
    if (!month) {
      setData(null)
      return
    }

    setLoading(true)
    try {
      const response = await api.get('/new-student-loss-detail', {
        params: {
          campus: selectedCampus,
          year: year,
          month: month,
        },
      })

      const apiData = response.data
      
      // 将API数据转换为前端数据结构
      const teacherRecords = apiData.数据 || []
      
      // 按教员分组
      const teacherList: TeacherSummary[] = teacherRecords.map((record: any) => {
        const students: StudentRecord[] = (record.学生列表 || []).map((student: any) => ({
          交接学生姓名: student.交接学生姓名,
          是否入学: student.是否入学 || '',
          是否过课时: student.是否过课时 || '',
          是否退费: student.是否退费 || '',
        }))

        return {
          教员姓名: record.教员姓名,
          学生列表: students,
          交接人数: students.length,
          入学人数: students.filter((s) => s.是否入学 === '是').length,
          退费人数: students.filter((s) => s.是否退费 === '是').length,
        }
      })

      // 计算合计
      const total = teacherList.reduce(
        (acc, teacher) => ({
          交接人数: acc.交接人数 + teacher.交接人数,
          入学人数: acc.入学人数 + teacher.入学人数,
          退费人数: acc.退费人数 + teacher.退费人数,
        }),
        { 交接人数: 0, 入学人数: 0, 退费人数: 0 }
      )

      const monthData: MonthData = {
        月份: month,
        教员列表: teacherList,
        合计: total,
      }

      const frontendData: LossDetailData = {
        年份: year,
        月份数据列表: [monthData],
      }

      setData(frontendData)
    } catch (error: any) {
      console.error('[loadData] 加载失败:', error)
      message.error(`加载数据失败: ${error?.response?.data?.detail || error.message}`)
      setData(null)
    } finally {
      setLoading(false)
    }
  }, [selectedCampus, year, month])

  // 重新计算汇总数据
  const recalculateSummaries = useCallback((data: LossDetailData): LossDetailData => {
    const newData = { ...data }
    
    newData.月份数据列表 = newData.月份数据列表.map((monthData) => {
      const newMonthData = { ...monthData }
      
      newMonthData.教员列表 = newMonthData.教员列表.map((teacher) => {
        const students = teacher.学生列表
        const newTeacher = {
          ...teacher,
          交接人数: students.length,
          入学人数: students.filter((s) => s.是否入学 === '是').length,
          退费人数: students.filter((s) => s.是否退费 === '是').length,
        }
        return newTeacher
      })
      
      newMonthData.合计 = newMonthData.教员列表.reduce(
        (acc, teacher) => ({
          交接人数: acc.交接人数 + teacher.交接人数,
          入学人数: acc.入学人数 + teacher.入学人数,
          退费人数: acc.退费人数 + teacher.退费人数,
        }),
        { 交接人数: 0, 入学人数: 0, 退费人数: 0 }
      )
      
      return newMonthData
    })
    
    return newData
  }, [])

  // 加载教员列表
  const loadTeachers = useCallback(async (campusName: string) => {
    if (!campusName) {
      setAllTeachers([])
      return
    }
    setTeachersLoading(true)
    try {
      let teachers: TeacherProfile[] = []
      
      // 先尝试直接匹配
      teachers = await fetchTeachers({ campus_name: campusName, active: true })
      
      // 如果没有结果，尝试去掉校区后缀
      if (teachers.length === 0 && campusName.endsWith('校区')) {
        const shortName = campusName.replace(/校区$/, '')
        teachers = await fetchTeachers({ campus_name: shortName, active: true })
      }
      
      // 如果没有结果，尝试添加校区后缀
      if (teachers.length === 0 && !campusName.endsWith('校区')) {
        teachers = await fetchTeachers({ campus_name: `${campusName}校区`, active: true })
      }
      
      setAllTeachers(teachers)
    } catch (error) {
      console.error('加载教员列表失败:', error)
      message.error('加载教员列表失败')
      setAllTeachers([])
    } finally {
      setTeachersLoading(false)
    }
  }, [])

  // 当校区变化时，重新加载教员列表
  useEffect(() => {
    loadTeachers(selectedCampus)
  }, [selectedCampus, loadTeachers])

  // 教员AutoComplete选项
  const teacherAutoCompleteOptions = useMemo(() => {
    return allTeachers.map((teacher) => ({
      value: teacher.name,
      label: teacher.name,
    }))
  }, [allTeachers])

  // 初始加载
  useEffect(() => {
    loadData()
  }, [loadData])

  // 计算表格数据（按月份分组）
  const tableData = useMemo(() => {
    if (!data) return []
    
    // 按月份组织数据
    const monthMap = new Map<number, MonthData>()
    
    data.月份数据列表.forEach((monthData) => {
      monthMap.set(monthData.月份, monthData)
    })
    
    // 转换为数组并按月份排序
    return Array.from(monthMap.values()).sort((a, b) => a.月份 - b.月份)
  }, [data])

  // 计算总计
  const totals = useMemo(() => {
    if (!data) {
      return { 交接人数: 0, 入学人数: 0, 退费人数: 0 }
    }
    
    return data.月份数据列表.reduce(
      (acc, monthData) => ({
        交接人数: acc.交接人数 + monthData.合计.交接人数,
        入学人数: acc.入学人数 + monthData.合计.入学人数,
        退费人数: acc.退费人数 + monthData.合计.退费人数,
      }),
      { 交接人数: 0, 入学人数: 0, 退费人数: 0 }
    )
  }, [data])

  // 生成年份选项
  const currentYear = dayjs().year()
  const yearOptions = Array.from({ length: 10 }, (_, i) => ({
    value: currentYear - 5 + i,
    label: `${currentYear - 5 + i}年`,
  }))

  // 生成月份选项
  const monthOptions = Array.from({ length: 12 }, (_, i) => ({
    value: i + 1,
    label: `${i + 1}月`,
  }))

  // 处理新增记录
  const handleAddRecord = () => {
    if (!month) {
      message.warning('请先选择月份')
      return
    }
    setEditingRecord(null)
    form.resetFields()
    form.setFieldsValue({
      月份: month,
    })
    setIsModalVisible(true)
  }

  // 处理编辑记录
  const handleEditRecord = (monthIndex: number, teacherIndex: number, studentIndex: number, student: StudentRecord) => {
    const monthData = tableData[monthIndex]
    const teacher = monthData.教员列表[teacherIndex]

    setEditingRecord({ monthIndex, teacherIndex, studentIndex, student })
    form.setFieldsValue({
      月份: monthData.月份,
      教员姓名: teacher.教员姓名,
      交接学生姓名: student.交接学生姓名,
      是否入学: student.是否入学 || undefined,
      是否过课时: student.是否过课时 || undefined,
      是否退费: student.是否退费 || undefined,
    })
    setIsModalVisible(true)
  }

  // 处理删除记录
  const handleDeleteRecord = (monthIndex: number, teacherIndex: number, studentIndex: number) => {
    Modal.confirm({
      title: '确认删除',
      content: '确定要删除这条记录吗？',
      okText: '确定',
      cancelText: '取消',
      onOk: () => {
        if (!data) return

        const newData = { ...data }
        const monthData = newData.月份数据列表[monthIndex]
        const teacher = monthData.教员列表[teacherIndex]

        // 删除学生记录
        teacher.学生列表.splice(studentIndex, 1)

        // 如果教员下没有学生了，删除教员
        if (teacher.学生列表.length === 0) {
          monthData.教员列表.splice(teacherIndex, 1)
        }

        // 如果月份下没有教员了，删除月份
        if (monthData.教员列表.length === 0) {
          newData.月份数据列表.splice(monthIndex, 1)
        }

        // 重新计算汇总
        const recalculatedData = recalculateSummaries(newData)
        setData(recalculatedData)
        message.success('删除成功')
      },
    })
  }

  // 保存记录（新增或编辑）
  const handleSaveRecord = async () => {
    try {
      const values = await form.validateFields()

      if (editingRecord) {
        // 编辑模式
        if (!data) return

        const newData = { ...data }
        const monthData = newData.月份数据列表[editingRecord.monthIndex]
        const teacher = monthData.教员列表[editingRecord.teacherIndex]

        // 更新学生记录
        teacher.学生列表[editingRecord.studentIndex] = {
          ...teacher.学生列表[editingRecord.studentIndex],
          交接学生姓名: values.交接学生姓名,
          是否入学: values.是否入学 || '',
          是否过课时: values.是否过课时 || '',
          是否退费: values.是否退费 || '',
        }

        // 重新计算汇总
        const recalculatedData = recalculateSummaries(newData)
        setData(recalculatedData)

        setIsModalVisible(false)
        setEditingRecord(null)
        form.resetFields()
        message.success('修改成功')
      } else {
        // 新增模式
        if (!data) {
          const newData: LossDetailData = {
            年份: year,
            月份数据列表: [],
          }
          setData(newData)
        }

        const newData = { ...data! }
        const targetMonth = values.月份 as number

        // 找到或创建月份数据
        let monthData = newData.月份数据列表.find((m) => m.月份 === targetMonth)
        if (!monthData) {
          monthData = {
            月份: targetMonth,
            教员列表: [],
            合计: { 交接人数: 0, 入学人数: 0, 退费人数: 0 },
          }
          newData.月份数据列表.push(monthData)
        }

        // 找到或创建教员数据
        let teacher = monthData.教员列表.find((t) => t.教员姓名 === values.教员姓名)
        if (!teacher) {
          teacher = {
            教员姓名: values.教员姓名,
            学生列表: [],
            交接人数: 0,
            入学人数: 0,
            退费人数: 0,
          }
          monthData.教员列表.push(teacher)
        }

        // 添加学生记录
        const newStudent: StudentRecord = {
          id: Date.now().toString(),
          教员姓名: values.教员姓名,
          交接学生姓名: values.交接学生姓名,
          是否入学: values.是否入学 || '',
          是否过课时: values.是否过课时 || '',
          是否退费: values.是否退费 || '',
        }
        teacher.学生列表.push(newStudent)

        // 重新计算汇总
        const recalculatedData = recalculateSummaries(newData)
        setData(recalculatedData)

        setIsModalVisible(false)
        form.resetFields()
        message.success('添加成功')
      }
    } catch (error) {
      console.error('保存失败:', error)
    }
  }

  // 保存到后端
  const handleSave = async () => {
    if (!data || !month) {
      message.warning('没有数据需要保存')
      return
    }

    setSaving(true)
    try {
      // 找到当前月份的数据
      const monthData = data.月份数据列表.find((m) => m.月份 === month)
      if (!monthData) {
        message.warning('没有数据需要保存')
        return
      }

      // 转换为API格式
      const teacherRecords = monthData.教员列表.map((teacher) => ({
        教员姓名: teacher.教员姓名,
        学生列表: teacher.学生列表.map((student) => ({
          交接学生姓名: student.交接学生姓名,
          是否入学: student.是否入学 || '',
          是否过课时: student.是否过课时 || '',
          是否退费: student.是否退费 || '',
        })),
      }))

      const payload = {
        校区名称: selectedCampus,
        年份: year,
        月份: month,
        教员记录列表: teacherRecords,
      }

      await api.post('/new-student-loss-detail', payload)
      
      message.success('保存成功')
      // 重新加载数据
      await loadData()
    } catch (error: any) {
      console.error('[handleSave] 保存失败:', error)
      message.error(`保存失败: ${error?.response?.data?.detail || error.message}`)
    } finally {
      setSaving(false)
    }
  }

  // 渲染表格行
  const renderTableRows = () => {
    const rows: React.ReactNode[] = []

    tableData.forEach((monthData, monthIndex) => {
      // 计算该月份的总行数（只计算学生记录数，不再有汇总行）
      const monthTotalRows = monthData.教员列表.reduce(
        (sum, teacher) => sum + teacher.学生列表.length,
        0
      )

      let monthRowIndex = 0

      monthData.教员列表.forEach((teacher, teacherIndex) => {
        const studentCount = teacher.学生列表.length

        // 渲染学生记录
        teacher.学生列表.forEach((student, studentIndex) => {
          const isFirstStudentInMonth = monthRowIndex === 0

          rows.push(
            <tr key={`${monthData.月份}-${teacher.教员姓名}-${studentIndex}`}>
              {isFirstStudentInMonth && (
                <td
                  rowSpan={monthTotalRows}
                  style={cellStyle}
                >
                  {monthData.月份}月份
                </td>
              )}
              {studentIndex === 0 && (
                <td
                  rowSpan={studentCount}
                  style={cellStyle}
                >
                  {teacher.教员姓名}
                </td>
              )}
              <td style={cellStyle}>{student.交接学生姓名}</td>
              <td style={cellStyle}>{student.是否入学 || ''}</td>
              <td style={cellStyle}>{student.是否过课时 || ''}</td>
              <td style={cellStyle}>{student.是否退费 || ''}</td>
              {studentIndex === 0 && (
                <>
                  <td
                    rowSpan={studentCount}
                    style={cellStyle}
                  >
                    {teacher.交接人数}
                  </td>
                  <td
                    rowSpan={studentCount}
                    style={cellStyle}
                  >
                    {teacher.入学人数}
                  </td>
                  <td
                    rowSpan={studentCount}
                    style={cellStyle}
                  >
                    {teacher.退费人数}
                  </td>
                </>
              )}
              <td style={{ ...cellStyle, whiteSpace: 'nowrap' }}>
                <Space size="small">
                  <Button
                    type="link"
                    size="small"
                    icon={<EditOutlined />}
                    onClick={() => handleEditRecord(monthIndex, teacherIndex, studentIndex, student)}
                  />
                  <Button
                    type="link"
                    size="small"
                    danger
                    icon={<DeleteOutlined />}
                    onClick={() => handleDeleteRecord(monthIndex, teacherIndex, studentIndex)}
                  />
                </Space>
              </td>
            </tr>
          )

          monthRowIndex++
        })
      })
    })
    
    return rows
  }

  return (
    <Card
      style={{
        border: '1px solid #d9d9d9',
      }}
    >
      {/* 筛选条件 */}
      <div style={{ marginBottom: 16 }}>
        <Space wrap>
          <span>校区：</span>
          <CampusSelector
            value={selectedCampus}
            onChange={setSelectedCampus}
            campuses={getAllCampuses()}
            style={{ width: 150 }}
          />
          <span>年份：</span>
          <Select
            value={year}
            onChange={setYear}
            style={{ width: 100 }}
            options={yearOptions}
          />
          <span>月份：</span>
          <Select
            value={month}
            onChange={setMonth}
            style={{ width: 100 }}
            options={monthOptions}
            placeholder="选择月份"
            allowClear
          />
          <Button icon={<ReloadOutlined />} onClick={loadData} loading={loading}>
            刷新
          </Button>
          <Button
            type="primary"
            icon={<PlusOutlined />}
            onClick={handleAddRecord}
            disabled={!month}
          >
            新增记录
          </Button>
          <Button
            type="primary"
            icon={<SaveOutlined />}
            onClick={handleSave}
            loading={saving}
            disabled={!data || data.月份数据列表.length === 0}
          >
            保存
          </Button>
        </Space>
      </div>

      {/* 表格 */}
      <Spin spinning={loading}>
        <div style={{ overflowX: 'auto' }}>
          {/* 标题行 */}
          <div style={titleCellStyle}>
            {selectedCampus}新生流失明细表
          </div>

          <table
            style={{
              borderCollapse: 'collapse',
              width: '100%',
              minWidth: 900,
              backgroundColor: '#fff',
            }}
          >
            <thead>
              <tr>
                <th style={{ ...headerCellStyle, width: 80 }}>月份</th>
                <th style={{ ...headerCellStyle, width: 100 }}>教员姓名</th>
                <th style={{ ...headerCellStyle, width: 120 }}>交接学生姓名</th>
                <th style={{ ...headerCellStyle, width: 100 }}>是否入学</th>
                <th style={{ ...headerCellStyle, width: 100 }}>是否过课时</th>
                <th style={{ ...headerCellStyle, width: 100 }}>是否退费</th>
                <th style={{ ...headerCellStyle, width: 100 }}>交接人数</th>
                <th style={{ ...headerCellStyle, width: 100 }}>入学人数</th>
                <th style={{ ...headerCellStyle, width: 100 }}>退费人数</th>
                <th style={{ ...headerCellStyle, width: 80 }}>操作</th>
              </tr>
            </thead>
            <tbody>
              {tableData.length === 0 ? (
                <tr>
                  <td colSpan={10} style={{ ...cellStyle, color: '#999', padding: 20 }}>
                    暂无数据
                  </td>
                </tr>
              ) : (
                <>
                  {renderTableRows()}
                  {/* 合计行 */}
                  <tr>
                    <td colSpan={6} style={totalRowStyle}>
                      合计
                    </td>
                    <td style={totalRowStyle}>
                      {totals.交接人数}
                    </td>
                    <td style={totalRowStyle}>
                      {totals.入学人数}
                    </td>
                    <td style={totalRowStyle}>
                      {totals.退费人数}
                    </td>
                    <td style={totalRowStyle}></td>
                  </tr>
                </>
              )}
            </tbody>
          </table>
        </div>
      </Spin>

      {/* 新增/编辑记录Modal */}
      <Modal
        title={editingRecord ? '编辑记录' : '新增记录'}
        open={isModalVisible}
        onOk={handleSaveRecord}
        onCancel={() => {
          setIsModalVisible(false)
          setEditingRecord(null)
          form.resetFields()
        }}
        width={600}
        okText="确定"
        cancelText="取消"
      >
        <Form form={form} layout="vertical">
          <Row gutter={16}>
            <Col span={12}>
              <Form.Item
                name="月份"
                label="月份"
                rules={[{ required: true, message: '请选择月份' }]}
              >
                <Select options={monthOptions} placeholder="选择月份" disabled={!!editingRecord} />
              </Form.Item>
            </Col>
            <Col span={12}>
              <Form.Item
                name="教员姓名"
                label="教员姓名"
                rules={[{ required: true, message: '请输入或选择教员姓名' }]}
              >
                <AutoComplete
                  options={teacherAutoCompleteOptions}
                  placeholder="请输入或选择教员姓名"
                  filterOption={(inputValue, option) =>
                    option?.value?.toUpperCase().indexOf(inputValue.toUpperCase()) !== -1
                  }
                  allowClear
                  disabled={!!editingRecord}
                />
              </Form.Item>
            </Col>
          </Row>
          <Row gutter={16}>
            <Col span={24}>
              <Form.Item
                name="交接学生姓名"
                label="交接学生姓名"
                rules={[{ required: true, message: '请输入交接学生姓名' }]}
              >
                <Input placeholder="请输入交接学生姓名" />
              </Form.Item>
            </Col>
          </Row>
          <Row gutter={16}>
            <Col span={8}>
              <Form.Item name="是否入学" label="是否入学">
                <Select placeholder="选择">
                  <Select.Option value="是">是</Select.Option>
                  <Select.Option value="否">否</Select.Option>
                </Select>
              </Form.Item>
            </Col>
            <Col span={8}>
              <Form.Item name="是否过课时" label="是否过课时">
                <Select placeholder="选择">
                  <Select.Option value="是">是</Select.Option>
                  <Select.Option value="否">否</Select.Option>
                </Select>
              </Form.Item>
            </Col>
            <Col span={8}>
              <Form.Item name="是否退费" label="是否退费">
                <Select placeholder="选择">
                  <Select.Option value="是">是</Select.Option>
                  <Select.Option value="否">否</Select.Option>
                </Select>
              </Form.Item>
            </Col>
          </Row>
        </Form>
      </Modal>
    </Card>
  )
}

export default NewStudentLossDetail
