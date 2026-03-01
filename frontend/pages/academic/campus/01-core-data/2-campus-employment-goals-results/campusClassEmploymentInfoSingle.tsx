// 二级-校长表格02QMJY-XS-003 XX校区学术部就业目标与结果汇总表
// 清美教育（盛邦校区）Y32班就业信息表
import React, { useState, useEffect } from 'react';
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
  InputNumber,
  Typography,
  DatePicker
} from 'antd';
import { 
  PlusOutlined, 
  EditOutlined, 
  DeleteOutlined, 
  DollarOutlined,
  TeamOutlined,
  FileTextOutlined,
  ExperimentOutlined
} from '@ant-design/icons';
import { type CampusClassEmploymentInfo, type ClassInfo } from '@/types/campusClassEmploymentInfo';
import { 
  getCampusClassList,
  getCampusClassEmploymentInfo, 
  addOrUpdateEmploymentInfo,
  deleteEmploymentInfo,
  getClassInfo,
  autoCalculateClassSummary
} from '@/services/academic/campusClassEmploymentInfo';
import { getAllCampusNames } from '@/config/campusConfig';
import { useCampusStore } from '@/stores/campusStore';
import dayjs from 'dayjs';

const { Title } = Typography;
const { Option } = Select;

const CampusClassEmploymentInfoPage: React.FC = () => {
  const { currentCampus, setCampus } = useCampusStore();
  const [data, setData] = useState<CampusClassEmploymentInfo[]>([]);
  const [loading, setLoading] = useState(false);
  // 使用全局校区选择器的校区，如果没有则使用默认值
  const [selectedCampus, setSelectedCampus] = useState(currentCampus || '盛邦校区');
  const [selectedClass, setSelectedClass] = useState('Y32');
  const [classList, setClassList] = useState<ClassInfo[]>([]);
  const [editingRecord, setEditingRecord] = useState<CampusClassEmploymentInfo | null>(null);
  const [isModalVisible, setIsModalVisible] = useState(false);
  const [form] = Form.useForm();

  // 监听全局校区选择器变化
  useEffect(() => {
    if (currentCampus && currentCampus !== selectedCampus) {
      setSelectedCampus(currentCampus);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [currentCampus]);

  // 加载班级列表
  const loadClassList = async () => {
    try {
      const campusClassList = getCampusClassList();
      const campusData = campusClassList.find(item => item.campus === selectedCampus);
      setClassList(campusData?.classes || []);
      
      // 如果当前选中的班级不在新校区，则选择第一个班级
      if (campusData?.classes && campusData.classes.length > 0) {
        const hasCurrentClass = campusData.classes.some(cls => cls.name === selectedClass);
        if (!hasCurrentClass) {
          setSelectedClass(campusData.classes[0].name);
        }
      }
    } catch (error) {
      message.error('加载班级列表失败');
    }
  };

  // 加载数据
  const loadData = async () => {
    setLoading(true);
    try {
      const result = await getCampusClassEmploymentInfo(selectedCampus, selectedClass);
      setData(result);
    } catch (error) {
      message.error('加载数据失败');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadClassList();
  }, [selectedCampus]);

  useEffect(() => {
    if (selectedCampus && selectedClass) {
      loadData();
    }
  }, [selectedCampus, selectedClass]);

  // 处理校区变更
  const handleCampusChange = (campus: string) => {
    setSelectedCampus(campus);
    // 同步到全局store
    setCampus(campus);
  };

  // 处理班级变更
  const handleClassChange = (className: string) => {
    setSelectedClass(className);
  };

  // 处理添加/编辑
  const handleAddOrEdit = (record?: CampusClassEmploymentInfo) => {
    setEditingRecord(record || null);
    if (record) {
      // DatePicker 需要 dayjs 对象
      form.setFieldsValue({
        ...record,
        startDate: record.startDate ? dayjs(record.startDate) : null,
      });
    } else {
      form.resetFields();
      // 设置默认值
      form.setFieldsValue({
        campus: selectedCampus,
        className: selectedClass,
        serialNumber: data.length + 1
      });
    }
    setIsModalVisible(true);
  };

  // 处理保存
  const handleSave = async () => {
    try {
      const values = await form.validateFields();
      const newData = {
        ...values,
        // 保存为字符串，避免后续读取时 DatePicker 接收非 dayjs 类型
        startDate: values.startDate ? values.startDate.format('YYYY-MM-DD') : '',
        campus: selectedCampus,
        className: selectedClass
      };
      
      addOrUpdateEmploymentInfo(newData);
      message.success(editingRecord ? '更新成功' : '添加成功');
      setIsModalVisible(false);
      form.resetFields();
      loadData();
    } catch (error) {
      message.error('保存失败');
    }
  };

  // 处理删除
  const handleDelete = async (id: string) => {
    try {
      deleteEmploymentInfo(id);
      message.success('删除成功');
      loadData();
    } catch (error) {
      message.error('删除失败');
    }
  };

  // 生成测试数据（仅开发模式）
  const handleGenerateTestData = async () => {
    if (!selectedCampus || !selectedClass) {
      message.warning('请先选择校区和班级');
      return;
    }

    // 如果已有数据，询问是否清空后重新生成
    if (data.length > 0) {
      const confirmed = window.confirm(
        '当前已有数据，生成测试数据将清空现有数据并从序号1开始重新生成。是否继续？'
      );
      if (!confirmed) return;
    }

    // 清空现有数据
    const store = JSON.parse(localStorage.getItem('campus_class_employment_info_store') || '{}');
    if (store[selectedCampus] && store[selectedCampus][selectedClass]) {
      store[selectedCampus][selectedClass] = [];
      localStorage.setItem('campus_class_employment_info_store', JSON.stringify(store));
    }

    // 生成20条测试数据
    const testData: CampusClassEmploymentInfo[] = [];
    const surnames = ['张', '李', '王', '刘', '陈', '杨', '赵', '黄', '周', '吴', '徐', '孙', '胡', '朱', '高', '林', '何', '郭', '马', '罗'];
    const givenNames = ['明', '华', '强', '伟', '芳', '娜', '敏', '静', '丽', '艳', '军', '勇', '磊', '涛', '超', '鹏', '飞', '龙', '虎', '杰'];
    const genders = ['男', '女'];
    const majors = ['计算机科学与技术', '软件工程', '网络工程', '信息安全', '计算机应用技术', '数据科学与大数据技术'];
    const schools = ['清华大学', '北京大学', '北京理工大学', '北京邮电大学', '北京航空航天大学', '北京工业大学', '北京科技大学', '北京交通大学'];
    const degrees = ['学士学位', '专科学历', '硕士学位'];
    const regions = ['北京', '上海', '深圳', '杭州', '广州', '成都', '南京', '武汉'];
    const companies = ['阿里巴巴', '腾讯', '百度', '华为', '字节跳动', '美团', '京东', '网易', '小米', '滴滴'];
    const positions = ['云计算工程师', '云架构师', '云计算运维工程师', '云平台开发工程师', '云安全工程师', '前端开发工程师', '后端开发工程师', '全栈开发工程师'];
    const majorsApplied = ['云计算', 'Java开发', '前端开发', 'Python开发', '大数据', '人工智能'];

    for (let i = 0; i < 20; i++) {
      const surname = surnames[Math.floor(Math.random() * surnames.length)];
      const givenName = givenNames[Math.floor(Math.random() * givenNames.length)];
      const gender = genders[Math.floor(Math.random() * genders.length)];
      const age = Math.floor(Math.random() * 10) + 20; // 20-29岁
      const major = majors[Math.floor(Math.random() * majors.length)];
      const school = schools[Math.floor(Math.random() * schools.length)];
      const degree = degrees[Math.floor(Math.random() * degrees.length)];
      const region = regions[Math.floor(Math.random() * regions.length)];
      const company = companies[Math.floor(Math.random() * companies.length)];
      const position = positions[Math.floor(Math.random() * positions.length)];
      const majorApplied = majorsApplied[Math.floor(Math.random() * majorsApplied.length)];
      
      // 生成薪资（试用期薪资 < 转正薪资 < 回访转正金额）
      const probationarySalary = Math.floor(Math.random() * 3000) + 7000; // 7000-10000
      const regularSalary = probationarySalary + Math.floor(Math.random() * 3000) + 2000; // 转正薪资比试用期高2000-5000
      const followUpSalary = regularSalary + Math.floor(Math.random() * 2000) + 500; // 回访转正金额比转正薪资高500-2500
      
      // 生成日期（最近6个月内）
      const monthsAgo = Math.floor(Math.random() * 6);
      const startDate = dayjs().subtract(monthsAgo, 'month').subtract(Math.floor(Math.random() * 30), 'day').format('YYYY-MM-DD');
      
      // 生成联系电话
      const phone = `138${String(Math.floor(Math.random() * 100000000)).padStart(8, '0')}`;
      
      // 生成地址
      const districts = ['海淀区', '朝阳区', '西城区', '东城区', '丰台区', '石景山区', '房山区'];
      const address = `北京市${districts[Math.floor(Math.random() * districts.length)]}`;

      const record: Omit<CampusClassEmploymentInfo, 'id'> = {
        serialNumber: i + 1,
        name: `${surname}${givenName}`,
        gender,
        age,
        majorApplied,
        educationLevel: degree.includes('学士') ? '本科' : degree.includes('硕士') ? '硕士' : '专科',
        major,
        graduatedSchool: school,
        highestDegreeCertificate: degree,
        contactPhone: phone,
        mailingAddress: address,
        startDate,
        employmentRegion: region,
        employer: company,
        jobPosition: position,
        probationarySalary,
        regularSalary,
        followUpCompany: company,
        followUpAssessmentSalary: followUpSalary,
        campus: selectedCampus,
        className: selectedClass,
      };

      testData.push(await addOrUpdateEmploymentInfo(record));
    }

    message.success(`已生成 ${testData.length} 条测试数据`);
    
    // 重新加载数据以确保获取最新数据
    const latestData = await getCampusClassEmploymentInfo(selectedCampus, selectedClass);
    setData(latestData);
    
    // 自动计算到就业总结（使用最新加载的数据）
    calculateToEmploymentSummary(latestData).catch(err => {
      console.error('[加载数据] 自动计算就业总结失败:', err);
    });
  };

  // 清空测试数据
  const handleClearTestData = () => {
    if (!selectedCampus || !selectedClass) {
      message.warning('请先选择校区和班级');
      return;
    }
    if (data.length === 0) {
      message.info('当前没有数据，无需清空');
      return;
    }
    const confirmed = window.confirm('确认清空当前班级的所有数据？操作不可恢复！');
    if (!confirmed) return;

    const store = JSON.parse(localStorage.getItem('campus_class_employment_info_store') || '{}');
    if (store[selectedCampus] && store[selectedCampus][selectedClass]) {
      store[selectedCampus][selectedClass] = [];
      localStorage.setItem('campus_class_employment_info_store', JSON.stringify(store));
    }

    // 同时清理对应的就业总结数据
    const summaryStr = localStorage.getItem('class_employment_summary_data');
    if (summaryStr) {
      try {
        const summaryData = JSON.parse(summaryStr);
        const filtered = Array.isArray(summaryData)
          ? summaryData.filter(
              (item: any) =>
                item.classCode !== `${selectedClass}班` ||
                item.campus !== selectedCampus.replace(/校区$/, '')
            )
          : summaryData;
        localStorage.setItem('class_employment_summary_data', JSON.stringify(filtered));
        window.dispatchEvent(new CustomEvent('employmentSummaryUpdated'));
      } catch (e) {
        console.warn('[清空测试数据] 清理就业总结数据失败:', e);
      }
    }

    setData([]);
    message.success('已清空当前班级的测试数据');
  };

  // 计算并更新就业总结 - 使用后端API自动计算
  const calculateToEmploymentSummary = async (employmentData: CampusClassEmploymentInfo[]) => {
    if (!employmentData || employmentData.length === 0 || !selectedCampus || !selectedClass) return;
    
    try {
      // 调用后端API自动计算
      const summaryData = await autoCalculateClassSummary(selectedCampus, selectedClass);
      
      // 保存到就业总结的localStorage（保持兼容性）
      // const summaryKey = `class_employment_summary_${selectedCampus.replace(/校区$/, '')}_${selectedClass}`;
      const summaryDataForStorage = {
        id: `${selectedCampus}-${selectedClass}-${Date.now()}`,
        classCode: `${selectedClass}班`,
        archiveCount: summaryData.档案人数,
        needEmploymentCount: summaryData.需就业人数,
        targetEmploymentCount: summaryData.目标就业人数,
        actualEmploymentCount: summaryData.实际就业人数,
        targetEmploymentRate: summaryData.目标就业率,
        actualEmploymentRate: summaryData.实际就业率,
        targetNeedEmploymentRate: summaryData.目标需就业率,
        actualNeedEmploymentRate: summaryData.实际需就业率,
        targetAverageSalary: summaryData.目标平均就业薪资,
        actualAverageSalary: summaryData.实际平均就业薪资,
        salaryOverTenThousand: summaryData.薪资过万人数,
        campus: selectedCampus.replace(/校区$/, ''),
        year: dayjs().year(),
        month: dayjs().month() + 1,
        notes: '自动计算生成（使用回访转正金额）',
        createdAt: dayjs().format('YYYY-MM-DD HH:mm:ss'),
        updatedAt: dayjs().format('YYYY-MM-DD HH:mm:ss'),
      };

      // 读取现有的就业总结数据
      const existingDataStr = localStorage.getItem('class_employment_summary_data');
      let existingData: any[] = [];
      if (existingDataStr) {
        try {
          existingData = JSON.parse(existingDataStr);
        } catch (e) {
          console.warn('解析就业总结数据失败:', e);
        }
      }

      // 查找是否已存在该班级的记录
      const existingIndex = existingData.findIndex(
        (item: any) => item.classCode === summaryDataForStorage.classCode && 
                       item.campus === summaryDataForStorage.campus &&
                       item.year === summaryDataForStorage.year &&
                       item.month === summaryDataForStorage.month
      );

      if (existingIndex >= 0) {
        // 更新现有记录
        existingData[existingIndex] = summaryDataForStorage;
      } else {
        // 添加新记录
        existingData.push(summaryDataForStorage);
      }

      // 保存到localStorage
      localStorage.setItem('class_employment_summary_data', JSON.stringify(existingData));
      
      // 触发自定义事件，通知就业总结页面刷新
      window.dispatchEvent(new CustomEvent('employmentSummaryUpdated', { detail: summaryDataForStorage }));
      
      message.success('已自动计算并更新就业总结数据（使用回访转正金额）');
      console.log('[自动计算] 就业总结数据已更新:', summaryDataForStorage);
    } catch (error) {
      console.error('[自动计算] 更新就业总结失败:', error);
      // 如果后端API失败，使用前端计算作为后备方案
      calculateToEmploymentSummaryFallback(employmentData);
    }
  };

  // 前端计算作为后备方案（保持原有逻辑）
  const calculateToEmploymentSummaryFallback = (employmentData: CampusClassEmploymentInfo[]) => {
    if (!employmentData || employmentData.length === 0) return;

    const archiveCount = employmentData.length;
    const actualEmploymentCount = employmentData.filter(item => item.employer && item.employer.trim() !== '').length;
    const needEmploymentCount = Math.floor(archiveCount * 0.95); // 假设95%需要就业
    const targetEmploymentCount = needEmploymentCount;
    // 薪资过万人数 - 优先使用回访转正金额
    const salaryOverTenThousand = employmentData.filter(item => {
      const followUp = Number(item.followUpAssessmentSalary) || 0;
      const regular = Number(item.regularSalary) || 0;
      // 优先使用回访转正金额，如果没有则使用转正金额
      const salary = followUp > 0 ? followUp : regular;
      return salary >= 10000;
    }).length;
    
    // 计算平均薪资 - 使用回访转正金额，如果没有则使用转正金额
    const employedData = employmentData.filter(item => {
      const followUp = Number(item.followUpAssessmentSalary) || 0;
      const regular = Number(item.regularSalary) || 0;
      return followUp > 0 || regular > 0;
    });
    
    const actualAverageSalary = employedData.length > 0
      ? Math.round(employedData.reduce((sum, item) => {
          // 优先使用回访转正金额，如果没有则使用转正金额
          const salary = Number(item.followUpAssessmentSalary) || Number(item.regularSalary) || 0;
          return sum + salary;
        }, 0) / employedData.length)
      : 0;
    
    // 目标平均薪资（假设比实际高5%）
    const targetAverageSalary = Math.round(actualAverageSalary * 1.05);
    
    // 计算就业率
    const actualEmploymentRate = archiveCount > 0 
      ? Math.round((actualEmploymentCount / archiveCount) * 100)
      : 0;
    const targetEmploymentRate = 100;
    
    // 计算需就业率
    const actualNeedEmploymentRate = needEmploymentCount > 0
      ? Math.round((actualEmploymentCount / needEmploymentCount) * 100)
      : 0;
    const targetNeedEmploymentRate = 100;

    // 保存到就业总结的localStorage
    // const summaryKey = `class_employment_summary_${selectedCampus.replace(/校区$/, '')}_${selectedClass}`;
    const summaryData = {
      id: `${selectedCampus}-${selectedClass}-${Date.now()}`,
      classCode: `${selectedClass}班`,
      archiveCount,
      needEmploymentCount,
      targetEmploymentCount,
      actualEmploymentCount,
      targetEmploymentRate,
      actualEmploymentRate,
      targetNeedEmploymentRate,
      actualNeedEmploymentRate,
      targetAverageSalary,
      actualAverageSalary,
      salaryOverTenThousand,
      campus: selectedCampus.replace(/校区$/, ''),
      year: dayjs().year(),
      month: dayjs().month() + 1,
      notes: '自动计算生成',
      createdAt: dayjs().format('YYYY-MM-DD HH:mm:ss'),
      updatedAt: dayjs().format('YYYY-MM-DD HH:mm:ss'),
    };

    try {
      // 读取现有的就业总结数据
      const existingDataStr = localStorage.getItem('class_employment_summary_data');
      let existingData: any[] = [];
      if (existingDataStr) {
        try {
          existingData = JSON.parse(existingDataStr);
        } catch (e) {
          console.warn('解析就业总结数据失败:', e);
        }
      }

      // 查找是否已存在该班级的记录
      const existingIndex = existingData.findIndex(
        (item: any) => item.classCode === summaryData.classCode && 
                       item.campus === summaryData.campus &&
                       item.year === summaryData.year &&
                       item.month === summaryData.month
      );

      if (existingIndex >= 0) {
        // 更新现有记录
        existingData[existingIndex] = summaryData;
      } else {
        // 添加新记录
        existingData.push(summaryData);
      }

      // 保存到localStorage
      localStorage.setItem('class_employment_summary_data', JSON.stringify(existingData));
      
      // 触发自定义事件，通知就业总结页面刷新
      window.dispatchEvent(new CustomEvent('employmentSummaryUpdated', { detail: summaryData }));
      
      message.success('已自动计算并更新就业总结数据');
      console.log('[自动计算] 就业总结数据已更新:', summaryData);
    } catch (error) {
      console.error('[自动计算] 更新就业总结失败:', error);
      message.warning('生成测试数据成功，但更新就业总结失败');
    }
  };

  // 获取班级信息
  const currentClassInfo = getClassInfo(selectedCampus, selectedClass);

  // 计算统计数据
  const stats = {
    totalStudents: data.length,
    averageProbationarySalary: data.length > 0 ? data.reduce((sum, item) => sum + item.probationarySalary, 0) / data.length : 0,
    averageRegularSalary: data.length > 0 ? data.reduce((sum, item) => sum + item.regularSalary, 0) / data.length : 0,
    averageFollowUpSalary: data.length > 0 ? data.reduce((sum, item) => sum + item.followUpAssessmentSalary, 0) / data.length : 0,
  };

  // 表格列配置
  const columns = [
    {
      title: '序号',
      dataIndex: 'serialNumber',
      key: 'serialNumber',
      width: 80,
    },
    {
      title: '姓名',
      dataIndex: 'name',
      key: 'name',
      width: 100,
    },
    {
      title: '性别',
      dataIndex: 'gender',
      key: 'gender',
      width: 80,
    },
    {
      title: '年龄',
      dataIndex: 'age',
      key: 'age',
      width: 80,
    },
    {
      title: '所报专业',
      dataIndex: 'majorApplied',
      key: 'majorApplied',
      width: 120,
    },
    {
      title: '学历',
      dataIndex: 'educationLevel',
      key: 'educationLevel',
      width: 100,
    },
    {
      title: '专业',
      dataIndex: 'major',
      key: 'major',
      width: 150,
    },
    {
      title: '毕业学校',
      dataIndex: 'graduatedSchool',
      key: 'graduatedSchool',
      width: 150,
    },
    {
      title: '目前所获最高学历证书及性质',
      dataIndex: 'highestDegreeCertificate',
      key: 'highestDegreeCertificate',
      width: 200,
    },
    {
      title: '联系电话',
      dataIndex: 'contactPhone',
      key: 'contactPhone',
      width: 120,
    },
    {
      title: '通信地址',
      dataIndex: 'mailingAddress',
      key: 'mailingAddress',
      width: 150,
    },
    {
      title: '入职时间',
      dataIndex: 'startDate',
      key: 'startDate',
      width: 120,
    },
    {
      title: '就业地区',
      dataIndex: 'employmentRegion',
      key: 'employmentRegion',
      width: 100,
    },
    {
      title: '就业单位',
      dataIndex: 'employer',
      key: 'employer',
      width: 150,
    },
    {
      title: '就业岗位',
      dataIndex: 'jobPosition',
      key: 'jobPosition',
      width: 150,
    },
    {
      title: '试用期薪资',
      dataIndex: 'probationarySalary',
      key: 'probationarySalary',
      width: 120,
      render: (value: number) => value ? `¥${value}` : '-',
    },
    {
      title: '转正薪资',
      dataIndex: 'regularSalary',
      key: 'regularSalary',
      width: 120,
      render: (value: number) => value ? `¥${value}` : '-',
    },
    {
      title: '回访情况入职公司',
      dataIndex: 'followUpCompany',
      key: 'followUpCompany',
      width: 150,
    },
    {
      title: '回访转正金额',
      dataIndex: 'followUpAssessmentSalary',
      key: 'followUpAssessmentSalary',
      width: 120,
      render: (value: number) => value ? `¥${value}` : '-',
    },
    {
      title: '操作',
      key: 'action',
      width: 120,
      render: (_: any, record: CampusClassEmploymentInfo) => (
        <Space size="small">
          <Button 
            type="link" 
            size="small" 
            icon={<EditOutlined />}
            onClick={() => handleAddOrEdit(record)}
          >
            编辑
          </Button>
          <Popconfirm
            title="确定要删除这条记录吗？"
            onConfirm={() => handleDelete(record.id)}
            okText="确定"
            cancelText="取消"
          >
            <Button 
              type="link" 
              size="small" 
              danger
              icon={<DeleteOutlined />}
            >
              删除
            </Button>
          </Popconfirm>
        </Space>
      ),
    }
  ];

  return (
    <div>
      {/* 页面标题 */}
      <div style={{ marginBottom: 24 }}>
        <Title level={2} style={{ margin: 0 }}>
          <FileTextOutlined style={{ marginRight: 8 }} />
          {selectedCampus} {selectedClass}班就业信息表
        </Title>
        {currentClassInfo && (
          <div style={{ marginTop: 8, color: '#666' }}>
            专业：{currentClassInfo.major} | 授课教员：{currentClassInfo.instructor} | 班主任：{currentClassInfo.classAdvisor} | 毕业时间：{currentClassInfo.graduationTime}
          </div>
        )}
      </div>

      {/* 筛选条件 */}
      <Card style={{ marginBottom: 16 }}>
        <Row gutter={16} align="middle">
          <Col span={6}>
            <Space>
              <span>校区：</span>
              <Select
                value={selectedCampus}
                onChange={handleCampusChange}
                style={{ width: 120 }}
              >
                {getAllCampusNames().map(campus => (
                  <Option key={campus} value={campus}>{campus}</Option>
                ))}
              </Select>
            </Space>
          </Col>
          <Col span={6}>
            <Space>
              <span>班级：</span>
              <Select
                value={selectedClass}
                onChange={handleClassChange}
                style={{ width: 120 }}
              >
                {classList.map(cls => (
                  <Option key={cls.name} value={cls.name}>{cls.name}</Option>
                ))}
              </Select>
            </Space>
          </Col>
          <Col span={12} style={{ textAlign: 'right' }}>
            <Space>
              {/* 开发工具：生成测试数据 */}
              {(import.meta.env.DEV || localStorage.getItem('dev-mode') === 'true') && (
                <>
                  <Button 
                    type="default"
                    icon={<ExperimentOutlined />}
                    onClick={handleGenerateTestData}
                  >
                    生成测试数据
                  </Button>
                  <Button danger onClick={handleClearTestData}>
                    清空测试数据
                  </Button>
                </>
              )}
              <Button 
                type="primary" 
                icon={<PlusOutlined />}
                onClick={() => handleAddOrEdit()}
              >
                添加学生就业信息
              </Button>
            </Space>
          </Col>
        </Row>
      </Card>

      {/* 统计卡片 */}
      <Row gutter={16} style={{ marginBottom: 16 }}>
        <Col span={6}>
          <Card>
            <Statistic
              title="学生总数"
              value={stats.totalStudents}
              prefix={<TeamOutlined />}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="平均试用期薪资"
              value={stats.averageProbationarySalary}
              prefix={<DollarOutlined />}
              precision={0}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="平均转正薪资"
              value={stats.averageRegularSalary}
              prefix={<DollarOutlined />}
              precision={0}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="平均回访薪资"
              value={stats.averageFollowUpSalary}
              prefix={<DollarOutlined />}
              precision={0}
            />
          </Card>
        </Col>
      </Row>

      {/* 数据表格 */}
      <Card>
        <Table
          columns={columns}
          dataSource={data}
          loading={loading}
          pagination={{ pageSize: 20 }}
          scroll={{ x: 2000 }}
          size="small"
          bordered
        />
      </Card>

      {/* 编辑模态框 */}
      <Modal
        title={editingRecord ? '编辑学生就业信息' : '添加学生就业信息'}
        maskClosable={false}
        open={isModalVisible}
        onOk={handleSave}
        onCancel={() => {
          setIsModalVisible(false);
          form.resetFields();
        }}
        width={1000}
      >
        <Form
          form={form}
          layout="vertical"
        >
          <Row gutter={16}>
            <Col span={8}>
              <Form.Item
                name="serialNumber"
                label="序号"
                rules={[{ required: true, message: '请输入序号' }]}
              >
                <InputNumber min={1} style={{ width: '100%' }} disabled={!!editingRecord} />
              </Form.Item>
            </Col>
            <Col span={8}>
              <Form.Item
                name="name"
                label="姓名"
                rules={[{ required: true, message: '请输入姓名' }]}
              >
                <Input placeholder="请输入姓名" />
              </Form.Item>
            </Col>
            <Col span={8}>
              <Form.Item
                name="gender"
                label="性别"
                rules={[{ required: true, message: '请选择性别' }]}
              >
                <Select placeholder="请选择性别">
                  <Option value="男">男</Option>
                  <Option value="女">女</Option>
                </Select>
              </Form.Item>
            </Col>
          </Row>

          <Row gutter={16}>
            <Col span={8}>
              <Form.Item
                name="age"
                label="年龄"
                rules={[{ required: true, message: '请输入年龄' }]}
              >
                <InputNumber min={16} max={50} style={{ width: '100%' }} />
              </Form.Item>
            </Col>
            <Col span={8}>
              <Form.Item
                name="majorApplied"
                label="所报专业"
                rules={[{ required: true, message: '请输入所报专业' }]}
              >
                <Input placeholder="请输入所报专业" />
              </Form.Item>
            </Col>
            <Col span={8}>
              <Form.Item
                name="educationLevel"
                label="学历"
                rules={[{ required: true, message: '请选择学历' }]}
              >
                <Select placeholder="请选择学历">
                  <Option value="专科">专科</Option>
                  <Option value="本科">本科</Option>
                  <Option value="硕士">硕士</Option>
                  <Option value="博士">博士</Option>
                </Select>
              </Form.Item>
            </Col>
          </Row>

          <Row gutter={16}>
            <Col span={12}>
              <Form.Item
                name="major"
                label="专业"
                rules={[{ required: true, message: '请输入专业' }]}
              >
                <Input placeholder="请输入专业" />
              </Form.Item>
            </Col>
            <Col span={12}>
              <Form.Item
                name="graduatedSchool"
                label="毕业学校"
                rules={[{ required: true, message: '请输入毕业学校' }]}
              >
                <Input placeholder="请输入毕业学校" />
              </Form.Item>
            </Col>
          </Row>

          <Row gutter={16}>
            <Col span={12}>
              <Form.Item
                name="highestDegreeCertificate"
                label="目前所获最高学历证书及性质"
                rules={[{ required: true, message: '请输入学历证书信息' }]}
              >
                <Input placeholder="请输入学历证书信息" />
              </Form.Item>
            </Col>
            <Col span={12}>
              <Form.Item
                name="contactPhone"
                label="联系电话"
                rules={[{ required: true, message: '请输入联系电话' }]}
              >
                <Input placeholder="请输入联系电话" />
              </Form.Item>
            </Col>
          </Row>

          <Form.Item
            name="mailingAddress"
            label="通信地址"
            rules={[{ required: true, message: '请输入通信地址' }]}
          >
            <Input placeholder="请输入通信地址" />
          </Form.Item>

          <Row gutter={16}>
            <Col span={8}>
              <Form.Item
                name="startDate"
                label="入职时间"
                rules={[{ required: true, message: '请选择入职时间' }]}
              >
                <DatePicker style={{ width: '100%' }} />
              </Form.Item>
            </Col>
            <Col span={8}>
              <Form.Item
                name="employmentRegion"
                label="就业地区"
                rules={[{ required: true, message: '请输入就业地区' }]}
              >
                <Input placeholder="请输入就业地区" />
              </Form.Item>
            </Col>
            <Col span={8}>
              <Form.Item
                name="employer"
                label="就业单位"
                rules={[{ required: true, message: '请输入就业单位' }]}
              >
                <Input placeholder="请输入就业单位" />
              </Form.Item>
            </Col>
          </Row>

          <Row gutter={16}>
            <Col span={8}>
              <Form.Item
                name="jobPosition"
                label="就业岗位"
                rules={[{ required: true, message: '请输入就业岗位' }]}
              >
                <Input placeholder="请输入就业岗位" />
              </Form.Item>
            </Col>
            <Col span={8}>
              <Form.Item
                name="probationarySalary"
                label="试用期薪资"
                rules={[{ required: true, message: '请输入试用期薪资' }]}
              >
                <InputNumber min={0} style={{ width: '100%' }} />
              </Form.Item>
            </Col>
            <Col span={8}>
              <Form.Item
                name="regularSalary"
                label="转正薪资"
                rules={[{ required: true, message: '请输入转正薪资' }]}
              >
                <InputNumber min={0} style={{ width: '100%' }} />
              </Form.Item>
            </Col>
            <Col span={8}>
              <Form.Item
                name="followUpCompany"
                label="回访情况入职公司"
                rules={[{ required: true, message: '请输入回访情况入职公司' }]}
              >
                <Input placeholder="请输入回访情况入职公司" />
              </Form.Item>
            </Col>
          </Row>

          <Row gutter={16}>
            <Col span={8}>
              <Form.Item
                name="followUpAssessmentSalary"
                label="回访转正金额"
                rules={[{ required: true, message: '请输入回访转正金额' }]}
              >
                <InputNumber min={0} style={{ width: '100%' }} />
              </Form.Item>
            </Col>
          </Row>
        </Form>
      </Modal>
    </div>
  );
};

export default CampusClassEmploymentInfoPage;
