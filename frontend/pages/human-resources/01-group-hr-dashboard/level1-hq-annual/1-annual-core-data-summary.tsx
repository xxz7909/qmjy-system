//管理中心人资部年度核心数据总表
import React, { useState, useMemo } from 'react';
import { Card, Table, Typography } from 'antd';
import type { ColumnsType } from 'antd/es/table';

const { Title } = Typography;

// 辅助函数：创建子列配置（浅绿色表头）
const createSubColumn = (
  title: string,
  dataIndex: string,
  key: string,
  width: number = 100
) => ({
  title,
  dataIndex,
  key,
  width,
  align: 'center' as const,
  onHeaderCell: () => ({
    style: {
      backgroundColor: '#d4edda',
      fontWeight: 'bold',
      textAlign: 'center',
    },
  }),
  render: (value: any) => value === '' ? '' : value,
});

// 数据类型定义
interface AnnualCoreDataRecord {
  key: string;
  serialNumber: number;
  campus: string;
  // 职数和学生数
  campusPersonCount: number | string;
  cadreCount: number | string;
  grassrootsCount: number | string;
  studentCount: number | string;
  // 招聘及入职
  interviewCount: number | string;
  onboardingCount: number | string;
  // 人力资源规划
  transferCount: number | string;
  optimizationCount: number | string;
  resignationCount: number | string;
  // 培训
  trainingSessions: number | string;
  trainingParticipants: number | string;
  trainingPassRate: number | string;
  // 薪酬及福利
  totalAnnualCompensation: number | string;
  avgAnnualCompensation: number | string;
  avgCadreCompensation: number | string;
  avgGrassrootsCompensation: number | string;
  totalAnnualBenefits: number | string;
  // 社保
  shouldInsuredCount: number | string;
  actualInsuredCount: number | string;
  insuranceRate: number | string;
  totalSocialSecurity: number | string;
  // 绩效
  avgPerformanceScore: number | string;
  avgCadrePerformanceScore: number | string;
  avgGrassrootsPerformanceScore: number | string;
}

