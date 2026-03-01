//盛邦人资部年度核心数据看板-职数和学生数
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
interface CampusStaffingAndStudentCountRecord {
  key: string;
  month: number | string;
  campus: string;
  campusStaffCount: number | string;
  cadreCount: number | string;
  grassrootsCount: number | string;
  cadreTargetRatio: number | string;
  cadreActualRatio: number | string;
  consultantCount: number | string;
  academicCount: number | string;
  constructionCount: number | string;
  teachingCount: number | string;
  logisticsCount: number | string;
  studentCount: number | string;
  teacherStudentRatio: number | string;
  firstTierWelfareRatio: number | string;
  postEditingRatio: number | string;
}

const CampusStaffingAndStudentCountPage: React.FC = () => {
  const { currentCampus } = useCampusStore();
  const campusName = currentCampus || '盛邦校区';

  // 初始化数据（12个月 + 合计）
  const [dataSource] = useState<CampusStaffingAndStudentCountRecord[]>([
    {
      key: '1',
      month: 1,
      campus: '盛邦校区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      constructionCount: '',
      teachingCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      firstTierWelfareRatio: '',
      postEditingRatio: '',
    },
    {
      key: '2',
      month: 2,
      campus: '盛师校区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      constructionCount: '',
      teachingCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      firstTierWelfareRatio: '',
      postEditingRatio: '',
    },
    {
      key: '3',
      month: 3,
      campus: '番挥校区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      constructionCount: '',
      teachingCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      firstTierWelfareRatio: '',
      postEditingRatio: '',
    },
    {
      key: '4',
      month: 4,
      campus: '臺师校区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      constructionCount: '',
      teachingCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      firstTierWelfareRatio: '',
      postEditingRatio: '',
    },
    {
      key: '5',
      month: 5,
      campus: '盛师校区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      constructionCount: '',
      teachingCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      firstTierWelfareRatio: '',
      postEditingRatio: '',
    },
    {
      key: '6',
      month: 6,
      campus: '泰养校区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      constructionCount: '',
      teachingCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      firstTierWelfareRatio: '',
      postEditingRatio: '',
    },
    {
      key: '7',
      month: 7,
      campus: '盛师校区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      constructionCount: '',
      teachingCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      firstTierWelfareRatio: '',
      postEditingRatio: '',
    },
    {
      key: '8',
      month: 8,
      campus: '臺师校区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      constructionCount: '',
      teachingCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      firstTierWelfareRatio: '',
      postEditingRatio: '',
    },
    {
      key: '9',
      month: 9,
      campus: '盛挥校区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      constructionCount: '',
      teachingCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      firstTierWelfareRatio: '',
      postEditingRatio: '',
    },
    {
      key: '10',
      month: 10,
      campus: '香师校区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      constructionCount: '',
      teachingCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      firstTierWelfareRatio: '',
      postEditingRatio: '',
    },
    {
      key: '11',
      month: 11,
      campus: '盛邦校区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      constructionCount: '',
      teachingCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      firstTierWelfareRatio: '',
      postEditingRatio: '',
    },
    {
      key: '12',
      month: 12,
      campus: '盛区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      constructionCount: '',
      teachingCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      firstTierWelfareRatio: '',
      postEditingRatio: '',
    },
    {
      key: '13',
      month: '合计',
      campus: '',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      constructionCount: '',
      teachingCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      firstTierWelfareRatio: '',
      postEditingRatio: '',
    },
  ]);

  // 定义表格列
  const columns: ColumnsType<CampusStaffingAndStudentCountRecord> = useMemo(() => [
    {
      title: '月份',
      dataIndex: 'month',
      key: 'month',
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
    createSubColumn('校区职数', 'campusStaffCount', 'campusStaffCount', 100),
    createSubColumn('干部数量', 'cadreCount', 'cadreCount', 100),
    createSubColumn('基层数量', 'grassrootsCount', 'grassrootsCount', 100),
    createSubColumn('干部目标配比', 'cadreTargetRatio', 'cadreTargetRatio', 120),
    createSubColumn('干部实际配比', 'cadreActualRatio', 'cadreActualRatio', 120),
    createSubColumn('咨询人数', 'consultantCount', 'consultantCount', 100),
    createSubColumn('学术人数', 'academicCount', 'academicCount', 100),
    createSubColumn('架造人数', 'constructionCount', 'constructionCount', 100),
    createSubColumn('教成人数', 'teachingCount', 'teachingCount', 100),
    createSubColumn('后勤人数', 'logisticsCount', 'logisticsCount', 100),
    createSubColumn('学生数量', 'studentCount', 'studentCount', 100),
    createSubColumn('师资配比', 'teacherStudentRatio', 'teacherStudentRatio', 100),
    createSubColumn('首福配比', 'firstTierWelfareRatio', 'firstTierWelfareRatio', 100),
    createSubColumn('后编配比', 'postEditingRatio', 'postEditingRatio', 100),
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
        {campusName.replace('校区', '')}人资部年度核心数据看板-职数和学生数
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

export default CampusStaffingAndStudentCountPage;
