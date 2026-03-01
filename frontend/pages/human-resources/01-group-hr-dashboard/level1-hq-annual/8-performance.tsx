// 管理中心人资部年度核心数据看板-绩效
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
interface PerformanceRecord {
  key: string;
  serialNumber: number | string;
  campus: string;
  avgPerformanceScore: number | string;
  avgCadrePerformanceScore: number | string;
  avgGrassrootsPerformanceScore: number | string;
  avgConsultingPerformanceScore: number | string;
  avgAcademicPerformanceScore: number | string;
  avgChannelPerformanceScore: number | string;
  avgTeachingQualityPerformanceScore: number | string;
  avgMarketingPerformanceScore: number | string;
  avgFinancialPerformanceScore: number | string;
  avgHRPerformanceScore: number | string;
}

const PerformancePage: React.FC = () => {
  // 初始化数据
  const [dataSource] = useState<PerformanceRecord[]>([
    {
      key: '1',
      serialNumber: 1,
      campus: '管理中心',
      avgPerformanceScore: '',
      avgCadrePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
      avgConsultingPerformanceScore: '',
      avgAcademicPerformanceScore: '',
      avgChannelPerformanceScore: '',
      avgTeachingQualityPerformanceScore: '',
      avgMarketingPerformanceScore: '',
      avgFinancialPerformanceScore: '',
      avgHRPerformanceScore: '',
    },
    {
      key: '2',
      serialNumber: 2,
      campus: '盛邦校区',
      avgPerformanceScore: '',
      avgCadrePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
      avgConsultingPerformanceScore: '',
      avgAcademicPerformanceScore: '',
      avgChannelPerformanceScore: '',
      avgTeachingQualityPerformanceScore: '',
      avgMarketingPerformanceScore: '',
      avgFinancialPerformanceScore: '',
      avgHRPerformanceScore: '',
    },
    {
      key: '3',
      serialNumber: 3,
      campus: '冀美校区',
      avgPerformanceScore: '',
      avgCadrePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
      avgConsultingPerformanceScore: '',
      avgAcademicPerformanceScore: '',
      avgChannelPerformanceScore: '',
      avgTeachingQualityPerformanceScore: '',
      avgMarketingPerformanceScore: '',
      avgFinancialPerformanceScore: '',
      avgHRPerformanceScore: '',
    },
    {
      key: '4',
      serialNumber: 4,
      campus: '石美校区',
      avgPerformanceScore: '',
      avgCadrePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
      avgConsultingPerformanceScore: '',
      avgAcademicPerformanceScore: '',
      avgChannelPerformanceScore: '',
      avgTeachingQualityPerformanceScore: '',
      avgMarketingPerformanceScore: '',
      avgFinancialPerformanceScore: '',
      avgHRPerformanceScore: '',
    },
    {
      key: '5',
      serialNumber: 5,
      campus: '晋美校区',
      avgPerformanceScore: '',
      avgCadrePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
      avgConsultingPerformanceScore: '',
      avgAcademicPerformanceScore: '',
      avgChannelPerformanceScore: '',
      avgTeachingQualityPerformanceScore: '',
      avgMarketingPerformanceScore: '',
      avgFinancialPerformanceScore: '',
      avgHRPerformanceScore: '',
    },
    {
      key: '6',
      serialNumber: 6,
      campus: '原美校区',
      avgPerformanceScore: '',
      avgCadrePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
      avgConsultingPerformanceScore: '',
      avgAcademicPerformanceScore: '',
      avgChannelPerformanceScore: '',
      avgTeachingQualityPerformanceScore: '',
      avgMarketingPerformanceScore: '',
      avgFinancialPerformanceScore: '',
      avgHRPerformanceScore: '',
    },
    {
      key: '7',
      serialNumber: 7,
      campus: '太美校区',
      avgPerformanceScore: '',
      avgCadrePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
      avgConsultingPerformanceScore: '',
      avgAcademicPerformanceScore: '',
      avgChannelPerformanceScore: '',
      avgTeachingQualityPerformanceScore: '',
      avgMarketingPerformanceScore: '',
      avgFinancialPerformanceScore: '',
      avgHRPerformanceScore: '',
    },
    {
      key: '8',
      serialNumber: 8,
      campus: '桂美校区',
      avgPerformanceScore: '',
      avgCadrePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
      avgConsultingPerformanceScore: '',
      avgAcademicPerformanceScore: '',
      avgChannelPerformanceScore: '',
      avgTeachingQualityPerformanceScore: '',
      avgMarketingPerformanceScore: '',
      avgFinancialPerformanceScore: '',
      avgHRPerformanceScore: '',
    },
    {
      key: '9',
      serialNumber: '', // 合计行的序号为空
      campus: '合计',
      avgPerformanceScore: '',
      avgCadrePerformanceScore: '',
      avgGrassrootsPerformanceScore: '',
      avgConsultingPerformanceScore: '',
      avgAcademicPerformanceScore: '',
      avgChannelPerformanceScore: '',
      avgTeachingQualityPerformanceScore: '',
      avgMarketingPerformanceScore: '',
      avgFinancialPerformanceScore: '',
      avgHRPerformanceScore: '',
    },
  ]);

  // 定义表格列
  const columns: ColumnsType<PerformanceRecord> = useMemo(() => [
    {
      title: '序号',
      dataIndex: 'serialNumber',
      key: 'serialNumber',
      width: 80,
      align: 'center',
      fixed: 'left',
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda', // 浅绿色（不是黄色）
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
          backgroundColor: '#d4edda', // 浅绿色（不是黄色）
          fontWeight: 'bold',
          textAlign: 'center' as const,
        },
      }),
    },
    createSubColumn('绩效平均分', 'avgPerformanceScore', 'avgPerformanceScore', 120),
    createSubColumn('干部绩效平均分', 'avgCadrePerformanceScore', 'avgCadrePerformanceScore', 140),
    createSubColumn('基层绩效平均分', 'avgGrassrootsPerformanceScore', 'avgGrassrootsPerformanceScore', 140),
    createSubColumn('咨询绩效平均分', 'avgConsultingPerformanceScore', 'avgConsultingPerformanceScore', 140),
    createSubColumn('学术绩效平均分', 'avgAcademicPerformanceScore', 'avgAcademicPerformanceScore', 140),
    createSubColumn('渠道绩效平均分', 'avgChannelPerformanceScore', 'avgChannelPerformanceScore', 140),
    createSubColumn('教质绩效平均分', 'avgTeachingQualityPerformanceScore', 'avgTeachingQualityPerformanceScore', 140),
    createSubColumn('市场绩效平均分', 'avgMarketingPerformanceScore', 'avgMarketingPerformanceScore', 140),
    createSubColumn('财务绩效平均分', 'avgFinancialPerformanceScore', 'avgFinancialPerformanceScore', 140),
    createSubColumn('人资绩效平均分', 'avgHRPerformanceScore', 'avgHRPerformanceScore', 140),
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
        管理中心人资部年度核心数据看板-绩效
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

export default PerformancePage;
