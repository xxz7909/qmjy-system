// 校区年度满意度汇总表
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
interface AnnualSatisfactionRecord {
  key: string;
  month: number | string;
  department: string;
  trainingParticipants: number | string;
  instructor1TotalScore: number | string;
  instructor1AverageScore: number | string;
  instructor2TotalScore: number | string;
  instructor2AverageScore: number | string;
  instructor3TotalScore: number | string;
  instructor3AverageScore: number | string;
  instructor4TotalScore: number | string;
  instructor4AverageScore: number | string;
  instructor5TotalScore: number | string;
  instructor5AverageScore: number | string;
  instructor6TotalScore: number | string;
  instructor6AverageScore: number | string;
}

const AnnualSatisfactionSummaryPage: React.FC = () => {
  const { currentCampus } = useCampusStore();
  const campusName = currentCampus || '盛邦校区';

  // 初始化数据（12个月，每个月5行：咨询、渠道、学术、教质、合计/平均）
  const [dataSource] = useState<AnnualSatisfactionRecord[]>(() => {
    const data: AnnualSatisfactionRecord[] = [];
    const departments = ['咨询', '渠道', '学术', '教质', '合计/平均'];

    for (let month = 1; month <= 12; month++) {
      departments.forEach((dept, index) => {
        const isTotal = dept === '合计/平均';
        data.push({
          key: `${month}-${index}`,
          month: index === 0 ? month : '', // 只在第一行显示月份
          department: dept,
          trainingParticipants: isTotal ? 0 : '',
          instructor1TotalScore: '',
          instructor1AverageScore: '#DIV/0!',
          instructor2TotalScore: '',
          instructor2AverageScore: '#DIV/0!',
          instructor3TotalScore: '',
          instructor3AverageScore: '#DIV/0!',
          instructor4TotalScore: '',
          instructor4AverageScore: '#DIV/0!',
          instructor5TotalScore: '',
          instructor5AverageScore: '#DIV/0!',
          instructor6TotalScore: '',
          instructor6AverageScore: '#DIV/0!',
        });
      });
    }
    return data;
  });

  // 定义表格列
  const columns: ColumnsType<AnnualSatisfactionRecord> = useMemo(() => [
    {
      title: '月份',
      dataIndex: 'month',
      key: 'month',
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
      title: '部门',
      dataIndex: 'department',
      key: 'department',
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
    createSubColumn('培训人次', 'trainingParticipants', 'trainingParticipants', 100),
    createSubColumn('讲师1总分', 'instructor1TotalScore', 'instructor1TotalScore', 100),
    createSubColumn('讲师1平均分', 'instructor1AverageScore', 'instructor1AverageScore', 120),
    createSubColumn('讲师2总分', 'instructor2TotalScore', 'instructor2TotalScore', 100),
    createSubColumn('讲师2平均分', 'instructor2AverageScore', 'instructor2AverageScore', 120),
    createSubColumn('讲师3总分', 'instructor3TotalScore', 'instructor3TotalScore', 100),
    createSubColumn('讲师3平均分', 'instructor3AverageScore', 'instructor3AverageScore', 120),
    createSubColumn('讲师4总分', 'instructor4TotalScore', 'instructor4TotalScore', 100),
    createSubColumn('讲师4平均分', 'instructor4AverageScore', 'instructor4AverageScore', 120),
    createSubColumn('讲师5总分', 'instructor5TotalScore', 'instructor5TotalScore', 100),
    createSubColumn('讲师5平均分', 'instructor5AverageScore', 'instructor5AverageScore', 120),
    createSubColumn('讲师6总分', 'instructor6TotalScore', 'instructor6TotalScore', 100),
    createSubColumn('讲师6平均分', 'instructor6AverageScore', 'instructor6AverageScore', 120),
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
        {campusName}年度满意度汇总表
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
          /* 月份和部门列的数据单元格为白色 */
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

export default AnnualSatisfactionSummaryPage;

