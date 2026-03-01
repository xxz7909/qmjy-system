//就业总结TAB
import React, { useState, useEffect } from 'react'
import {
  Card,
  Table,
  Button,
  Modal,
  Form,
  Input,
  Select,
  Space,
  message,
  Popconfirm,
  Row,
  Col,
  Statistic,
  Tag,
  Alert,
  InputNumber,
} from 'antd'
import {
  PlusOutlined,
  EditOutlined,
  DeleteOutlined,
  SearchOutlined,
  UserOutlined,
  DollarOutlined,
  CalendarOutlined,
  TeamOutlined,
  PercentageOutlined,
  AimOutlined,
} from '@ant-design/icons'
import { useCampusStore } from '@/stores/campusStore'
import { fetchClasses } from '@/services/configMaster'
import { autoCalculateClassSummary, fetchClassListByCampus } from '@/services/academic/campusClassEmploymentInfo'
import {
  fetchClassEmploymentSummaries,
  createClassEmploymentSummary,
  updateClassEmploymentSummary,
  deleteClassEmploymentSummary,
  deleteClassEmploymentSummaryByKey,
  upsertClassEmploymentSummary,
  type ClassEmploymentSummary as BackendClassEmploymentSummary,
  type BackendClassEmploymentSummaryRecord,
} from '@/services/classEmploymentSummary'
import dayjs from 'dayjs'

const { Option } = Select

// 班级就业总结数据类型
interface ClassEmploymentSummaryRecord {
  id: string
  classCode: string
  archiveCount: number
  needEmploymentCount: number
  targetEmploymentCount: number
  actualEmploymentCount: number
  targetEmploymentRate: number
  actualEmploymentRate: number
  targetNeedEmploymentRate: number
  actualNeedEmploymentRate: number
  targetAverageSalary: number
  actualAverageSalary: number
  campus: string
  year: number
  month: number
  notes: string
  createdAt?: string
  updatedAt?: string
}

// 表单数据类型
interface ClassEmploymentSummaryFormData {
  classCode: string
  archiveCount: number
  needEmploymentCount: number
  targetEmploymentCount: number
  actualEmploymentCount: number
  targetEmploymentRate: number
  actualEmploymentRate: number
  targetNeedEmploymentRate: number
  actualNeedEmploymentRate: number
  targetAverageSalary: number
  actualAverageSalary: number
  campus: string
  year: number
  month: number
  notes: string
}

