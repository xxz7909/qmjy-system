//盛邦人资部年度核心数据看板-薪酬及福利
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
interface CampusCompensationBenefitsRecord {
  key: string;
  serialNumber: number | string;
  campus: string;
  totalAnnualCompensation: number | string;
  avgAnnualCompensation: number | string;
  avgCadreCompensation: number | string;
  cadreCompensationRatio: number | string;
  avgGrassrootsCompensation: number | string;
  grassrootsCompensationRatio: number | string;
  totalAnnualBenefits: number | string;
  avgAnnualBenefits: number | string;
}

const CampusCompensationBenefitsPage: React.FC = () => {
  const { currentCampus } = useCampusStore();
  const campusName = currentCampus || '盛邦校区';

  // 初始化数据（12个月 + 合计）
  const [dataSource] = useState<CampusCompensationBenefitsRecord[]>([
    {
      key: '1',
      serialNumber: 1,
      campus: campusName,
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      cadreCompensationRatio: '',
      avgGrassrootsCompensation: '',
      grassrootsCompensationRatio: '',
      totalAnnualBenefits: '',
      avgAnnualBenefits: '',
    },
    {
      key: '2',
      serialNumber: 2,
      campus: campusName,
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      cadreCompensationRatio: '',
      avgGrassrootsCompensation: '',
      grassrootsCompensationRatio: '',
      totalAnnualBenefits: '',
      avgAnnualBenefits: '',
    },
    {
      key: '3',
      serialNumber: 3,
      campus: campusName,
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      cadreCompensationRatio: '',
      avgGrassrootsCompensation: '',
      grassrootsCompensationRatio: '',
      totalAnnualBenefits: '',
      avgAnnualBenefits: '',
    },
    {
      key: '4',
      serialNumber: 4,
      campus: campusName,
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      cadreCompensationRatio: '',
      avgGrassrootsCompensation: '',
      grassrootsCompensationRatio: '',
      totalAnnualBenefits: '',
      avgAnnualBenefits: '',
    },
    {
      key: '5',
      serialNumber: 5,
      campus: campusName,
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      cadreCompensationRatio: '',
      avgGrassrootsCompensation: '',
      grassrootsCompensationRatio: '',
      totalAnnualBenefits: '',
      avgAnnualBenefits: '',
    },
    {
      key: '6',
      serialNumber: 6,
      campus: campusName,
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      cadreCompensationRatio: '',
      avgGrassrootsCompensation: '',
      grassrootsCompensationRatio: '',
      totalAnnualBenefits: '',
      avgAnnualBenefits: '',
    },
    {
      key: '7',
      serialNumber: 7,
      campus: campusName,
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      cadreCompensationRatio: '',
      avgGrassrootsCompensation: '',
      grassrootsCompensationRatio: '',
      totalAnnualBenefits: '',
      avgAnnualBenefits: '',
    },
    {
      key: '8',
      serialNumber: 8,
      campus: campusName,
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      cadreCompensationRatio: '',
      avgGrassrootsCompensation: '',
      grassrootsCompensationRatio: '',
      totalAnnualBenefits: '',
      avgAnnualBenefits: '',
    },
    {
      key: '9',
      serialNumber: 9,
      campus: campusName,
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      cadreCompensationRatio: '',
      avgGrassrootsCompensation: '',
      grassrootsCompensationRatio: '',
      totalAnnualBenefits: '',
      avgAnnualBenefits: '',
    },
    {
      key: '10',
      serialNumber: 10,
      campus: campusName,
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      cadreCompensationRatio: '',
      avgGrassrootsCompensation: '',
      grassrootsCompensationRatio: '',
      totalAnnualBenefits: '',
      avgAnnualBenefits: '',
    },
    {
      key: '11',
      serialNumber: 11,
      campus: campusName,
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      cadreCompensationRatio: '',
      avgGrassrootsCompensation: '',
      grassrootsCompensationRatio: '',
      totalAnnualBenefits: '',
      avgAnnualBenefits: '',
    },
    {
      key: '12',
      serialNumber: 12,
      campus: campusName,
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      cadreCompensationRatio: '',
      avgGrassrootsCompensation: '',
      grassrootsCompensationRatio: '',
      totalAnnualBenefits: '',
      avgAnnualBenefits: '',
    },
    {
      key: '13',
      serialNumber: '',
      campus: '合计',
      totalAnnualCompensation: '',
      avgAnnualCompensation: '',
      avgCadreCompensation: '',
      cadreCompensationRatio: '',
      avgGrassrootsCompensation: '',
      grassrootsCompensationRatio: '',
      totalAnnualBenefits: '',
      avgAnnualBenefits: '',
    },
  ]);

  // 定义表格列
  const columns: ColumnsType<CampusCompensationBenefitsRecord> = useMemo(() => [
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
    createSubColumn('年度薪酬总额', 'totalAnnualCompensation', 'totalAnnualCompensation', 130),
    createSubColumn('人均年度薪酬', 'avgAnnualCompensation', 'avgAnnualCompensation', 130),
    createSubColumn('干部平均薪酬', 'avgCadreCompensation', 'avgCadreCompensation', 130),
    createSubColumn('干部薪酬占比', 'cadreCompensationRatio', 'cadreCompensationRatio', 130),
    createSubColumn('基层平均薪酬', 'avgGrassrootsCompensation', 'avgGrassrootsCompensation', 130),
    createSubColumn('基层薪酬占比', 'grassrootsCompensationRatio', 'grassrootsCompensationRatio', 130),
    createSubColumn('年度福利总额', 'totalAnnualBenefits', 'totalAnnualBenefits', 130),
    createSubColumn('人均年度福利总额', 'avgAnnualBenefits', 'avgAnnualBenefits', 150),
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
        {campusName.replace('校区', '')}人资部年度核心数据看板-薪酬及福利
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

export default CampusCompensationBenefitsPage;
