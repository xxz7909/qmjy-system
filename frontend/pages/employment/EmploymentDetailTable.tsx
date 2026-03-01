/**
 * 就业信息明细表（融合版）
 * 适用于【学术部 + 教质部】，统一字段
 * 
 * 教质部特有字段：身份证号、通信地址、毕业年龄 → 已完整保留
 * 学术部特有字段：序号、转正金额、回访转正金额 → 已完整保留
 * 若某部门无对应数据，允许留空
 */

import React, { useState, useEffect, useCallback, useRef } from 'react'
import {
  Card,
  Table,
  Input,
  InputNumber,
  Select,
  Button,
  Space,
  message,
  Modal,
  DatePicker,
  Row,
  Col,
  Statistic,
  Tooltip,
} from 'antd'
import type { ColumnsType } from 'antd/es/table'
import { useCampusStore } from '@/stores/campusStore'
import { fetchClasses, type ClassProfile } from '@/services/configMaster'
import { FileExcelOutlined, ImportOutlined, SaveOutlined, PlusOutlined } from '@ant-design/icons'
import dayjs from 'dayjs'
import * as XLSX from 'xlsx'

import type { EmploymentDetailRow, ClassFileStudent } from './types'
import {
  GENDER_OPTIONS,
  EDUCATION_OPTIONS,
  FOLLOW_UP_STATUS_OPTIONS,
  EMPLOYMENT_APPROVAL_STATUS_OPTIONS,
} from './constants'
import {
  normalizeCampus,
  extractBirthDateFromIdCard,
  calculateAge,
  createEmptyDetailRow,
  createInitialDetailData,
} from './utils'
import { fetchClassFileStudents, saveEmploymentDetail, loadEmploymentDetail } from './services'

const { Option } = Select

interface Props {
  selectedCampus?: string
  selectedClass?: string
  onClassChange?: (className: string) => void
}

