//管理中心人资部年度核心数据看板-人力资源规划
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
interface HRPlanningRecord {
  key: string;
  serialNumber: number | string;
  campus: string;
  transferCount: number | string;
  frontendTransferCount: number | string;
  backendTransferCount: number | string;
  plannedOptimizationCount: number | string;
  actualOptimizationCount: number | string;
  frontendOptimizationCount: number | string;
  backendOptimizationCount: number | string;
  resignationCount: number | string;
  resignationRate: number | string;
}

const HRPlanningPage: React.FC = () => {
  // 初始化数据
  const [dataSource] = useState<HRPlanningRecord[]>([
    {
      key: '1',
      serialNumber: 1,
      campus: '管理中心',
      transferCount: '',
      frontendTransferCount: '',
      backendTransferCount: '',
      plannedOptimizationCount: '',
      actualOptimizationCount: '',
      frontendOptimizationCount: '',
      backendOptimizationCount: '',
      resignationCount: '',
      resignationRate: '#DIV/0!',
    },
    {
      key: '2',
      serialNumber: 2,
      campus: '盛邦校区',
      transferCount: '',
      frontendTransferCount: '',
      backendTransferCount: '',
      plannedOptimizationCount: '',
      actualOptimizationCount: '',
      frontendOptimizationCount: '',
      backendOptimizationCount: '',
      resignationCount: '',
      resignationRate: '',
    },
    {
      key: '3',
      serialNumber: 3,
      campus: '冀美校区',
      transferCount: '',
      frontendTransferCount: '',
      backendTransferCount: '',
      plannedOptimizationCount: '',
      actualOptimizationCount: '',
      frontendOptimizationCount: '',
      backendOptimizationCount: '',
      resignationCount: '',
      resignationRate: '',
    },
    {
      key: '4',
      serialNumber: 4,
      campus: '石美校区',
      transferCount: '',
      frontendTransferCount: '',
      backendTransferCount: '',
      plannedOptimizationCount: '',
      actualOptimizationCount: '',
      frontendOptimizationCount: '',
      backendOptimizationCount: '',
      resignationCount: '',
      resignationRate: '',
    },
    {
      key: '5',
      serialNumber: 5,
      campus: '晋美校区',
      transferCount: '',
      frontendTransferCount: '',
      backendTransferCount: '',
      plannedOptimizationCount: '',
      actualOptimizationCount: '',
      frontendOptimizationCount: '',
      backendOptimizationCount: '',
      resignationCount: '',
      resignationRate: '',
    },
    {
      key: '6',
      serialNumber: 6,
      campus: '原美校区',
      transferCount: '',
      frontendTransferCount: '',
      backendTransferCount: '',
      plannedOptimizationCount: '',
      actualOptimizationCount: '',
      frontendOptimizationCount: '',
      backendOptimizationCount: '',
      resignationCount: '',
      resignationRate: '',
    },
    {
      key: '7',
      serialNumber: 7,
      campus: '太美校区',
      transferCount: '',
      frontendTransferCount: '',
      backendTransferCount: '',
      plannedOptimizationCount: '',
      actualOptimizationCount: '',
      frontendOptimizationCount: '',
      backendOptimizationCount: '',
      resignationCount: '',
      resignationRate: '',
    },
    {
      key: '8',
      serialNumber: 8,
      campus: '桂美校区',
      transferCount: '',
      frontendTransferCount: '',
      backendTransferCount: '',
      plannedOptimizationCount: '',
      actualOptimizationCount: '',
      frontendOptimizationCount: '',
      backendOptimizationCount: '',
      resignationCount: '',
      resignationRate: '',
    },
    {
      key: '9',
      serialNumber: '', // 合计行的序号为空
      campus: '合计',
      transferCount: '',
      frontendTransferCount: '',
      backendTransferCount: '',
      plannedOptimizationCount: '',
      actualOptimizationCount: '',
      frontendOptimizationCount: '',
      backendOptimizationCount: '',
      resignationCount: '',
      resignationRate: '',
    },
  ]);

  // 定义表格列
  const columns: ColumnsType<HRPlanningRecord> = useMemo(() => [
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
    createSubColumn('调岗人数', 'transferCount', 'transferCount', 100),
    createSubColumn('前端调岗人数', 'frontendTransferCount', 'frontendTransferCount', 120),
    createSubColumn('后端调岗人数', 'backendTransferCount', 'backendTransferCount', 120),
    createSubColumn('计划优化人数', 'plannedOptimizationCount', 'plannedOptimizationCount', 120),
    createSubColumn('实际优化人数', 'actualOptimizationCount', 'actualOptimizationCount', 120),
    createSubColumn('前端优化人数', 'frontendOptimizationCount', 'frontendOptimizationCount', 120),
    createSubColumn('后端优化人数', 'backendOptimizationCount', 'backendOptimizationCount', 120),
    createSubColumn('离职人数', 'resignationCount', 'resignationCount', 100),
    createSubColumn('离职率', 'resignationRate', 'resignationRate', 100),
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
        管理中心人资部年度核心数据看板-人力资源规划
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

export default HRPlanningPage;
