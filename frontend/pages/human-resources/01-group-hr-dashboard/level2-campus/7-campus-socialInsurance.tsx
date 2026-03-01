//盛邦人资部年度核心数据看板-社保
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
interface CampusSocialInsuranceRecord {
  key: string;
  serialNumber: number | string;
  campus: string;
  shouldInsuredCount: number | string;
  actualInsuredCount: number | string;
  insuranceRate: number | string;
  totalPayment: number | string;
  unitPaymentTotal: number | string;
  individualPaymentTotal: number | string;
  serviceFee: number | string;
}

const CampusSocialInsurancePage: React.FC = () => {
  const { currentCampus } = useCampusStore();
  const campusName = currentCampus || '盛邦校区';

  // 初始化数据（12个月 + 合计）
  const [dataSource] = useState<CampusSocialInsuranceRecord[]>([
    {
      key: '1',
      serialNumber: 1,
      campus: campusName,
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalPayment: '',
      unitPaymentTotal: '',
      individualPaymentTotal: '',
      serviceFee: '',
    },
    {
      key: '2',
      serialNumber: 2,
      campus: campusName,
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalPayment: '',
      unitPaymentTotal: '',
      individualPaymentTotal: '',
      serviceFee: '',
    },
    {
      key: '3',
      serialNumber: 3,
      campus: campusName,
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalPayment: '',
      unitPaymentTotal: '',
      individualPaymentTotal: '',
      serviceFee: '',
    },
    {
      key: '4',
      serialNumber: 4,
      campus: campusName,
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalPayment: '',
      unitPaymentTotal: '',
      individualPaymentTotal: '',
      serviceFee: '',
    },
    {
      key: '5',
      serialNumber: 5,
      campus: campusName,
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalPayment: '',
      unitPaymentTotal: '',
      individualPaymentTotal: '',
      serviceFee: '',
    },
    {
      key: '6',
      serialNumber: 6,
      campus: campusName,
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalPayment: '',
      unitPaymentTotal: '',
      individualPaymentTotal: '',
      serviceFee: '',
    },
    {
      key: '7',
      serialNumber: 7,
      campus: campusName,
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalPayment: '',
      unitPaymentTotal: '',
      individualPaymentTotal: '',
      serviceFee: '',
    },
    {
      key: '8',
      serialNumber: 8,
      campus: campusName,
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalPayment: '',
      unitPaymentTotal: '',
      individualPaymentTotal: '',
      serviceFee: '',
    },
    {
      key: '9',
      serialNumber: 9,
      campus: campusName,
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalPayment: '',
      unitPaymentTotal: '',
      individualPaymentTotal: '',
      serviceFee: '',
    },
    {
      key: '10',
      serialNumber: 10,
      campus: campusName,
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalPayment: '',
      unitPaymentTotal: '',
      individualPaymentTotal: '',
      serviceFee: '',
    },
    {
      key: '11',
      serialNumber: 11,
      campus: campusName,
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalPayment: '',
      unitPaymentTotal: '',
      individualPaymentTotal: '',
      serviceFee: '',
    },
    {
      key: '12',
      serialNumber: 12,
      campus: campusName,
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalPayment: '',
      unitPaymentTotal: '',
      individualPaymentTotal: '',
      serviceFee: '',
    },
    {
      key: '13',
      serialNumber: '',
      campus: '合计',
      shouldInsuredCount: '',
      actualInsuredCount: '',
      insuranceRate: '',
      totalPayment: '',
      unitPaymentTotal: '',
      individualPaymentTotal: '',
      serviceFee: '',
    },
  ]);

  // 定义表格列
  const columns: ColumnsType<CampusSocialInsuranceRecord> = useMemo(() => [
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
    createSubColumn('应参保人数', 'shouldInsuredCount', 'shouldInsuredCount', 120),
    createSubColumn('实际参保人数', 'actualInsuredCount', 'actualInsuredCount', 120),
    createSubColumn('参保率', 'insuranceRate', 'insuranceRate', 100),
    createSubColumn('缴纳总额', 'totalPayment', 'totalPayment', 120),
    createSubColumn('单位缴纳总额', 'unitPaymentTotal', 'unitPaymentTotal', 130),
    createSubColumn('个人缴纳总额', 'individualPaymentTotal', 'individualPaymentTotal', 130),
    createSubColumn('服务费', 'serviceFee', 'serviceFee', 100),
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
        {campusName.replace('校区', '')}人资部年度核心数据看板-社保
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

export default CampusSocialInsurancePage;