const ClassEmploymentSummaryPage: React.FC = () => {
  const { currentCampus, setCampus, getAllCampuses, loadCampusesFromConfig } = useCampusStore()
  const [dataSource, setDataSource] = useState<ClassEmploymentSummaryRecord[]>([])
  const [backendData, setBackendData] = useState<BackendClassEmploymentSummary[]>([]) // 后端数据
  const [loading, setLoading] = useState(false)
  const [modalVisible, setModalVisible] = useState(false)
  const [editingRecord, setEditingRecord] = useState<ClassEmploymentSummaryRecord | null>(null)
  const [form] = Form.useForm<ClassEmploymentSummaryFormData>()
  const [searchText, setSearchText] = useState('')
  // 使用全局校区选择器的校区，如果没有则使用默认值
  const [selectedCampus, setSelectedCampus] = useState(
    currentCampus?.replace(/校区$/, '') || getAllCampuses()[0]?.name?.replace(/校区$/, '') || '盛邦',
  )
  const [campusOptions, setCampusOptions] = useState<string[]>(
    getAllCampuses().map((c) => c.name.replace(/校区$/, '')),
  )
  const [selectedYear, setSelectedYear] = useState(dayjs().year())
  const [selectedClass, setSelectedClass] = useState<string | undefined>(undefined) // 添加班级选择
  const [classList, setClassList] = useState<Array<{ name: string; id: string }>>([]) // 班级列表
  const [classListCampus, setClassListCampus] = useState<string>('') // 跟踪 classList 对应的校区

  // 监听全局校区选择器变化
  useEffect(() => {
    if (currentCampus) {
      const normalizedCampus = currentCampus.replace(/校区$/, '')
      if (normalizedCampus !== selectedCampus) {
        setSelectedCampus(normalizedCampus)
        // 校区变化时清空班级选择
        setSelectedClass(undefined)
      }
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [currentCampus])

  // 加载班级列表
  useEffect(() => {
    const loadClasses = async () => {
      // 动态拉取校区列表（config schema）
      try {
        await loadCampusesFromConfig()
        const campuses = useCampusStore.getState().getAllCampuses().map((c) => c.name.replace(/校区$/, ''))
        setCampusOptions(campuses)
        if (!campuses.includes(selectedCampus) && campuses.length > 0) {
          setSelectedCampus(campuses[0])
        }
      } catch (e) {
        console.warn('[就业总结] 拉取校区列表失败，使用本地缓存', e)
      }

      try {
        const campusName = selectedCampus.endsWith('校区') ? selectedCampus : `${selectedCampus}校区`
        // 优先从配置中心班级接口按校区获取
        let classes = []
        try {
          classes = await fetchClassListByCampus(campusName)
        } catch (err) {
          console.warn('[就业总结] 按校区获取班级列表失败，回退 fetchClasses', err)
        }
        if (!classes || classes.length === 0) {
          // 获取校区信息以获取校区代码，回退 configMaster
          const campusInfo = useCampusStore.getState().getCampusByName(campusName)
          const campusCode = campusInfo?.id || campusName.replace(/校区$/, '')
          classes = await fetchClasses({
            campus_code: campusCode,
            active: true,
          })
        }

        const classNames = classes.map((c: any) => ({
          name: c.class_name || c.name,
          id: (c.id || c.class_code || c.name)?.toString(),
        }))
        setClassList(classNames)
        setClassListCampus(campusName)  // 记录这个班级列表对应的校区
        console.log('[就业总结] 加载班级列表:', { campusName, classes: classNames })
        
        // 如果该校区没有配置班级，给用户提示
        if (classNames.length === 0) {
          console.warn(`[就业总结] 校区 "${campusName}" 在配置中心没有配置任何班级`)
        }
      } catch (error) {
        console.error('[就业总结] 加载班级列表失败:', error)
        setClassList([])  // 确保设置为空数组
        setClassListCampus('')  // 清空
      }
    }
    loadClasses()
  }, [selectedCampus])

  // 模拟数据
  const mockData: ClassEmploymentSummaryRecord[] = [
    {
      id: '1',
      classCode: 'Y32108班',
      archiveCount: 14,
      needEmploymentCount: 13,
      targetEmploymentCount: 13,
      actualEmploymentCount: 13,
      targetEmploymentRate: 100,
      actualEmploymentRate: 93,
      targetNeedEmploymentRate: 100,
      actualNeedEmploymentRate: 100,
      targetAverageSalary: 7000,
      actualAverageSalary: 7169.2,
      campus: '石美',
      year: 2024,
      month: 1,
      notes: '就业目标达成良好',
      createdAt: '2024-01-01',
      updatedAt: '2024-01-01',
    },
    {
      id: '2',
      classCode: 'Y32109班',
      archiveCount: 16,
      needEmploymentCount: 15,
      targetEmploymentCount: 15,
      actualEmploymentCount: 14,
      targetEmploymentRate: 100,
      actualEmploymentRate: 87.5,
      targetNeedEmploymentRate: 100,
      actualNeedEmploymentRate: 93.3,
      targetAverageSalary: 7500,
      actualAverageSalary: 7800,
      campus: '石美',
      year: 2024,
      month: 1,
      notes: '就业率略低于目标',
      createdAt: '2024-01-01',
      updatedAt: '2024-01-01',
    },
    {
      id: '3',
      classCode: 'Y32110班',
      archiveCount: 18,
      needEmploymentCount: 17,
      targetEmploymentCount: 17,
      actualEmploymentCount: 17,
      targetEmploymentRate: 100,
      actualEmploymentRate: 94.4,
      targetNeedEmploymentRate: 100,
      actualNeedEmploymentRate: 100,
      targetAverageSalary: 8000,
      actualAverageSalary: 8200,
      campus: '石美',
      year: 2024,
      month: 2,
      notes: '就业情况优秀',
      createdAt: '2024-01-01',
      updatedAt: '2024-01-01',
    },
  ]

  const normalizeRateToPercent = (rate?: number) => {
    if (rate === undefined || rate === null || Number.isNaN(rate)) return 0
    return rate <= 1 ? Number((rate * 100).toFixed(1)) : rate
  }

  // 将后端数据格式转换为前端数据格式
  const mapBackendToFrontend = (backendData: BackendClassEmploymentSummary): ClassEmploymentSummaryRecord => {
    // 只有真正有总结ID的才使用，否则使用带前缀的ID避免被误认为是总结ID
    const id = backendData.总结ID 
      ? backendData.总结ID.toString() 
      : `temp_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`
    return {
      id,
      classCode: backendData.班级名称,
      archiveCount: backendData.档案人数,
      needEmploymentCount: backendData.需就业人数,
      targetEmploymentCount: backendData.目标就业人数,
      actualEmploymentCount: backendData.实际就业人数,
      targetEmploymentRate: normalizeRateToPercent(backendData.目标就业率),
      actualEmploymentRate: normalizeRateToPercent(backendData.实际就业率),
      targetNeedEmploymentRate: normalizeRateToPercent(backendData.目标需就业率),
      actualNeedEmploymentRate: normalizeRateToPercent(backendData.实际需就业率),
      targetAverageSalary: backendData.目标平均薪资,
      actualAverageSalary: backendData.实际平均薪资,
      campus: backendData.校区.replace(/校区$/, '') || backendData.校区,
      year: backendData.年份,
      month: backendData.月份,
      notes: backendData.备注 || '',
      createdAt: backendData.创建时间 || dayjs().format('YYYY-MM-DD HH:mm:ss'),
      updatedAt: backendData.更新时间 || dayjs().format('YYYY-MM-DD HH:mm:ss'),
    }
  }

  // 从后端加载已保存的数据，并确保实际数据是最新的
  const loadDataFromBackend = async () => {
    if (!selectedCampus) {
      console.log('[就业总结] 校区未选择，跳过加载')
      return
    }

    setLoading(true)
    try {
      const campusName = selectedCampus.endsWith('校区') ? selectedCampus : `${selectedCampus}校区`
      
      // 从后端API获取已保存的数据
      const backendSummaries = await fetchClassEmploymentSummaries(campusName, {
        年份: selectedYear,
      })
      const backendFiltered = backendSummaries.filter(
        (item) =>
          item.校区 === campusName ||
          item.校区 === selectedCampus,
      )
      // 构建允许的班级名称集合，同时包含带"班"和不带"班"的版本
      // 重要：如果 classList 为空，说明该校区在配置中心不存在任何班级，应该不显示任何数据
      const allowedClasses = classList.length > 0 
        ? new Set(classList.flatMap((c) => {
            const nameWithoutBan = c.name.replace(/班$/, '')
            return [c.name, nameWithoutBan] // 同时匹配 "上帝小班" 和 "上帝小"
          }))
        : new Set<string>()  // 空集合，而不是 null，这样会过滤掉所有数据
      const backendScoped = backendFiltered.filter(
        (item) => {
          const className = item.班级名称 || ''
          const classNameWithoutBan = className.replace(/班$/, '')
          // 同时检查原名和去掉"班"后的名称
          return allowedClasses.has(className) || allowedClasses.has(classNameWithoutBan)
        },
      )
      
      console.log('[就业总结] 从后端获取的数据:', backendScoped)
      
      // 转换为前端数据格式
      const frontendData = backendScoped.map(mapBackendToFrontend).map((item) => ({
        ...item,
        needEmploymentCount: item.needEmploymentCount || 0,
        targetEmploymentCount: item.targetEmploymentCount || 0,
      }))
      
      // 获取已保存的班级名称列表（同时包含带"班"和不带"班"的版本）
      const savedClassNames = new Set(frontendData.flatMap(item => {
        const nameWithoutBan = item.classCode.replace(/班$/, '')
        return [item.classCode, nameWithoutBan]
      }))
      
      // 对于已保存的记录，重新计算实际数据以确保数据是最新的
      const allSummaryData: ClassEmploymentSummaryRecord[] = []
      
      for (const record of frontendData) {
        try {
          // 使用原始班级名称调用API，不再强制去掉"班"字
          const className = record.classCode
          // 重新计算实际数据（从最新的就业明细表）
          const latestSummaryData = await autoCalculateClassSummary(campusName, className, selectedYear)
          
          // 每次都使用auto-calculate的最新值
          const archiveCount = latestSummaryData.档案人数
          const needEmploymentCount = latestSummaryData.需就业人数
          const targetEmploymentCount = record.targetEmploymentCount ?? latestSummaryData.目标就业人数
          // 实时计算目标就业率：目标就业人数 / 档案人数
          const targetEmploymentRate = archiveCount > 0 
            ? Number(((targetEmploymentCount / archiveCount) * 100).toFixed(1))
            : 0
          // 实时计算目标需就业率：目标就业人数 / 需就业人数
          const targetNeedEmploymentRate = needEmploymentCount > 0 
            ? Number(((targetEmploymentCount / needEmploymentCount) * 100).toFixed(1))
            : 0
          // 实时计算实际需就业率：实际就业人数 / 需就业人数（保留1位小数）
          const actualNeedEmploymentRate = needEmploymentCount > 0
            ? Number(((latestSummaryData.实际就业人数 / needEmploymentCount) * 100).toFixed(1))
            : 0
          
          const updatedRecord: ClassEmploymentSummaryRecord = {
            ...record,
            // 实际数据从最新的就业明细表重新计算
            archiveCount,
            actualEmploymentCount: latestSummaryData.实际就业人数,
            actualEmploymentRate: normalizeRateToPercent(latestSummaryData.实际就业率),
            actualNeedEmploymentRate,  // 使用实时计算的值，保留1位小数
            actualAverageSalary: latestSummaryData.实际平均就业薪资,
            // 目标数据：保留用户在“就业总结”里手工设置的值，不要被 auto-calculate 覆盖
            //（否则会出现“目标平均薪资无法更改”的现象）
            needEmploymentCount,  // 需就业人数是实际数据，必须使用最新值
            targetEmploymentCount,
            targetEmploymentRate,  // 实时计算，不使用保存的值
            targetNeedEmploymentRate,  // 实时计算，不使用保存的值
            targetAverageSalary: record.targetAverageSalary ?? latestSummaryData.目标平均就业薪资,
            updatedAt: dayjs().format('YYYY-MM-DD HH:mm:ss'),
          }
          
          allSummaryData.push(updatedRecord)
          console.log(`[就业总结] 已更新班级 ${className} 的实际数据:`, updatedRecord)
        } catch (error) {
          console.warn(`[就业总结] 重新计算班级 ${record.classCode} 的实际数据失败，使用已保存的数据:`, error)
          // 如果重新计算失败，使用已保存的数据
          allSummaryData.push(record)
        }
      }
      
      // 对于没有保存数据的班级，使用自动计算创建默认记录
      for (const cls of classList) {
        const className = cls.name
        const classNameWithoutBan = cls.name.replace(/班$/, '')
        // 检查是否已存在（同时检查带"班"和不带"班"的版本）
        if (!savedClassNames.has(className) && !savedClassNames.has(classNameWithoutBan)) {
          try {
            const summaryData = await autoCalculateClassSummary(campusName, className, selectedYear)
            
            // 计算各项指标
            const archiveCount = summaryData.档案人数
            const needEmploymentCount = summaryData.需就业人数
            const targetEmploymentCount = summaryData.目标就业人数
            // 目标就业率：目标就业人数 / 档案人数
            const targetEmploymentRate = archiveCount > 0
              ? Number(((targetEmploymentCount / archiveCount) * 100).toFixed(1))
              : 0
            // 目标需就业率：目标就业人数 / 需就业人数
            const targetNeedEmploymentRate = needEmploymentCount > 0
              ? Number(((targetEmploymentCount / needEmploymentCount) * 100).toFixed(1))
              : 0
            // 实际需就业率：实际就业人数 / 需就业人数（保留1位小数）
            const actualNeedEmploymentRate = needEmploymentCount > 0
              ? Number(((summaryData.实际就业人数 / needEmploymentCount) * 100).toFixed(1))
              : 0
            
            // 创建默认记录（实际数据和默认目标数据都从后端计算获取）
            const record: ClassEmploymentSummaryRecord = {
              id: `${campusName}-${className}-${Date.now()}`,
              classCode: className,
              archiveCount,
              actualEmploymentCount: summaryData.实际就业人数,
              actualEmploymentRate: normalizeRateToPercent(summaryData.实际就业率),
              actualNeedEmploymentRate,  // 使用计算的值，保留1位小数
              actualAverageSalary: summaryData.实际平均就业薪资,
              needEmploymentCount,
              targetEmploymentCount,
              targetEmploymentRate,  // 使用计算的值
              targetNeedEmploymentRate,  // 使用计算的值
              targetAverageSalary: summaryData.目标平均就业薪资,
              campus: campusName,  // 使用带"校区"后缀的完整名称
              year: selectedYear,
              month: dayjs().month() + 1,
              notes: '自动计算生成',
              createdAt: dayjs().format('YYYY-MM-DD HH:mm:ss'),
              updatedAt: dayjs().format('YYYY-MM-DD HH:mm:ss'),
            }
            
            allSummaryData.push(record)
            console.log(`[就业总结] 为班级 ${className} 创建默认记录:`, record)
          } catch (error) {
            console.error(`[就业总结] 计算班级 ${className} 的数据失败:`, error)
          }
        }
      }
      
      // 自动保存所有计算出的数据到后端，并更新本地记录的ID
      let savedCount = 0
      for (let i = 0; i < allSummaryData.length; i++) {
        const record = allSummaryData[i]
        try {
          // 如果 id 不是纯数字，生成一个新的数字 ID
          const recordId = !isNaN(Number(record.id)) ? record.id : Date.now().toString() + i
          
          // 转换为后端格式
          const backendRecord: BackendClassEmploymentSummaryRecord = {
            id: recordId,
            classCode: record.classCode,
            campus: record.campus,
            archiveCount: record.archiveCount,
            needEmploymentCount: record.needEmploymentCount,
            targetEmploymentCount: record.targetEmploymentCount,
            actualEmploymentCount: record.actualEmploymentCount,
            targetEmploymentRate: record.targetEmploymentRate,
            actualEmploymentRate: record.actualEmploymentRate,
            targetNeedEmploymentRate: record.targetNeedEmploymentRate,
            actualNeedEmploymentRate: record.actualNeedEmploymentRate,
            targetAverageSalary: record.targetAverageSalary,
            actualAverageSalary: record.actualAverageSalary,
            salaryOverTenThousand: 0, // 暂时设为0，后续可从就业明细计算
            year: record.year,
            month: record.month,
            notes: record.notes,
            createdAt: record.createdAt,
            updatedAt: record.updatedAt,
          }
          
          const savedResult = await upsertClassEmploymentSummary(backendRecord)
          savedCount++
          
          // 更新本地记录的ID（使用后端返回的真实总结ID）
          const realId = savedResult.总结ID ? savedResult.总结ID.toString() : recordId
          allSummaryData[i] = {
            ...record,
            id: realId,
          }
          console.log(`[就业总结] 已保存班级 ${record.classCode} 到后端，真实ID: ${realId}`)
        } catch (error) {
          console.error(`[就业总结] 保存班级 ${record.classCode} 到后端失败:`, error)
        }
      }
      
      // 更新数据源
      setDataSource(allSummaryData)
      setBackendData(backendSummaries)
      
      // 同时保存到localStorage作为备份
      localStorage.setItem('class_employment_summary_data', JSON.stringify(allSummaryData))
      
      console.log('[就业总结] 从后端加载完成，共', allSummaryData.length, '条记录，已保存', savedCount, '条到后端')
      if (allSummaryData.length > 0) {
        message.success(`已加载 ${allSummaryData.length} 个班级的就业总结数据，已保存 ${savedCount} 条到后端`)
      }
    } catch (error) {
      console.error('[就业总结] 从后端加载数据失败:', error)
      message.warning('从后端加载数据失败，尝试从本地加载')
      loadDataFromLocalStorage()
    } finally {
      setLoading(false)
    }
  }

  // 从localStorage加载数据（备用方案）
  const loadDataFromLocalStorage = () => {
    try {
      const savedDataStr = localStorage.getItem('class_employment_summary_data')
      if (savedDataStr) {
        try {
          const savedData = JSON.parse(savedDataStr)
          if (Array.isArray(savedData) && savedData.length > 0) {
            setDataSource(savedData)
            console.log('[就业总结] 从 localStorage 加载数据:', savedData.length, '条', savedData)
            return
          }
        } catch (e) {
          console.warn('[就业总结] 解析 localStorage 数据失败:', e)
        }
      }
      // 如果没有保存的数据，使用模拟数据
      setDataSource(mockData)
      console.log('[就业总结] 使用模拟数据:', mockData.length, '条')
    } catch (error) {
      console.error('[就业总结] 加载数据失败:', error)
      setDataSource(mockData)
    }
  }

  // 加载数据
  const loadData = () => {
    loadDataFromLocalStorage()
  }

  // 初始化数据 - 当校区、年份或班级列表变化时，自动从后端加载
  // 关键：只有当 classListCampus 与 selectedCampus 匹配时才加载，避免使用旧校区的班级列表
  useEffect(() => {
    const campusName = selectedCampus.endsWith('校区') ? selectedCampus : `${selectedCampus}校区`
    // 确保 classList 已经是当前校区的数据
    if (selectedCampus && classListCampus === campusName) {
      console.log('[就业总结] 校区和班级列表匹配，开始加载数据:', { selectedCampus, classListCampus, classCount: classList.length })
      loadDataFromBackend()
    } else if (selectedCampus && classListCampus && classListCampus !== campusName) {
      console.log('[就业总结] 等待班级列表更新...', { selectedCampus, classListCampus })
    } else if (!selectedCampus) {
      loadData()
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [selectedCampus, selectedYear, classListCampus])

  // 监听 localStorage 变化（当其他标签页更新数据时）
  useEffect(() => {
    const handleStorageChange = (e: StorageEvent) => {
      if (e.key === 'class_employment_summary_data') {
        console.log('[就业总结] 检测到 localStorage 数据变化，重新加载')
        loadData()
      }
    }
    window.addEventListener('storage', handleStorageChange)
    return () => {
      window.removeEventListener('storage', handleStorageChange)
    }
  }, [])

  // 监听自定义事件（当同一窗口内更新数据时）
  useEffect(() => {
    const handleEmploymentSummaryUpdated = (e: CustomEvent) => {
      console.log('[就业总结] 检测到就业总结数据更新事件，重新加载')
      loadData()
    }
    window.addEventListener(
      'employmentSummaryUpdated',
      handleEmploymentSummaryUpdated as EventListener,
    )
    return () => {
      window.removeEventListener(
        'employmentSummaryUpdated',
        handleEmploymentSummaryUpdated as EventListener,
      )
    }
  }, [])

  // 表格列定义
  const columns = [
    {
      title: '班级',
      dataIndex: 'classCode',
      key: 'classCode',
      width: 120,
      align: 'center' as const,
      render: (classCode: string) => <Tag color="purple">{classCode}</Tag>,
    },
    {
      title: '档案人数',
      dataIndex: 'archiveCount',
      key: 'archiveCount',
      width: 100,
      align: 'center' as const,
      render: (count: number) => `${count}人`,
    },
    {
      title: '需就业人数',
      dataIndex: 'needEmploymentCount',
      key: 'needEmploymentCount',
      width: 120,
      align: 'center' as const,
      render: (count: number) => `${count}人`,
    },
    {
      title: '目标就业人数',
      dataIndex: 'targetEmploymentCount',
      key: 'targetEmploymentCount',
      width: 120,
      align: 'center' as const,
      render: (count: number) => `${count}人`,
    },
    {
      title: '实际就业人数',
      dataIndex: 'actualEmploymentCount',
      key: 'actualEmploymentCount',
      width: 120,
      align: 'center' as const,
      render: (count: number) => `${count}人`,
    },
    {
      title: '目标就业率',
      dataIndex: 'targetEmploymentRate',
      key: 'targetEmploymentRate',
      width: 120,
      align: 'center' as const,
      render: (rate: number) => <Tag color="blue">{rate}%</Tag>,
    },
    {
      title: '实际就业率',
      dataIndex: 'actualEmploymentRate',
      key: 'actualEmploymentRate',
      width: 120,
      align: 'center' as const,
      render: (rate: number, record: ClassEmploymentSummaryRecord) => {
        const isAchieved = rate >= record.targetEmploymentRate
        return <Tag color={isAchieved ? 'green' : 'red'}>{rate}%</Tag>
      },
    },
    {
      title: '目标需就业率',
      dataIndex: 'targetNeedEmploymentRate',
      key: 'targetNeedEmploymentRate',
      width: 140,
      align: 'center' as const,
      render: (rate: number) => <Tag color="blue">{rate}%</Tag>,
    },
    {
      title: '实际需就业率',
      dataIndex: 'actualNeedEmploymentRate',
      key: 'actualNeedEmploymentRate',
      width: 140,
      align: 'center' as const,
      render: (rate: number, record: ClassEmploymentSummaryRecord) => {
        const isAchieved = rate >= record.targetNeedEmploymentRate
        return <Tag color={isAchieved ? 'green' : 'red'}>{rate}%</Tag>
      },
    },
    {
      title: '目标平均薪资',
      dataIndex: 'targetAverageSalary',
      key: 'targetAverageSalary',
      width: 140,
      align: 'center' as const,
      render: (salary: number) => `¥${salary.toLocaleString()}`,
    },
    {
      title: '实际平均薪资',
      dataIndex: 'actualAverageSalary',
      key: 'actualAverageSalary',
      width: 140,
      align: 'center' as const,
      render: (salary: number, record: ClassEmploymentSummaryRecord) => {
        const isAchieved = salary >= record.targetAverageSalary
        return (
          <span style={{ color: isAchieved ? '#52c41a' : '#ff4d4f' }}>
            ¥{salary.toLocaleString()}
          </span>
        )
      },
    },
    {
      title: '操作',
      key: 'action',
      width: 120,
      align: 'center' as const,
      fixed: 'right' as const,
      render: (_, record: ClassEmploymentSummaryRecord) => (
        <Space>
          <Button
            type="link"
            icon={<EditOutlined />}
            onClick={() => handleEdit(record)}
            size="small"
          >
            编辑
          </Button>
          <Popconfirm
            title="确定要删除这条记录吗？"
            onConfirm={() => handleDelete(record.id)}
            okText="确定"
            cancelText="取消"
          >
            <Button type="link" icon={<DeleteOutlined />} danger size="small">
              删除
            </Button>
          </Popconfirm>
        </Space>
      ),
    },
  ]

  // 统计数据 - 根据校区、年份和班级过滤
  const filteredData = dataSource.filter((item) => {
    const matchCampus = item.campus === selectedCampus || item.campus === `${selectedCampus}校区`
    const matchYear = item.year === selectedYear
    // 如果选择了班级，则过滤班级；否则显示所有班级
    // 匹配逻辑：classCode可能是"Y32"、"Y32班"等格式
    let matchClass = true
    if (selectedClass) {
      const normalizedClassCode = item.classCode.replace(/班$/, '') // 移除"班"后缀
      const normalizedSelectedClass = selectedClass.replace(/班$/, '') // 移除"班"后缀
      matchClass = normalizedClassCode === normalizedSelectedClass || 
                   item.classCode === selectedClass || 
                   item.classCode === `${selectedClass}班`
    }
    return matchCampus && matchYear && matchClass
  })

  const totalActualEmploymentCount = filteredData.reduce(
    (sum, item) => sum + item.actualEmploymentCount,
    0,
  )
  const totalNeedEmploymentCount = filteredData.reduce(
    (sum, item) => sum + item.needEmploymentCount,
    0,
  )

  const statistics = {
    totalClasses: filteredData.length,
    totalArchiveCount: filteredData.reduce((sum, item) => sum + item.archiveCount, 0),
    totalNeedEmploymentCount: totalNeedEmploymentCount,
    totalTargetEmploymentCount: filteredData.reduce(
      (sum, item) => sum + item.targetEmploymentCount,
      0,
    ),
    totalActualEmploymentCount: totalActualEmploymentCount,
    averageTargetEmploymentRate:
      filteredData.length > 0
        ? Math.round(
            filteredData.reduce((sum, item) => sum + item.targetEmploymentRate, 0) /
              filteredData.length,
          )
        : 0,
    // 平均实际就业率 = 实际就业总人数 / 需就业总人数
    // 注意：这里不是简单平均每个班的“实际就业率”，而是按人数加权后的总体比例
    averageActualEmploymentRate:
      totalNeedEmploymentCount > 0
        ? Math.round((totalActualEmploymentCount / totalNeedEmploymentCount) * 100)
        : 0,
    averageTargetNeedEmploymentRate:
      filteredData.length > 0
        ? Math.round(
            filteredData.reduce((sum, item) => sum + item.targetNeedEmploymentRate, 0) /
              filteredData.length,
          )
        : 0,
    averageActualNeedEmploymentRate:
      filteredData.length > 0
        ? Math.round(
            filteredData.reduce((sum, item) => sum + item.actualNeedEmploymentRate, 0) /
              filteredData.length,
          )
        : 0,
    averageTargetSalary:
      filteredData.length > 0
        ? Math.round(
            filteredData.reduce((sum, item) => sum + item.targetAverageSalary, 0) /
              filteredData.length,
          )
        : 0,
    averageActualSalary:
      filteredData.length > 0
        ? Math.round(
            filteredData.reduce((sum, item) => sum + item.actualAverageSalary, 0) /
              filteredData.length,
          )
        : 0,
  }

  // 处理添加
  const handleAdd = () => {
    setEditingRecord(null)
    form.resetFields()
    // 确保校区名称带"校区"后缀
    const campusName = selectedCampus.endsWith('校区') ? selectedCampus : `${selectedCampus}校区`
    form.setFieldsValue({
      campus: campusName,
      year: selectedYear,
      targetEmploymentRate: 100,
      targetNeedEmploymentRate: 100,
    })
    setModalVisible(true)
  }

  // 处理编辑
  const handleEdit = async (record: ClassEmploymentSummaryRecord) => {
    setEditingRecord(record)
    
    // 尝试从后端重新获取实际数据
    try {
      const campusName = selectedCampus.endsWith('校区') ? selectedCampus : `${selectedCampus}校区`
      // 使用原始班级名称调用API
      const classCode = record.classCode
      const summaryData = await autoCalculateClassSummary(campusName, classCode, selectedYear)
      
      // 更新实际数据，保留目标数据
      form.setFieldsValue({
        ...record,
        // 实际数据从后端获取
        archiveCount: summaryData.档案人数,
        actualEmploymentCount: summaryData.实际就业人数,
        actualEmploymentRate: normalizeRateToPercent(summaryData.实际就业率),
        actualNeedEmploymentRate: normalizeRateToPercent(summaryData.实际需就业率),
        actualAverageSalary: summaryData.实际平均就业薪资,
        // 目标数据保留用户已填写的值
      })
      console.log('[就业总结] 编辑时已更新实际数据:', summaryData)
    } catch (error) {
      console.warn('[就业总结] 编辑时获取实际数据失败，使用已有数据:', error)
      form.setFieldsValue({
        ...record,
      })
    }
    
    setModalVisible(true)
  }

  // 保存数据到 localStorage
  const saveDataToStorage = (data: ClassEmploymentSummaryRecord[]) => {
    try {
      localStorage.setItem('class_employment_summary_data', JSON.stringify(data))
      console.log('[就业总结] 数据已保存到 localStorage:', data.length, '条')
    } catch (error) {
      console.error('[就业总结] 保存数据到 localStorage 失败:', error)
    }
  }

  // 处理删除 - 使用业务键从后端删除，避免ID不一致问题
  const handleDelete = async (id: string) => {
    try {
      // 找到要删除的记录
      const recordToDelete = dataSource.find((item) => item.id === id)
      
      if (recordToDelete) {
        // 使用业务键删除（校区+班级名称+年份+月份），避免ID不一致问题
        const campusName = recordToDelete.campus.endsWith('校区') 
          ? recordToDelete.campus 
          : `${recordToDelete.campus}校区`
        
        try {
          await deleteClassEmploymentSummaryByKey(
            campusName,
            recordToDelete.classCode,
            recordToDelete.year,
            recordToDelete.month
          )
          console.log('[就业总结] 后端删除成功:', recordToDelete.classCode)
        } catch (deleteError) {
          // 如果按业务键删除失败，可能是记录本身就不存在于后端，继续删除本地数据
          console.warn('[就业总结] 后端删除失败（可能记录不存在），继续删除本地数据:', deleteError)
        }
        
        // 更新后端数据状态
        const updatedBackendData = backendData.filter((item) => 
          !(item.校区.replace(/校区$/, '') === recordToDelete.campus.replace(/校区$/, '') &&
            item.班级名称 === recordToDelete.classCode &&
            item.年份 === recordToDelete.year &&
            item.月份 === recordToDelete.month)
        )
        setBackendData(updatedBackendData)
      }
      
      // 从本地数据中删除
      const updatedData = dataSource.filter((item) => item.id !== id)
      setDataSource(updatedData)
      saveDataToStorage(updatedData)
      message.success('删除成功')
    } catch (error) {
      console.error('[就业总结] 删除失败:', error)
      message.error('删除失败，请重试')
    }
  }

  // 处理保存 - 保存到后端数据库
  const handleSave = async () => {
    try {
      const values = await form.validateFields()
      const campusName = selectedCampus.endsWith('校区') ? selectedCampus : `${selectedCampus}校区`
      
      // 从后端重新获取实际数据
      let actualData = {
        archiveCount: 0,
        actualEmploymentCount: 0,
        actualEmploymentRate: 0,
        actualNeedEmploymentRate: 0,
        actualAverageSalary: 0,
      }
      
      if (values.classCode) {
        try {
          const summaryData = await autoCalculateClassSummary(campusName, values.classCode, selectedYear)
          actualData = {
            archiveCount: summaryData.档案人数,
            actualEmploymentCount: summaryData.实际就业人数,
            actualEmploymentRate: normalizeRateToPercent(summaryData.实际就业率),
            actualNeedEmploymentRate: normalizeRateToPercent(summaryData.实际需就业率),
            actualAverageSalary: summaryData.实际平均就业薪资,
          }
          console.log('[就业总结] 重新计算实际数据:', actualData)
        } catch (error) {
          console.warn('[就业总结] 重新计算实际数据失败:', error)
          // 如果编辑时已有数据，使用已有数据
          if (editingRecord) {
            actualData = {
              archiveCount: editingRecord.archiveCount,
              actualEmploymentCount: editingRecord.actualEmploymentCount,
              actualEmploymentRate: editingRecord.actualEmploymentRate,
              actualNeedEmploymentRate: editingRecord.actualNeedEmploymentRate,
              actualAverageSalary: editingRecord.actualAverageSalary,
            }
          }
        }
      }

      // 统一使用 upsert 接口，基于业务键（校区+班级名称+年份+月份）进行创建或更新
      // 这样不依赖数据库ID，避免前后端ID不一致的问题
      const upsertData: BackendClassEmploymentSummaryRecord = {
        id: editingRecord?.id || `temp_${Date.now()}`,
        // classCode: values.classCode.replace(/班$/, ''),
        classCode: values.classCode,
        campus: campusName,
        archiveCount: actualData.archiveCount,
        needEmploymentCount: values.needEmploymentCount,
        targetEmploymentCount: values.targetEmploymentCount,
        actualEmploymentCount: actualData.actualEmploymentCount,
        targetEmploymentRate: values.targetEmploymentRate,
        actualEmploymentRate: actualData.actualEmploymentRate,
        targetNeedEmploymentRate: values.targetNeedEmploymentRate,
        actualNeedEmploymentRate: actualData.actualNeedEmploymentRate,
        targetAverageSalary: values.targetAverageSalary,
        actualAverageSalary: actualData.actualAverageSalary,
        year: values.year,
        month: values.month,
        notes: values.notes || '',
      }
      
      // 使用 upsert 接口（PUT /class-employment-summary），基于业务键自动创建或更新
      const saved = await upsertClassEmploymentSummary(upsertData)
      console.log('[就业总结] 后端保存成功:', saved)
      
      // 将后端返回的数据转换为前端格式
      const savedRecord = mapBackendToFrontend(saved)
      
      if (editingRecord) {
        // 编辑模式：更新现有记录
        const updatedData = dataSource.map((item) =>
          item.id === editingRecord.id ? savedRecord : item,
        )
        setDataSource(updatedData)
        saveDataToStorage(updatedData)
        message.success('更新成功（已保存到后端）')
      } else {
        // 新增模式：添加新记录
        const updatedData = [...dataSource, savedRecord]
        setDataSource(updatedData)
        saveDataToStorage(updatedData)
        message.success('添加成功（已保存到后端）')
      }

      setModalVisible(false)
      form.resetFields()
      
      // 重新加载数据以确保显示最新数据
      await loadDataFromBackend()
      
      // 重新从后端加载数据以确保同步
      await loadDataFromBackend()
    } catch (error) {
      console.error('保存失败:', error)
      message.error('保存失败，请重试')
    }
  }

  // 处理校区变化
  const handleCampusChange = (campus: string) => {
    setSelectedCampus(campus)
    // 同步到全局store（添加"校区"后缀）
    const campusWithSuffix = campus.endsWith('校区') ? campus : `${campus}校区`
    setCampus(campusWithSuffix)
  }

  // 处理年份变化
  const handleYearChange = (year: number) => {
    setSelectedYear(year)
  }

  // 处理搜索
  const handleSearch = (value: string) => {
    setSearchText(value)
  }

  // 过滤数据
  const finalFilteredData = filteredData.filter(
    (item) =>
      item.classCode.toLowerCase().includes(searchText.toLowerCase()) ||
      item.notes.toLowerCase().includes(searchText.toLowerCase()),
  )

  return (
    <div style={{ padding: 24 }}>
      <Card>
        {/* 筛选条件 */}
        <div
          style={{
            marginBottom: 16,
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
          }}
        >
          <Space>
        <span>校区：</span>
        <Select value={selectedCampus} onChange={handleCampusChange} style={{ width: 140 }} showSearch>
          {campusOptions.map((c) => (
            <Option key={c} value={c}>
              {c}
            </Option>
          ))}
        </Select>

            <span>年份：</span>
            <Select value={selectedYear} onChange={handleYearChange} style={{ width: 120 }}>
              {Array.from({ length: 5 }, (_, i) => {
                const year = dayjs().year() - 2 + i
                return (
                  <Option key={year} value={year}>
                    {year}年
                  </Option>
                )
              })}
            </Select>

            <span>班级：</span>
            <Select 
              value={selectedClass} 
              onChange={setSelectedClass} 
              style={{ width: 150 }}
              allowClear
              placeholder="全部班级"
            >
              {classList.map(cls => (
                <Option key={cls.id} value={cls.name}>
                  {cls.name}
                </Option>
              ))}
            </Select>
          </Space>

          <Input.Search
            placeholder="搜索班级或备注"
            style={{ width: 300 }}
            onSearch={handleSearch}
            allowClear
          />
        </div>

        {/* 统计信息 */}
        <Row gutter={16} style={{ marginBottom: 24 }}>
          <Col span={6}>
            <Statistic
              title="班级总数"
              value={statistics.totalClasses}
              suffix="个"
              prefix={<TeamOutlined />}
            />
          </Col>
          <Col span={6}>
            <Statistic
              title="档案总人数"
              value={statistics.totalArchiveCount}
              suffix="人"
              prefix={<UserOutlined />}
            />
          </Col>
          <Col span={6}>
            <Statistic
              title="需就业总人数"
              value={statistics.totalNeedEmploymentCount}
              suffix="人"
              prefix={<AimOutlined />}
              valueStyle={{ color: '#faad14' }}
            />
          </Col>
          <Col span={6}>
            <Statistic
              title="实际就业总人数"
              value={statistics.totalActualEmploymentCount}
              suffix="人"
              prefix={<TeamOutlined />}
              valueStyle={{ color: '#52c41a' }}
            />
          </Col>
        </Row>

        <Row gutter={16} style={{ marginBottom: 24 }}>
          <Col span={6}>
            <Statistic
              title="平均目标就业率"
              value={statistics.averageTargetEmploymentRate}
              suffix="%"
              prefix={<PercentageOutlined />}
              valueStyle={{ color: '#1890ff' }}
            />
          </Col>
          <Col span={6}>
            <Statistic
              title="平均实际就业率"
              value={statistics.averageActualEmploymentRate}
              suffix="%"
              prefix={<PercentageOutlined />}
              valueStyle={{ color: '#52c41a' }}
            />
          </Col>
          <Col span={6}>
            <Statistic
              title="平均目标薪资"
              value={statistics.averageTargetSalary}
              prefix={<DollarOutlined />}
              valueStyle={{ color: '#1890ff' }}
            />
          </Col>
          <Col span={6}>
            <Statistic
              title="平均实际薪资"
              value={statistics.averageActualSalary}
              prefix={<DollarOutlined />}
              valueStyle={{ color: '#52c41a' }}
            />
          </Col>
        </Row>

        {/* 操作按钮 */}
        <div style={{ marginBottom: 16, display: 'flex', justifyContent: 'space-between' }}>
          <Space>
            <Button 
              type="default" 
              onClick={loadDataFromBackend}
              loading={loading}
            >
              刷新数据（从后端自动计算）
            </Button>
            <Button type="primary" icon={<PlusOutlined />} onClick={handleAdd}>
              添加班级就业总结
            </Button>
          </Space>
        </div>

        {/* 数据表格 */}
        <Table
          columns={columns}
          dataSource={finalFilteredData}
          rowKey="id"
          loading={loading}
          scroll={{ x: 1600 }}
          pagination={{
            defaultPageSize: 20,
            showSizeChanger: true,
            showQuickJumper: true,
            showTotal: (total, range) => `第 ${range[0]}-${range[1]} 条/共 ${total} 条`,
          }}
          bordered
          size="small"
        />

        {/* 说明信息 */}
        <Alert
          message="说明"
          description="此表记录各班级的就业总结数据，包括就业人数、就业率和薪资情况。绿色表示达标，红色表示未达标。"
          type="info"
          showIcon
          style={{ marginTop: 16 }}
        />
      </Card>

      {/* 添加/编辑模态框 */}
      <Modal
        title={editingRecord ? '编辑班级就业总结' : '添加班级就业总结'}
        open={modalVisible}
        onOk={handleSave}
        onCancel={() => {
          setModalVisible(false)
          form.resetFields()
        }}
        width={800}
        destroyOnHidden
      >
        <Form
          form={form}
          layout="vertical"
          initialValues={{
            campus: selectedCampus.endsWith('校区') ? selectedCampus : `${selectedCampus}校区`,
            year: selectedYear,
            targetEmploymentRate: 100,
            targetNeedEmploymentRate: 100,
          }}
        >
          <Row gutter={16}>
            <Col span={12}>
              <Form.Item
                name="classCode"
                label="班级"
                rules={[{ required: true, message: '请选择班级' }]}
              >
                <Select 
                  placeholder="请选择班级" 
                  showSearch
                  disabled={!!editingRecord} // 编辑时禁用班级选择
                  onChange={async (value) => {
                    // 当选择班级时，自动从后端获取实际数据（仅新增时）
                    if (value && !editingRecord) {
                      try {
                        const campusName = selectedCampus.endsWith('校区') ? selectedCampus : `${selectedCampus}校区`
                        const summaryData = await autoCalculateClassSummary(campusName, value, selectedYear)
                        
                        // 自动填充实际数据字段
                        form.setFieldsValue({
                          archiveCount: summaryData.档案人数,
                          actualEmploymentCount: summaryData.实际就业人数,
                          actualEmploymentRate: normalizeRateToPercent(summaryData.实际就业率),
                          actualNeedEmploymentRate: normalizeRateToPercent(summaryData.实际需就业率),
                          actualAverageSalary: summaryData.实际平均就业薪资,
                          // 如果目标字段为空，使用计算值作为默认值
                          needEmploymentCount: form.getFieldValue('needEmploymentCount') || summaryData.需就业人数,
                          targetEmploymentCount: form.getFieldValue('targetEmploymentCount') || summaryData.目标就业人数,
                          targetAverageSalary: form.getFieldValue('targetAverageSalary') || summaryData.目标平均就业薪资,
                        })
                        message.success('已自动加载该班级的实际数据')
                      } catch (error) {
                        console.error('[就业总结] 自动加载班级数据失败:', error)
                        message.warning('自动加载数据失败，请手动填写')
                      }
                    }
                  }}
                >
                  {classList.map(cls => (
                    <Option key={cls.id} value={cls.name}>
                      {cls.name}
                    </Option>
                  ))}
                </Select>
              </Form.Item>
            </Col>
            <Col span={12}>
              <Form.Item
                name="campus"
                label="校区"
                rules={[{ required: true, message: '请选择校区' }]}
              >
                <Select>
                  {campusOptions.map(campus => (
                    <Option key={campus} value={campus}>{campus}</Option>
                  ))}
                </Select>
              </Form.Item>
            </Col>
          </Row>

          <Row gutter={16}>
            <Col span={8}>
              <Form.Item
                name="archiveCount"
                label="档案人数（自动计算）"
              >
                <InputNumber
                  placeholder="自动从后端计算"
                  min={0}
                  style={{ width: '100%' }}
                  addonAfter="人"
                  disabled
                />
              </Form.Item>
            </Col>
            <Col span={8}>
              <Form.Item
                name="needEmploymentCount"
                label="需就业人数"
                rules={[{ required: true, message: '请输入需就业人数' }]}
              >
                <InputNumber
                  placeholder="请输入需就业人数"
                  min={0}
                  style={{ width: '100%' }}
                  addonAfter="人"
                />
              </Form.Item>
            </Col>
            <Col span={8}>
              <Form.Item
                name="targetEmploymentCount"
                label="目标就业人数"
                rules={[{ required: true, message: '请输入目标就业人数' }]}
              >
                <InputNumber
                  placeholder="请输入目标就业人数"
                  min={0}
                  style={{ width: '100%' }}
                  addonAfter="人"
                />
              </Form.Item>
            </Col>
          </Row>

          <Row gutter={16}>
            <Col span={8}>
              <Form.Item
                name="actualEmploymentCount"
                label="实际就业人数（自动计算）"
              >
                <InputNumber
                  placeholder="自动从后端计算"
                  min={0}
                  style={{ width: '100%' }}
                  addonAfter="人"
                  disabled
                />
              </Form.Item>
            </Col>
            <Col span={8}>
              <Form.Item
                name="targetEmploymentRate"
                label="目标就业率"
                rules={[{ required: true, message: '请输入目标就业率' }]}
              >
                <InputNumber
                  placeholder="请输入目标就业率"
                  min={0}
                  max={100}
                  style={{ width: '100%' }}
                  addonAfter="%"
                />
              </Form.Item>
            </Col>
            <Col span={8}>
              <Form.Item
                name="actualEmploymentRate"
                label="实际就业率（自动计算）"
              >
                <InputNumber
                  placeholder="自动从后端计算"
                  min={0}
                  max={100}
                  style={{ width: '100%' }}
                  addonAfter="%"
                  disabled
                />
              </Form.Item>
            </Col>
          </Row>

          <Row gutter={16}>
            <Col span={8}>
              <Form.Item
                name="targetNeedEmploymentRate"
                label="目标需就业率"
                rules={[{ required: true, message: '请输入目标需就业率' }]}
              >
                <InputNumber
                  placeholder="请输入目标需就业率"
                  min={0}
                  max={100}
                  style={{ width: '100%' }}
                  addonAfter="%"
                />
              </Form.Item>
            </Col>
            <Col span={8}>
              <Form.Item
                name="actualNeedEmploymentRate"
                label="实际需就业率（自动计算）"
              >
                <InputNumber
                  placeholder="自动从后端计算"
                  min={0}
                  max={100}
                  style={{ width: '100%' }}
                  addonAfter="%"
                  disabled
                />
              </Form.Item>
            </Col>
            <Col span={8}>
              <Form.Item
                name="year"
                label="年份"
                rules={[{ required: true, message: '请选择年份' }]}
              >
                <Select>
                  {Array.from({ length: 5 }, (_, i) => {
                    const year = dayjs().year() - 2 + i
                    return (
                      <Option key={year} value={year}>
                        {year}年
                      </Option>
                    )
                  })}
                </Select>
              </Form.Item>
            </Col>
          </Row>

          <Row gutter={16}>
            <Col span={12}>
              <Form.Item
                name="targetAverageSalary"
                label="目标平均薪资"
                rules={[{ required: true, message: '请输入目标平均薪资' }]}
              >
                <InputNumber
                  placeholder="请输入目标平均薪资"
                  min={0}
                  style={{ width: '100%' }}
                  addonBefore="¥"
                />
              </Form.Item>
            </Col>
            <Col span={12}>
              <Form.Item
                name="actualAverageSalary"
                label="实际平均薪资（自动计算）"
              >
                <InputNumber
                  placeholder="自动从后端计算"
                  min={0}
                  style={{ width: '100%' }}
                  addonBefore="¥"
                  disabled
                />
              </Form.Item>
            </Col>
          </Row>

          <Form.Item name="month" label="月份" rules={[{ required: true, message: '请选择月份' }]}>
            <Select>
              {Array.from({ length: 12 }, (_, i) => (
                <Option key={i + 1} value={i + 1}>
                  {i + 1}月
                </Option>
              ))}
            </Select>
          </Form.Item>

          <Form.Item name="notes" label="备注">
            <Input.TextArea placeholder="请输入备注信息" rows={3} />
          </Form.Item>
        </Form>
      </Modal>
    </div>
  )
}

export default ClassEmploymentSummaryPage

