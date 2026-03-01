// 管理中心人资部年度核心数据看板-培训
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
      textAlign: 'center' as const,
    },
  }),
  render: (value: any) => value === '' ? '' : value,
});

// 数据类型定义
interface TrainingStatsRecord {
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

const TrainingStatsPage: React.FC = () => {
  // 初始化数据
  const [dataSource] = useState<TrainingStatsRecord[]>([
    {
      key: '1',
      serialNumber: 1,
      campus: '管理中心',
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
      campus: '盛邦校区',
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
      campus: '冀美校区',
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
      campus: '石美校区',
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
      campus: '晋美校区',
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
      campus: '原美校区',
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
      campus: '太美校区',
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
      campus: '桂美校区',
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
  const columns: ColumnsType<TrainingStatsRecord> = useMemo(() => [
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
          backgroundColor: '#fffacd', // 黄色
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
          textAlign: 'left',
          fontSize: '20px',
          fontWeight: 'bold',
          padding: '16px',
          backgroundColor: '#fffacd',
          borderRadius: 4,
          border: '1px solid #d9d9d9',
        }}
      >
        管理中心人资部年度核心数据看板-培训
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

export default TrainingStatsPage;
