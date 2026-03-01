// 校区人资部年度核心数据看板-薪酬及福利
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
interface CampusCompensationDetailRecord {
  key: string;
  month: number | string;
  campus: string;
  totalAnnualCompensation: number | string;
  currentPersonCount: number | string;
  avgAnnualCompensation: number | string;
  cadreTotalCompensation: number | string;
  cadreCount: number | string;
  avgCadreCompensation: number | string;
  cadreCompensationRatio: number | string;
  grassrootsTotalCompensation: number | string;
  grassrootsCount: number | string;
  avgGrassrootsCompensation: number | string;
  grassrootsCompensationRatio: number | string;
  totalAnnualBenefits: number | string;
  avgAnnualBenefits: number | string;
  monthlyIncentiveTotal: number | string;
  temporaryRewardTotal: number | string;
}

const CampusCompensationDetailPage: React.FC = () => {
  const { currentCampus } = useCampusStore();
  const campusName = currentCampus || '盛邦校区';

  // 初始化数据（12个月，每个月5行：咨询、渠道、学术、教质、合计/平均）
  const [dataSource] = useState<CampusCompensationDetailRecord[]>(() => {
    const data: CampusCompensationDetailRecord[] = [];
    const departments = ['咨询', '渠道', '学术', '教质', '合计/平均'];

    for (let month = 1; month <= 12; month++) {
      departments.forEach((dept, index) => {
        const isTotal = dept === '合计/平均';
        data.push({
          key: `${month}-${index}`,
          month: index === 0 ? month : '', // 只在第一行显示月份
          campus: dept,
          totalAnnualCompensation: isTotal ? 0 : '#DIV/0!',
          currentPersonCount: isTotal ? 0 : '#DIV/0!',
          avgAnnualCompensation: '#DIV/0!',
          cadreTotalCompensation: isTotal ? 0 : '#DIV/0!',
          cadreCount: isTotal ? 0 : '#DIV/0!',
          avgCadreCompensation: '#DIV/0!',
          cadreCompensationRatio: '#DIV/0!',
          grassrootsTotalCompensation: isTotal ? 0 : '#DIV/0!',
          grassrootsCount: isTotal ? 0 : '#DIV/0!',
          avgGrassrootsCompensation: '#DIV/0!',
          grassrootsCompensationRatio: '#DIV/0!',
          totalAnnualBenefits: isTotal ? 0 : '#DIV/0!',
          avgAnnualBenefits: '#DIV/0!',
          monthlyIncentiveTotal: isTotal ? 0 : '#DIV/0!',
          temporaryRewardTotal: isTotal ? 0 : '#DIV/0!',
        });
      });
    }
    return data;
  });

  // 定义表格列
  const columns: ColumnsType<CampusCompensationDetailRecord> = useMemo(() => [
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
    createSubColumn('年度薪酬总额', 'totalAnnualCompensation', 'totalAnnualCompensation', 130),
    createSubColumn('现有人数', 'currentPersonCount', 'currentPersonCount', 100),
    createSubColumn('人均年度薪酬', 'avgAnnualCompensation', 'avgAnnualCompensation', 130),
    createSubColumn('干部总薪酬', 'cadreTotalCompensation', 'cadreTotalCompensation', 120),
    createSubColumn('干部人数', 'cadreCount', 'cadreCount', 100),
    createSubColumn('干部平均薪酬', 'avgCadreCompensation', 'avgCadreCompensation', 130),
    createSubColumn('干部薪酬占比', 'cadreCompensationRatio', 'cadreCompensationRatio', 130),
    createSubColumn('基层总薪酬', 'grassrootsTotalCompensation', 'grassrootsTotalCompensation', 120),
    createSubColumn('基层人数', 'grassrootsCount', 'grassrootsCount', 100),
    createSubColumn('基层平均薪酬', 'avgGrassrootsCompensation', 'avgGrassrootsCompensation', 130),
    createSubColumn('基层薪酬占比', 'grassrootsCompensationRatio', 'grassrootsCompensationRatio', 130),
    createSubColumn('年度福利总额', 'totalAnnualBenefits', 'totalAnnualBenefits', 130),
    createSubColumn('人均年度福利总额', 'avgAnnualBenefits', 'avgAnnualBenefits', 150),
    createSubColumn('月度激励总额', 'monthlyIncentiveTotal', 'monthlyIncentiveTotal', 130),
    createSubColumn('临时奖励总额', 'temporaryRewardTotal', 'temporaryRewardTotal', 130),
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
          /* 月份和校区列的数据单元格为白色 */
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

export default CampusCompensationDetailPage;

