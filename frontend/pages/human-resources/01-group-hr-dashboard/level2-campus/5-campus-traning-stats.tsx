//盛邦人资部年度核心数据看板-培训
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
interface CampusTrainingStatsRecord {
  key: string;
  serialNumber: number | string;
  campus: string;
  trainingSessions: number | string;
  trainingParticipants: number | string;
  averageScore: number | string;
  qualifiedTrainingParticipants: number | string;
  unqualifiedTrainingParticipants: number | string;
  trainingPassRate: number | string;
  avgEmployeeTrainingDuration: number | string;
  avgTrainingSatisfactionScore: number | string;
  totalTrainingInvestmentCost: number | string;
}

const CampusTrainingStatsPage: React.FC = () => {
  const { currentCampus } = useCampusStore();
  const campusName = currentCampus || '盛邦校区';

  // 初始化数据（12个月 + 合计）
  const [dataSource] = useState<CampusTrainingStatsRecord[]>([
    {
      key: '1',
      serialNumber: 1,
      campus: campusName,
      trainingSessions: '',
      trainingParticipants: '',
      averageScore: '',
      qualifiedTrainingParticipants: '',
      unqualifiedTrainingParticipants: '',
      trainingPassRate: '',
      avgEmployeeTrainingDuration: '',
      avgTrainingSatisfactionScore: '',
      totalTrainingInvestmentCost: '',
    },
    {
      key: '2',
      serialNumber: 2,
      campus: campusName,
      trainingSessions: '',
      trainingParticipants: '',
      averageScore: '',
      qualifiedTrainingParticipants: '',
      unqualifiedTrainingParticipants: '',
      trainingPassRate: '',
      avgEmployeeTrainingDuration: '',
      avgTrainingSatisfactionScore: '',
      totalTrainingInvestmentCost: '',
    },
    {
      key: '3',
      serialNumber: 3,
      campus: campusName,
      trainingSessions: '',
      trainingParticipants: '',
      averageScore: '',
      qualifiedTrainingParticipants: '',
      unqualifiedTrainingParticipants: '',
      trainingPassRate: '',
      avgEmployeeTrainingDuration: '',
      avgTrainingSatisfactionScore: '',
      totalTrainingInvestmentCost: '',
    },
    {
      key: '4',
      serialNumber: 4,
      campus: campusName,
      trainingSessions: '',
      trainingParticipants: '',
      averageScore: '',
      qualifiedTrainingParticipants: '',
      unqualifiedTrainingParticipants: '',
      trainingPassRate: '',
      avgEmployeeTrainingDuration: '',
      avgTrainingSatisfactionScore: '',
      totalTrainingInvestmentCost: '',
    },
    {
      key: '5',
      serialNumber: 5,
      campus: campusName,
      trainingSessions: '',
      trainingParticipants: '',
      averageScore: '',
      qualifiedTrainingParticipants: '',
      unqualifiedTrainingParticipants: '',
      trainingPassRate: '',
      avgEmployeeTrainingDuration: '',
      avgTrainingSatisfactionScore: '',
      totalTrainingInvestmentCost: '',
    },
    {
      key: '6',
      serialNumber: 6,
      campus: campusName,
      trainingSessions: '',
      trainingParticipants: '',
      averageScore: '',
      qualifiedTrainingParticipants: '',
      unqualifiedTrainingParticipants: '',
      trainingPassRate: '',
      avgEmployeeTrainingDuration: '',
      avgTrainingSatisfactionScore: '',
      totalTrainingInvestmentCost: '',
    },
    {
      key: '7',
      serialNumber: 7,
      campus: campusName,
      trainingSessions: '',
      trainingParticipants: '',
      averageScore: '',
      qualifiedTrainingParticipants: '',
      unqualifiedTrainingParticipants: '',
      trainingPassRate: '',
      avgEmployeeTrainingDuration: '',
      avgTrainingSatisfactionScore: '',
      totalTrainingInvestmentCost: '',
    },
    {
      key: '8',
      serialNumber: 8,
      campus: campusName,
      trainingSessions: '',
      trainingParticipants: '',
      averageScore: '',
      qualifiedTrainingParticipants: '',
      unqualifiedTrainingParticipants: '',
      trainingPassRate: '',
      avgEmployeeTrainingDuration: '',
      avgTrainingSatisfactionScore: '',
      totalTrainingInvestmentCost: '',
    },
    {
      key: '9',
      serialNumber: 9,
      campus: campusName,
      trainingSessions: '',
      trainingParticipants: '',
      averageScore: '',
      qualifiedTrainingParticipants: '',
      unqualifiedTrainingParticipants: '',
      trainingPassRate: '',
      avgEmployeeTrainingDuration: '',
      avgTrainingSatisfactionScore: '',
      totalTrainingInvestmentCost: '',
    },
    {
      key: '10',
      serialNumber: 10,
      campus: campusName,
      trainingSessions: '',
      trainingParticipants: '',
      averageScore: '',
      qualifiedTrainingParticipants: '',
      unqualifiedTrainingParticipants: '',
      trainingPassRate: '',
      avgEmployeeTrainingDuration: '',
      avgTrainingSatisfactionScore: '',
      totalTrainingInvestmentCost: '',
    },
    {
      key: '11',
      serialNumber: 11,
      campus: campusName,
      trainingSessions: '',
      trainingParticipants: '',
      averageScore: '',
      qualifiedTrainingParticipants: '',
      unqualifiedTrainingParticipants: '',
      trainingPassRate: '',
      avgEmployeeTrainingDuration: '',
      avgTrainingSatisfactionScore: '',
      totalTrainingInvestmentCost: '',
    },
    {
      key: '12',
      serialNumber: 12,
      campus: campusName,
      trainingSessions: '',
      trainingParticipants: '',
      averageScore: '',
      qualifiedTrainingParticipants: '',
      unqualifiedTrainingParticipants: '',
      trainingPassRate: '',
      avgEmployeeTrainingDuration: '',
      avgTrainingSatisfactionScore: '',
      totalTrainingInvestmentCost: '',
    },
    {
      key: '13',
      serialNumber: '',
      campus: '合计',
      trainingSessions: '',
      trainingParticipants: '',
      averageScore: '',
      qualifiedTrainingParticipants: '',
      unqualifiedTrainingParticipants: '',
      trainingPassRate: '',
      avgEmployeeTrainingDuration: '',
      avgTrainingSatisfactionScore: '',
      totalTrainingInvestmentCost: '',
    },
  ]);

  // 定义表格列
  const columns: ColumnsType<CampusTrainingStatsRecord> = useMemo(() => [
    {
      title: '序号',
      dataIndex: 'serialNumber',
      key: 'serialNumber',
      width: 80,
      align: 'center',
      fixed: 'left',
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda', // 浅绿色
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
          backgroundColor: '#d4edda', // 浅绿色
          fontWeight: 'bold',
          textAlign: 'center' as const,
        },
      }),
    },
    createSubColumn('培训场次', 'trainingSessions', 'trainingSessions', 100),
    createSubColumn('培训人次', 'trainingParticipants', 'trainingParticipants', 100),
    createSubColumn('平均分', 'averageScore', 'averageScore', 100),
    createSubColumn('培训合格人次', 'qualifiedTrainingParticipants', 'qualifiedTrainingParticipants', 120),
    createSubColumn('不合格人次', 'unqualifiedTrainingParticipants', 'unqualifiedTrainingParticipants', 120),
    createSubColumn('培训合格率', 'trainingPassRate', 'trainingPassRate', 120),
    createSubColumn('员工平均参训时长', 'avgEmployeeTrainingDuration', 'avgEmployeeTrainingDuration', 150),
    createSubColumn('培训满意度平均分', 'avgTrainingSatisfactionScore', 'avgTrainingSatisfactionScore', 150),
    createSubColumn('培训投入总费用', 'totalTrainingInvestmentCost', 'totalTrainingInvestmentCost', 130),
  ], [campusName]);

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
          textAlign: 'left',
          fontSize: '20px',
          fontWeight: 'bold',
          padding: '16px',
          backgroundColor: '#fffacd',
          borderRadius: 4,
          border: '1px solid #d9d9d9',
        }}
      >
        {campusName.replace('校区', '')}人资部年度核心数据看板-培训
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
          /* 第一行表头保持浅绿色 */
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

export default CampusTrainingStatsPage;
