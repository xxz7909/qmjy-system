// 校区人资部年度核心数据看板-人力资源规划
import React, { useState, useMemo } from 'react';
import { Card, Table } from 'antd';
import type { ColumnsType } from 'antd/es/table';
import { useCampusStore } from '@/stores/campusStore';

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
interface CampusHRPlanningDetailRecord {
  key: string;
  date: number | string;
  campus: string;
  existingRegularizedCount: number | string;
  transferCount: number | string;
  frontendTransferCount: number | string;
  backendTransferCount: number | string;
  plannedOptimizationCount: number | string;
  actualOptimizationCount: number | string;
  optimizedEmployeeList: string;
  frontendOptimizationCount: number | string;
  backendOptimizationCount: number | string;
  teachingOptimizationCount: number | string;
  resignationCount: number | string;
  resignedEmployeeList: string;
  resignationRate: number | string;
}

const CampusHRPlanningDetailPage: React.FC = () => {
  const { currentCampus } = useCampusStore();
  const campusName = currentCampus || '盛邦校区';

  // 初始化数据（31个日期，每个日期5行：咨询、渠道、学术、教质、合计/平均）
  const [dataSource] = useState<CampusHRPlanningDetailRecord[]>(() => {
    const data: CampusHRPlanningDetailRecord[] = [];
    const departments = ['咨询', '渠道', '学术', '教质', '合计/平均'];

    for (let date = 1; date <= 31; date++) {
      departments.forEach((dept, index) => {
        data.push({
          key: `${date}-${index}`,
          date: index === 0 ? date : '', // 只在第一行显示日期
          campus: dept,
          existingRegularizedCount: 0,
          transferCount: 0,
          frontendTransferCount: 0,
          backendTransferCount: 0,
          plannedOptimizationCount: 0,
          actualOptimizationCount: 0,
          optimizedEmployeeList: '',
          frontendOptimizationCount: 0,
          backendOptimizationCount: 0,
          teachingOptimizationCount: 0,
          resignationCount: 0,
          resignedEmployeeList: '',
          resignationRate: '#DIV/0!',
        });
      });
    }
    return data;
  });

  // 定义表格列
  const columns: ColumnsType<CampusHRPlanningDetailRecord> = useMemo(() => [
    {
      title: '日期',
      dataIndex: 'date',
      key: 'date',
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
      width: 100,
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
    createSubColumn('现有转正人数', 'existingRegularizedCount', 'existingRegularizedCount', 120),
    createSubColumn('调岗人数', 'transferCount', 'transferCount', 100),
    createSubColumn('前端调岗人数', 'frontendTransferCount', 'frontendTransferCount', 120),
    createSubColumn('后端调岗人数', 'backendTransferCount', 'backendTransferCount', 120),
    createSubColumn('计划优化人数', 'plannedOptimizationCount', 'plannedOptimizationCount', 120),
    createSubColumn('实际优化人数', 'actualOptimizationCount', 'actualOptimizationCount', 120),
    {
      title: '被优化人员名单',
      dataIndex: 'optimizedEmployeeList',
      key: 'optimizedEmployeeList',
      width: 150,
      align: 'center',
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda',
          fontWeight: 'bold',
          textAlign: 'center' as const,
        },
      }),
      render: (value: any) => value === '' ? '' : value,
    },
    createSubColumn('前端优化人数', 'frontendOptimizationCount', 'frontendOptimizationCount', 120),
    createSubColumn('后端优化人数', 'backendOptimizationCount', 'backendOptimizationCount', 120),
    createSubColumn('教优化人数', 'teachingOptimizationCount', 'teachingOptimizationCount', 120),
    createSubColumn('离职人数', 'resignationCount', 'resignationCount', 100),
    {
      title: '离职人员名单',
      dataIndex: 'resignedEmployeeList',
      key: 'resignedEmployeeList',
      width: 150,
      align: 'center',
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda',
          fontWeight: 'bold',
          textAlign: 'center' as const,
        },
      }),
      render: (value: any) => value === '' ? '' : value,
    },
    createSubColumn('离职率', 'resignationRate', 'resignationRate', 100),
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
          textAlign: 'left',
          fontSize: '20px',
          fontWeight: 'bold',
          padding: '16px',
          backgroundColor: '#fffacd',
          borderRadius: 4,
          border: '1px solid #d9d9d9',
        }}
      >
        {campusName.replace('校区', '')}人资部年度核心数据看板-人力资源规划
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
          /* 日期和校区列的数据单元格为白色 */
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

export default CampusHRPlanningDetailPage;