const AnnualCoreDataSummaryPage: React.FC = () => {
  // 初始化数据
  const [dataSource] = useState<AnnualCoreDataRecord[]>([
    {
      key: '1',
      serialNumber: 1,
      campus: '管理中心',
      campusPersonCount: '',
      cadreCount: '',
      grassrootsCount: '',
      studentCount: '/',
      interviewCount: '',
      onboardingCount: '',
      transferCount: '',
      optimizationCount: '',
      resignationCount: '',
      trainingSessions: '',
      trainingParticipants: '',
      trainingPassRate: '',
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      avgGrassrootsCompensation: '',
      totalAnnualBenefits: '',
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalSocialSecurity: '',
      avgPerformanceScore: '',
      avgCadrePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
    },
    {
      key: '2',
      serialNumber: 2,
      campus: '盛邦校区',
      campusPersonCount: '',
      cadreCount: '',
      grassrootsCount: '',
      studentCount: '',
      interviewCount: '',
      onboardingCount: '',
      transferCount: '',
      optimizationCount: '',
      resignationCount: '',
      trainingSessions: '',
      trainingParticipants: '',
      trainingPassRate: '',
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      avgGrassrootsCompensation: '',
      totalAnnualBenefits: '',
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalSocialSecurity: '',
      avgPerformanceScore: '',
      avgCadrePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
    },
    {
      key: '3',
      serialNumber: 3,
      campus: '寞美校区',
      campusPersonCount: '',
      cadreCount: '',
      grassrootsCount: '',
      studentCount: '',
      interviewCount: '',
      onboardingCount: '',
      transferCount: '',
      optimizationCount: '',
      resignationCount: '',
      trainingSessions: '',
      trainingParticipants: '',
      trainingPassRate: '',
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      avgGrassrootsCompensation: '',
      totalAnnualBenefits: '',
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalSocialSecurity: '',
      avgPerformanceScore: '',
      avgCadrePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
    },
    {
      key: '4',
      serialNumber: 4,
      campus: '石美校区',
      campusPersonCount: '',
      cadreCount: '',
      grassrootsCount: '',
      studentCount: '',
      interviewCount: '',
      onboardingCount: '',
      transferCount: '',
      optimizationCount: '',
      resignationCount: '',
      trainingSessions: '',
      trainingParticipants: '',
      trainingPassRate: '',
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      avgGrassrootsCompensation: '',
      totalAnnualBenefits: '',
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalSocialSecurity: '',
      avgPerformanceScore: '',
      avgCadrePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
    },
    {
      key: '5',
      serialNumber: 5,
      campus: '香美校区',
      campusPersonCount: '',
      cadreCount: '',
      grassrootsCount: '',
      studentCount: '',
      interviewCount: '',
      onboardingCount: '',
      transferCount: '',
      optimizationCount: '',
      resignationCount: '',
      trainingSessions: '',
      trainingParticipants: '',
      trainingPassRate: '',
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      avgGrassrootsCompensation: '',
      totalAnnualBenefits: '',
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalSocialSecurity: '',
      avgPerformanceScore: '',
      avgCadrePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
    },
    {
      key: '6',
      serialNumber: 6,
      campus: '原美校区',
      campusPersonCount: '',
      cadreCount: '',
      grassrootsCount: '',
      studentCount: '',
      interviewCount: '',
      onboardingCount: '',
      transferCount: '',
      optimizationCount: '',
      resignationCount: '',
      trainingSessions: '',
      trainingParticipants: '',
      trainingPassRate: '',
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      avgGrassrootsCompensation: '',
      totalAnnualBenefits: '',
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalSocialSecurity: '',
      avgPerformanceScore: '',
      avgCadrePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
    },
    {
      key: '7',
      serialNumber: 7,
      campus: '大关校区',
      campusPersonCount: '',
      cadreCount: '',
      grassrootsCount: '',
      studentCount: '',
      interviewCount: '',
      onboardingCount: '',
      transferCount: '',
      optimizationCount: '',
      resignationCount: '',
      trainingSessions: '',
      trainingParticipants: '',
      trainingPassRate: '',
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      avgGrassrootsCompensation: '',
      totalAnnualBenefits: '',
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalSocialSecurity: '',
      avgPerformanceScore: '',
      avgCadrePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
    },
    {
      key: '8',
      serialNumber: 8,
      campus: '桂美校区',
      campusPersonCount: '',
      cadreCount: '',
      grassrootsCount: '',
      studentCount: '',
      interviewCount: '',
      onboardingCount: '',
      transferCount: '',
      optimizationCount: '',
      resignationCount: '',
      trainingSessions: '',
      trainingParticipants: '',
      trainingPassRate: '',
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      avgGrassrootsCompensation: '',
      totalAnnualBenefits: '',
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalSocialSecurity: '',
      avgPerformanceScore: '',
      avgCadrePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
    },
    {
      key: '9',
      serialNumber: 9,
      campus: '合计',
      campusPersonCount: '',
      cadreCount: '',
      grassrootsCount: '',
      studentCount: '',
      interviewCount: '',
      onboardingCount: '',
      transferCount: '',
      optimizationCount: '',
      resignationCount: '',
      trainingSessions: '',
      trainingParticipants: '',
      trainingPassRate: '',
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      avgGrassrootsCompensation: '',
      totalAnnualBenefits: '',
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalSocialSecurity: '',
      avgPerformanceScore: '',
      avgCadrePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
    },
  ]);

  // 定义表格列（多级表头）
  const columns: ColumnsType<AnnualCoreDataRecord> = useMemo(() => [
    {
      title: '序号',
      dataIndex: 'serialNumber',
      key: 'serialNumber',
      width: 80,
      align: 'center',
      fixed: 'left',
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#fffacd', // 黄色
          fontWeight: 'bold',
          textAlign: 'center',
        },
      }),
    },
    {
      title: '校区',
      dataIndex: 'campus',
      key: 'campus',
      width: 120,
      align: 'center',
      fixed: 'left',
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#fffacd', // 黄色
          fontWeight: 'bold',
          textAlign: 'center',
        },
      }),
    },
    {
      title: '职数和学生数',
      key: 'staffAndStudent',
      align: 'center',
      children: [
        createSubColumn('本校区人数', 'campusPersonCount', 'campusPersonCount', 100),
        createSubColumn('干部数量', 'cadreCount', 'cadreCount', 100),
        createSubColumn('基层数量', 'grassrootsCount', 'grassrootsCount', 100),
        createSubColumn('学生数量', 'studentCount', 'studentCount', 100),
      ],
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda', // 浅绿色
          fontWeight: 'bold',
          textAlign: 'center',
        },
      }),
    },
    {
      title: '招聘及入职',
      key: 'recruitment',
      align: 'center',
      children: [
        createSubColumn('面试人数', 'interviewCount', 'interviewCount', 100),
        createSubColumn('入职人数', 'onboardingCount', 'onboardingCount', 100),
      ],
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda', // 浅绿色
          fontWeight: 'bold',
          textAlign: 'center',
        },
      }),
    },
    {
      title: '人力资源规划',
      key: 'hrPlanning',
      align: 'center',
      children: [
        createSubColumn('调岗人数', 'transferCount', 'transferCount', 100),
        createSubColumn('实际优化人数', 'optimizationCount', 'optimizationCount', 120),
        createSubColumn('离职人数', 'resignationCount', 'resignationCount', 100),
      ],
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda', // 浅绿色
          fontWeight: 'bold',
          textAlign: 'center',
        },
      }),
    },
    {
      title: '培训',
      key: 'training',
      align: 'center',
      children: [
        createSubColumn('培训场次', 'trainingSessions', 'trainingSessions', 100),
        createSubColumn('培训人次', 'trainingParticipants', 'trainingParticipants', 100),
        createSubColumn('培训合格率', 'trainingPassRate', 'trainingPassRate', 100),
      ],
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda', // 浅绿色
          fontWeight: 'bold',
          textAlign: 'center',
        },
      }),
    },
    {
      title: '薪酬及福利',
      key: 'compensation',
      align: 'center',
      children: [
        createSubColumn('今度新酬总额', 'totalAnnualCompensation', 'totalAnnualCompensation', 120),
        createSubColumn('人均年度薪酬', 'avgAnnualCompensation', 'avgAnnualCompensation', 120),
        createSubColumn('干部平均薪酬', 'avgCadreCompensation', 'avgCadreCompensation', 120),
        createSubColumn('基层平均薪酬', 'avgGrassrootsCompensation', 'avgGrassrootsCompensation', 120),
        createSubColumn('今度福利总额', 'totalAnnualBenefits', 'totalAnnualBenefits', 120),
      ],
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda', // 浅绿色
          fontWeight: 'bold',
          textAlign: 'center',
        },
      }),
    },
    {
      title: '社保',
      key: 'socialSecurity',
      align: 'center',
      children: [
        createSubColumn('应参保人数', 'shouldInsuredCount', 'shouldInsuredCount', 100),
        createSubColumn('实际参保人数', 'actualInsuredCount', 'actualInsuredCount', 120),
        createSubColumn('参保率', 'insuranceRate', 'insuranceRate', 100),
        createSubColumn('社保缴纳总额', 'totalSocialSecurity', 'totalSocialSecurity', 120),
      ],
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda', // 浅绿色
          fontWeight: 'bold',
          textAlign: 'center',
        },
      }),
    },
    {
      title: '绩效',
      key: 'performance',
      align: 'center',
      children: [
        createSubColumn('绩效平均分', 'avgPerformanceScore', 'avgPerformanceScore', 100),
        createSubColumn('干部绩效平均分', 'avgCadrePerformanceScore', 'avgCadrePerformanceScore', 120),
        createSubColumn('基层绩效平均分', 'avgGrassrootsPerformanceScore', 'avgGrassrootsPerformanceScore', 120),
      ],
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda', // 浅绿色
          fontWeight: 'bold',
          textAlign: 'center',
        },
      }),
    },
  ], []);

  // 表头样式（浅绿色背景）
  const headerCellStyle: React.CSSProperties = {
    backgroundColor: '#d4edda',
    fontWeight: 'bold',
    textAlign: 'center',
  };

  // 主标题栏样式（黄色背景）
  const titleCellStyle: React.CSSProperties = {
    backgroundColor: '#fffacd',
    fontWeight: 'bold',
    textAlign: 'center',
  };

  return (
    <div style={{ padding: 24 }}>
      {/* 标题 */}
      <div
        style={{
          marginBottom: 24,
          textAlign: 'center',
          fontSize: '20px',
          fontWeight: 'bold',
          padding: '16px',
          backgroundColor: '#fffacd',
          borderRadius: 4,
          border: '1px solid #d9d9d9',
        }}
      >
        管理中心人资部年度核心数据总表
      </div>

      <Card>
        {/* 表格 */}
        <Table
          columns={columns}
          dataSource={dataSource}
          pagination={false}
          scroll={{ x: 'max-content', y: 600 }}
          bordered
          size="small"
          rowKey="key"
          components={{
            header: {
              cell: (props: any) => {
                const { children, ...restProps } = props;
                // 判断是否是序号或校区列（黄色背景）
                const isTitleColumn = restProps.className?.includes('ant-table-cell-fix-left');
                const mergedProps = {
                  ...restProps,
                  style: {
                    ...props.style,
                    ...(isTitleColumn ? titleCellStyle : headerCellStyle),
                  },
                };
                return <th {...mergedProps}>{children}</th>;
              },
            },
          }}
        />
        <style>{`
          /* 所有表头默认浅绿色 */
          .ant-table-thead > tr > th {
            background-color: #d4edda !important;
            font-weight: bold;
            text-align: center;
            border: 1px solid #b3d9c3 !important;
          }
          /* 序号和校区列（固定列）表头为黄色 */
          .ant-table-thead > tr > th.ant-table-cell-fix-left {
            background-color: #fffacd !important;
            border: 1px solid #e6d9a5 !important;
          }
          /* 第一行表头（主分类）保持浅绿色 */
          .ant-table-thead > tr:first-child > th {
            background-color: #d4edda !important;
          }
          /* 序号和校区列的表头为黄色 */
          .ant-table-thead > tr:first-child > th.ant-table-cell-fix-left {
            background-color: #fffacd !important;
          }
          /* 序号和校区列的数据单元格为黄色 */
          .ant-table-tbody > tr > td.ant-table-cell-fix-left {
            background-color: #fffacd !important;
            border: 1px solid #e6d9a5 !important;
          }
          /* 所有数据单元格居中对齐 */
          .ant-table-tbody > tr > td {
            text-align: center;
            border: 1px solid #d9d9d9 !important;
          }
          /* 表格边框 */
          .ant-table {
            border: 1px solid #d9d9d9;
          }
        `}</style>
      </Card>
    </div>
  );
};

export default AnnualCoreDataSummaryPage;
