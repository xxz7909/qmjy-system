//校区人资部年度核心数据总表
//盛邦人资部年度核心数据总表
//冀美人资部年度核心数据总表
//石美人资部年度核心数据总表
//晋美人资部年度核心数据总表
//原美人资部年度核心数据总表
//太美人资部年度核心数据总表
//桂美人资部年度核心数据总表
import React, { useState, useMemo } from 'react';
import { Card, Table, Typography } from 'antd';
import type { ColumnsType } from 'antd/es/table';
import { useCampusStore } from '@/stores/campusStore';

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
      textAlign: 'center' as const,
    },
  }),
  render: (value: any) => value === '' ? '' : value,
});

// 数据类型定义
interface CampusHRAnnualCoreDataRecord {
  key: string;
  serialNumber: number | string;
  campus: string;
  // 职数和学生数
  campusPersonCount: number | string;
  subordinateCount: number | string;
  grassrootsCount: number | string;
  studentCount: number | string;
  // 招聘及入职
  interviewCount: number | string;
  onboardingCount: number | string;
  // 人力资源规划
  transferCount: number | string;
  optimizationCount: number | string;
  resignationCount: number | string;
  trainingSessions: number | string;
  trainingParticipants: number | string;
  trainingPassRate: number | string;
  // 薪酬及福利
  totalAnnualCompensation: number | string;
  avgCompensation: number | string;
  avgSubordinateCompensation: number | string;
  avgGrassrootsCompensation: number | string;
  totalAnnualBenefits: number | string;
  shouldInsuredCount: number | string;
  actualUninsuredCount: number | string;
  uninsuredRate: number | string;
  totalSocialSecurity: number | string;
  // 绩效
  avgPerformanceScore: number | string;
  avgSubordinatePerformanceScore: number | string;
  avgGrassrootsPerformanceScore: number | string;
}

const CampusHRAnnualCoreDataSummaryPage: React.FC = () => {
  const { currentCampus } = useCampusStore();
  const campusName = currentCampus || '盛邦校区';

  // 初始化数据
  const [dataSource] = useState<CampusHRAnnualCoreDataRecord[]>([
    {
      key: '1',
      serialNumber: 1,
      campus: '臺校区',
      campusPersonCount: '',
      subordinateCount: '',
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
      avgCompensation: '',
      avgSubordinateCompensation: '',
      avgGrassrootsCompensation: '',
      totalAnnualBenefits: '',
      shouldInsuredCount: '',
      actualUninsuredCount: '',
      uninsuredRate: '',
      totalSocialSecurity: '',
      avgPerformanceScore: '',
      avgSubordinatePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
    },
  ]);

  // 定义表格列（多级表头）
  const columns: ColumnsType<CampusHRAnnualCoreDataRecord> = useMemo(() => [
    {
      title: '职数和学生数',
      key: 'staffAndStudent',
      align: 'center',
      children: [
        {
          title: '序号',
          dataIndex: 'serialNumber',
          key: 'serialNumber',
          width: 80,
          align: 'center',
          fixed: 'left',
          onHeaderCell: () => ({
            style: {
              backgroundColor: '#d4edda',
              fontWeight: 'bold',
              textAlign: 'center' as const,
            },
          }),
          render: (value: any) => value === '' ? '' : value,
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
              backgroundColor: '#d4edda',
              fontWeight: 'bold',
              textAlign: 'center' as const,
            },
          }),
        },
        createSubColumn('本校区人数', 'campusPersonCount', 'campusPersonCount', 120),
        createSubColumn('下部数量', 'subordinateCount', 'subordinateCount', 100),
        createSubColumn('基层数量', 'grassrootsCount', 'grassrootsCount', 100),
        createSubColumn('学生数量', 'studentCount', 'studentCount', 100),
      ],
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda',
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
          backgroundColor: '#d4edda',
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
        createSubColumn('培训场次', 'trainingSessions', 'trainingSessions', 100),
        createSubColumn('培训人次', 'trainingParticipants', 'trainingParticipants', 100),
        createSubColumn('培训合格率', 'trainingPassRate', 'trainingPassRate', 120),
      ],
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda',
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
        createSubColumn('今度薪酬总额', 'totalAnnualCompensation', 'totalAnnualCompensation', 130),
        createSubColumn('人均薪酬', 'avgCompensation', 'avgCompensation', 100),
        createSubColumn('下部平均薪酬', 'avgSubordinateCompensation', 'avgSubordinateCompensation', 130),
        createSubColumn('基层平均薪酬', 'avgGrassrootsCompensation', 'avgGrassrootsCompensation', 130),
        createSubColumn('今度福利总额', 'totalAnnualBenefits', 'totalAnnualBenefits', 130),
        createSubColumn('应参保人数', 'shouldInsuredCount', 'shouldInsuredCount', 120),
        createSubColumn('实际非保人数', 'actualUninsuredCount', 'actualUninsuredCount', 130),
        createSubColumn('非保率', 'uninsuredRate', 'uninsuredRate', 100),
        createSubColumn('社保缴纳总额', 'totalSocialSecurity', 'totalSocialSecurity', 130),
      ],
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda',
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
        createSubColumn('绩效平均分', 'avgPerformanceScore', 'avgPerformanceScore', 120),
        createSubColumn('下部绩效平均分', 'avgSubordinatePerformanceScore', 'avgSubordinatePerformanceScore', 140),
        createSubColumn('基层绩效平均分', 'avgGrassrootsPerformanceScore', 'avgGrassrootsPerformanceScore', 140),
      ],
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda',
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
        {campusName.replace('校区', '')}人资部年度核心数据总表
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
                const mergedProps = {
                  ...restProps,
                  style: {
                    ...props.style,
                    ...headerCellStyle,
                  },
                };
                return <th {...mergedProps}>{children}</th>;
              },
            },
          }}
        />
        <style>{`
          /* 所有表头都是浅绿色 */
          .ant-table-thead > tr > th {
            background-color: #d4edda !important;
            font-weight: bold;
            text-align: center;
            border: 1px solid #b3d9c3 !important;
          }
          /* 第一行表头（主分类）保持浅绿色 */
          .ant-table-thead > tr:first-child > th {
            background-color: #d4edda !important;
          }
          /* 序号和校区列的数据单元格为白色 */
          .ant-table-tbody > tr > td.ant-table-cell-fix-left {
            background-color: #fff !important;
            border: 1px solid #d9d9d9 !important;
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

export default CampusHRAnnualCoreDataSummaryPage;