const EmploymentDetailTable: React.FC<Props> = ({
  selectedCampus: propCampus,
  selectedClass: propClass,
  onClassChange,
}) => {
  const { currentCampus } = useCampusStore()
  const campus = propCampus || currentCampus || ''
  
  const [selectedClass, setSelectedClass] = useState<string>(propClass || '')
  const [dataSource, setDataSource] = useState<EmploymentDetailRow[]>(createInitialDetailData())
  const [availableClasses, setAvailableClasses] = useState<ClassProfile[]>([])
  const [loading, setLoading] = useState(false)
  const [saving, setSaving] = useState(false)
  const [importModalVisible, setImportModalVisible] = useState(false)
  const [classFileStudents, setClassFileStudents] = useState<ClassFileStudent[]>([])
  
  const autoSaveTimerRef = useRef<number | null>(null)
  const fileInputRef = useRef<HTMLInputElement>(null)

  // 清理定时器
  useEffect(() => {
    return () => {
      if (autoSaveTimerRef.current) {
        window.clearTimeout(autoSaveTimerRef.current)
      }
    }
  }, [])

  // 加载班级列表
  useEffect(() => {
    const loadClasses = async () => {
      if (!campus) return
      try {
        const classes = await fetchClasses({ campus_name: normalizeCampus(campus), active: true })
        setAvailableClasses(classes)
        
        // 如果有班级且未选择，选择第一个
        if (classes.length > 0 && !selectedClass) {
          const firstClass = classes[0].class_name
          setSelectedClass(firstClass)
          onClassChange?.(firstClass)
        }
      } catch (error) {
        console.error('加载班级列表失败:', error)
      }
    }
    loadClasses()
  }, [campus])

  // 加载就业明细数据
  const loadData = useCallback(async () => {
    if (!campus || !selectedClass) return
    
    setLoading(true)
    try {
      const rows = await loadEmploymentDetail(campus, selectedClass)
      if (rows.length > 0) {
        setDataSource(rows.map((r, idx) => ({
          ...r,
          key: r.key || String(idx + 1),
          serialNumber: r.serialNumber || idx + 1,
        })))
      } else {
        setDataSource(createInitialDetailData())
      }
    } catch (error) {
      console.error('加载就业明细数据失败:', error)
      setDataSource(createInitialDetailData())
    } finally {
      setLoading(false)
    }
  }, [campus, selectedClass])

  useEffect(() => {
    loadData()
  }, [loadData])

  // 班级变更
  const handleClassChange = (value: string) => {
    setSelectedClass(value)
    onClassChange?.(value)
  }

  // 单元格编辑处理
  const handleCellChange = useCallback((
    key: string,
    field: keyof EmploymentDetailRow,
    value: any
  ) => {
    setDataSource(prev => {
      const newData = prev.map(row => {
        if (row.key !== key) return row
        
        const updatedRow = { ...row, [field]: value }
        
        // 自动计算年龄（从身份证号）
        if (field === 'idCard' && typeof value === 'string' && value.length >= 14) {
          const birthDate = extractBirthDateFromIdCard(value)
          if (birthDate) {
            updatedRow.age = calculateAge(birthDate)
          }
        }
        
        // 转正金额与转正薪资同步（学术部兼容）
        if (field === 'regularSalary') {
          updatedRow.regularAmount = value
        }
        if (field === 'followUpRegularSalary') {
          updatedRow.followUpRegularAmount = value
        }
        
        return updatedRow
      })
      
      // 触发自动保存
      if (autoSaveTimerRef.current) {
        window.clearTimeout(autoSaveTimerRef.current)
      }
      autoSaveTimerRef.current = window.setTimeout(() => {
        handleSave(newData)
      }, 2000)
      
      return newData
    })
  }, [])

  // 保存数据
  const handleSave = async (data?: EmploymentDetailRow[]) => {
    if (!campus || !selectedClass) return
    
    setSaving(true)
    try {
      const success = await saveEmploymentDetail(campus, selectedClass, data || dataSource)
      if (success) {
        message.success('保存成功')
      }
    } catch (error) {
      console.error('保存失败:', error)
      message.error('保存失败')
    } finally {
      setSaving(false)
    }
  }

  // 从班档案表导入
  const handleImportFromClassFile = async () => {
    if (!campus || !selectedClass) {
      message.warning('请先选择班级')
      return
    }
    
    setLoading(true)
    try {
      const students = await fetchClassFileStudents(campus, selectedClass)
      setClassFileStudents(students)
      setImportModalVisible(true)
    } catch (error) {
      console.error('获取班档案数据失败:', error)
      message.error('获取班档案数据失败')
    } finally {
      setLoading(false)
    }
  }

  // 确认导入
  const handleConfirmImport = () => {
    if (classFileStudents.length === 0) {
      message.warning('没有可导入的学员')
      return
    }
    
    // 将班档案学员数据转换为就业明细数据
    const importedRows: EmploymentDetailRow[] = classFileStudents.map((student, idx) => {
      const birthDate = extractBirthDateFromIdCard(student.idCard)
      return {
        key: String(idx + 1),
        serialNumber: idx + 1,
        name: student.name,
        gender: student.gender,
        idCard: student.idCard,
        age: birthDate ? calculateAge(birthDate) : null,
        graduationAge: student.graduationAge || '',
        reportedMajor: student.reportedMajor,
        education: student.education,
        major: '',
        graduateSchool: student.graduateSchool,
        highestDegreeCert: student.highestEducationAndType || '',
        phone: student.phone,
        address: student.address || '',
        entryDate: null,
        employmentRegion: '',
        employmentCompany: '',
        employmentPosition: '',
        probationarySalary: null,
        regularSalary: null,
        regularAmount: null,
        followUpStatus: '',
        followUpRegularSalary: null,
        followUpRegularAmount: null,
        remark: '',
        className: selectedClass,
        employmentApprovalStatus: '',
      }
    })
    
    setDataSource(importedRows)
    setImportModalVisible(false)
    message.success(`成功导入 ${importedRows.length} 条学员数据`)
    
    // 自动保存
    handleSave(importedRows)
  }

  // 新增行
  const handleAddRow = () => {
    const newSerialNumber = dataSource.length + 1
    const newRow = createEmptyDetailRow(newSerialNumber)
    newRow.className = selectedClass
    setDataSource(prev => [...prev, newRow])
  }

  // 导出 Excel
  const handleExportExcel = () => {
    const exportData = dataSource
      .filter(row => row.name && row.name.trim())
      .map(row => ({
        '序号': row.serialNumber,
        '姓名': row.name,
        '性别': row.gender,
        '身份证号': row.idCard,
        '年龄': row.age,
        '毕业年龄': row.graduationAge,
        '所报专业': row.reportedMajor,
        '学历': row.education,
        '专业': row.major,
        '毕业学校': row.graduateSchool,
        '目前所获最高学历证书及性质': row.highestDegreeCert,
        '联系电话': row.phone,
        '通信地址': row.address,
        '入职时间': row.entryDate,
        '就业地区': row.employmentRegion,
        '就业单位': row.employmentCompany,
        '就业岗位': row.employmentPosition,
        '试用期薪资': row.probationarySalary,
        '转正薪资': row.regularSalary,
        '转正金额': row.regularAmount,
        '回访情况': row.followUpStatus,
        '回访转正薪资': row.followUpRegularSalary,
        '回访转正金额': row.followUpRegularAmount,
        '备注': row.remark,
      }))
    
    const ws = XLSX.utils.json_to_sheet(exportData)
    const wb = XLSX.utils.book_new()
    XLSX.utils.book_append_sheet(wb, ws, '就业信息明细表')
    XLSX.writeFile(wb, `就业信息明细表_${campus}_${selectedClass}_${dayjs().format('YYYYMMDD')}.xlsx`)
  }

  // 统计信息
  const statistics = React.useMemo(() => {
    const validRows = dataSource.filter(r => r.name && r.name.trim())
    const employedRows = validRows.filter(r => r.employmentCompany && r.employmentCompany.trim())
    const salaries = employedRows.map(r => r.regularSalary).filter((s): s is number => s !== null && s > 0)
    
    return {
      total: validRows.length,
      employed: employedRows.length,
      avgSalary: salaries.length > 0 
        ? Math.round(salaries.reduce((a, b) => a + b, 0) / salaries.length) 
        : 0,
      employmentRate: validRows.length > 0 
        ? Math.round((employedRows.length / validRows.length) * 100) 
        : 0,
    }
  }, [dataSource])

  // 表格列定义
  const columns: ColumnsType<EmploymentDetailRow> = [
    {
      title: '序号',
      dataIndex: 'serialNumber',
      key: 'serialNumber',
      width: 60,
      fixed: 'left',
    },
    {
      title: '姓名',
      dataIndex: 'name',
      key: 'name',
      width: 80,
      fixed: 'left',
      render: (value, record) => (
        <Input
          value={value}
          onChange={e => handleCellChange(record.key, 'name', e.target.value)}
          size="small"
        />
      ),
    },
    {
      title: '性别',
      dataIndex: 'gender',
      key: 'gender',
      width: 70,
      render: (value, record) => (
        <Select
          value={value}
          onChange={v => handleCellChange(record.key, 'gender', v)}
          size="small"
          style={{ width: '100%' }}
          allowClear
        >
          {GENDER_OPTIONS.map(opt => (
            <Option key={opt.value} value={opt.value}>{opt.label}</Option>
          ))}
        </Select>
      ),
    },
    {
      title: '身份证号',
      dataIndex: 'idCard',
      key: 'idCard',
      width: 170,
      render: (value, record) => (
        <Input
          value={value}
          onChange={e => handleCellChange(record.key, 'idCard', e.target.value)}
          size="small"
          maxLength={18}
        />
      ),
    },
    {
      title: '年龄',
      dataIndex: 'age',
      key: 'age',
      width: 60,
      render: (value, record) => (
        <InputNumber
          value={value}
          onChange={v => handleCellChange(record.key, 'age', v)}
          size="small"
          style={{ width: '100%' }}
          min={0}
          max={100}
        />
      ),
    },
    {
      title: '毕业年龄',
      dataIndex: 'graduationAge',
      key: 'graduationAge',
      width: 80,
      render: (value, record) => (
        <Input
          value={value}
          onChange={e => handleCellChange(record.key, 'graduationAge', e.target.value)}
          size="small"
        />
      ),
    },
    {
      title: '所报专业',
      dataIndex: 'reportedMajor',
      key: 'reportedMajor',
      width: 100,
      render: (value, record) => (
        <Input
          value={value}
          onChange={e => handleCellChange(record.key, 'reportedMajor', e.target.value)}
          size="small"
        />
      ),
    },
    {
      title: '学历',
      dataIndex: 'education',
      key: 'education',
      width: 80,
      render: (value, record) => (
        <Select
          value={value}
          onChange={v => handleCellChange(record.key, 'education', v)}
          size="small"
          style={{ width: '100%' }}
          allowClear
        >
          {EDUCATION_OPTIONS.map(opt => (
            <Option key={opt.value} value={opt.value}>{opt.label}</Option>
          ))}
        </Select>
      ),
    },
    {
      title: '专业',
      dataIndex: 'major',
      key: 'major',
      width: 100,
      render: (value, record) => (
        <Input
          value={value}
          onChange={e => handleCellChange(record.key, 'major', e.target.value)}
          size="small"
        />
      ),
    },
    {
      title: '毕业学校',
      dataIndex: 'graduateSchool',
      key: 'graduateSchool',
      width: 120,
      render: (value, record) => (
        <Input
          value={value}
          onChange={e => handleCellChange(record.key, 'graduateSchool', e.target.value)}
          size="small"
        />
      ),
    },
    {
      title: '目前所获最高学历证书及性质',
      dataIndex: 'highestDegreeCert',
      key: 'highestDegreeCert',
      width: 180,
      render: (value, record) => (
        <Input
          value={value}
          onChange={e => handleCellChange(record.key, 'highestDegreeCert', e.target.value)}
          size="small"
        />
      ),
    },
    {
      title: '联系电话',
      dataIndex: 'phone',
      key: 'phone',
      width: 120,
      render: (value, record) => (
        <Input
          value={value}
          onChange={e => handleCellChange(record.key, 'phone', e.target.value)}
          size="small"
        />
      ),
    },
    {
      title: '通信地址',
      dataIndex: 'address',
      key: 'address',
      width: 150,
      render: (value, record) => (
        <Input
          value={value}
          onChange={e => handleCellChange(record.key, 'address', e.target.value)}
          size="small"
        />
      ),
    },
    {
      title: '入职时间',
      dataIndex: 'entryDate',
      key: 'entryDate',
      width: 120,
      render: (value, record) => (
        <DatePicker
          value={value ? dayjs(value) : null}
          onChange={date => handleCellChange(record.key, 'entryDate', date?.format('YYYY-MM-DD') || null)}
          size="small"
          style={{ width: '100%' }}
          format="YYYY-MM-DD"
        />
      ),
    },
    {
      title: '就业地区',
      dataIndex: 'employmentRegion',
      key: 'employmentRegion',
      width: 100,
      render: (value, record) => (
        <Input
          value={value}
          onChange={e => handleCellChange(record.key, 'employmentRegion', e.target.value)}
          size="small"
        />
      ),
    },
    {
      title: '就业单位',
      dataIndex: 'employmentCompany',
      key: 'employmentCompany',
      width: 150,
      render: (value, record) => (
        <Input
          value={value}
          onChange={e => handleCellChange(record.key, 'employmentCompany', e.target.value)}
          size="small"
        />
      ),
    },
    {
      title: '就业岗位',
      dataIndex: 'employmentPosition',
      key: 'employmentPosition',
      width: 100,
      render: (value, record) => (
        <Input
          value={value}
          onChange={e => handleCellChange(record.key, 'employmentPosition', e.target.value)}
          size="small"
        />
      ),
    },
    {
      title: '试用期薪资',
      dataIndex: 'probationarySalary',
      key: 'probationarySalary',
      width: 100,
      render: (value, record) => (
        <InputNumber
          value={value}
          onChange={v => handleCellChange(record.key, 'probationarySalary', v)}
          size="small"
          style={{ width: '100%' }}
          min={0}
          formatter={v => v ? `${v}`.replace(/\B(?=(\d{3})+(?!\d))/g, ',') : ''}
          parser={v => v?.replace(/\$\s?|(,*)/g, '') as any}
        />
      ),
    },
    {
      title: '转正薪资',
      dataIndex: 'regularSalary',
      key: 'regularSalary',
      width: 100,
      render: (value, record) => (
        <InputNumber
          value={value}
          onChange={v => handleCellChange(record.key, 'regularSalary', v)}
          size="small"
          style={{ width: '100%' }}
          min={0}
          formatter={v => v ? `${v}`.replace(/\B(?=(\d{3})+(?!\d))/g, ',') : ''}
          parser={v => v?.replace(/\$\s?|(,*)/g, '') as any}
        />
      ),
    },
    {
      title: <Tooltip title="学术部历史字段，等同于转正薪资（建议后续废弃）">转正金额</Tooltip>,
      dataIndex: 'regularAmount',
      key: 'regularAmount',
      width: 100,
      render: (value, record) => (
        <InputNumber
          value={value}
          onChange={v => handleCellChange(record.key, 'regularAmount', v)}
          size="small"
          style={{ width: '100%' }}
          min={0}
          formatter={v => v ? `${v}`.replace(/\B(?=(\d{3})+(?!\d))/g, ',') : ''}
          parser={v => v?.replace(/\$\s?|(,*)/g, '') as any}
        />
      ),
    },
    {
      title: '回访情况',
      dataIndex: 'followUpStatus',
      key: 'followUpStatus',
      width: 90,
      render: (value, record) => (
        <Select
          value={value}
          onChange={v => handleCellChange(record.key, 'followUpStatus', v)}
          size="small"
          style={{ width: '100%' }}
          allowClear
        >
          {FOLLOW_UP_STATUS_OPTIONS.map(opt => (
            <Option key={opt.value} value={opt.value}>{opt.label}</Option>
          ))}
        </Select>
      ),
    },
    {
      title: '回访转正薪资',
      dataIndex: 'followUpRegularSalary',
      key: 'followUpRegularSalary',
      width: 110,
      render: (value, record) => (
        <InputNumber
          value={value}
          onChange={v => handleCellChange(record.key, 'followUpRegularSalary', v)}
          size="small"
          style={{ width: '100%' }}
          min={0}
          formatter={v => v ? `${v}`.replace(/\B(?=(\d{3})+(?!\d))/g, ',') : ''}
          parser={v => v?.replace(/\$\s?|(,*)/g, '') as any}
        />
      ),
    },
    {
      title: <Tooltip title="学术部历史字段">回访转正金额</Tooltip>,
      dataIndex: 'followUpRegularAmount',
      key: 'followUpRegularAmount',
      width: 110,
      render: (value, record) => (
        <InputNumber
          value={value}
          onChange={v => handleCellChange(record.key, 'followUpRegularAmount', v)}
          size="small"
          style={{ width: '100%' }}
          min={0}
          formatter={v => v ? `${v}`.replace(/\B(?=(\d{3})+(?!\d))/g, ',') : ''}
          parser={v => v?.replace(/\$\s?|(,*)/g, '') as any}
        />
      ),
    },
    {
      title: '备注',
      dataIndex: 'remark',
      key: 'remark',
      width: 150,
      render: (value, record) => (
        <Input
          value={value}
          onChange={e => handleCellChange(record.key, 'remark', e.target.value)}
          size="small"
        />
      ),
    },
  ]

  return (
    <div style={{ padding: 16 }}>
      {/* 顶部操作栏 */}
      <Card style={{ marginBottom: 16 }}>
        <Space wrap style={{ marginBottom: 16 }}>
          <span>选择班级：</span>
          <Select
            value={selectedClass}
            onChange={handleClassChange}
            style={{ width: 200 }}
            placeholder="请选择班级"
            showSearch
            optionFilterProp="children"
          >
            {availableClasses.map(cls => (
              <Option key={cls.class_name} value={cls.class_name}>
                {cls.class_name}
              </Option>
            ))}
          </Select>
          
          <Button
            type="primary"
            icon={<ImportOutlined />}
            onClick={handleImportFromClassFile}
            loading={loading}
          >
            从班档案表导入
          </Button>
          
          <Button
            icon={<PlusOutlined />}
            onClick={handleAddRow}
          >
            新增行
          </Button>
          
          <Button
            icon={<SaveOutlined />}
            onClick={() => handleSave()}
            loading={saving}
          >
            保存
          </Button>
          
          <Button
            icon={<FileExcelOutlined />}
            onClick={handleExportExcel}
          >
            导出Excel
          </Button>
        </Space>
        
        {/* 统计信息 */}
        <Row gutter={24}>
          <Col span={6}>
            <Statistic title="总人数" value={statistics.total} suffix="人" />
          </Col>
          <Col span={6}>
            <Statistic title="已就业" value={statistics.employed} suffix="人" />
          </Col>
          <Col span={6}>
            <Statistic title="就业率" value={statistics.employmentRate} suffix="%" />
          </Col>
          <Col span={6}>
            <Statistic title="平均薪资" value={statistics.avgSalary} prefix="¥" />
          </Col>
        </Row>
      </Card>

      {/* 数据表格 */}
      <Card>
        <Table
          columns={columns}
          dataSource={dataSource}
          rowKey="key"
          loading={loading}
          scroll={{ x: 2800, y: 'calc(100vh - 400px)' }}
          pagination={false}
          size="small"
          bordered
        />
      </Card>

      {/* 导入确认弹窗 */}
      <Modal
        title="从班档案表导入学员"
        open={importModalVisible}
        onOk={handleConfirmImport}
        onCancel={() => setImportModalVisible(false)}
        width={600}
      >
        <p>
          已从班档案表获取到 <strong>{classFileStudents.length}</strong> 名学员数据。
        </p>
        <p>
          导入后将覆盖当前数据，学员的基本信息（姓名、性别、身份证号、学历、专业等）将自动填充。
        </p>
        <p style={{ color: '#ff4d4f' }}>
          注意：就业相关信息（入职时间、就业单位、薪资等）需要手动填写。
        </p>
      </Modal>
    </div>
  )
}

export default EmploymentDetailTable
