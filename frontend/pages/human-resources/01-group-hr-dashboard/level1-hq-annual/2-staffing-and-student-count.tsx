// 管理中心人资部年度核心数据看板-职数和学生数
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
interface StaffingAndStudentCountRecord {
  key: string;
  serialNumber: number;
  campus: string;
  campusStaffCount: number | string;
  cadreCount: number | string;
  grassrootsCount: number | string;
  cadreTargetRatio: number | string;
  cadreActualRatio: number | string;
  consultantCount: number | string;
  academicCount: number | string;
  channelCount: number | string;
  teachingQualityCount: number | string;
  logisticsCount: number | string;
  studentCount: number | string;
  teacherStudentRatio: number | string;
  frontendRatio: number | string;
  backendRatio: number | string;
}

const StaffingAndStudentCountPage: React.FC = () => {
  // 初始化数据
  const [dataSource] = useState<StaffingAndStudentCountRecord[]>([
    {
      key: '1',
      serialNumber: 1,
      campus: '管理中心',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      channelCount: '',
      teachingQualityCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      frontendRatio: '',
      backendRatio: '',
    },
    {
      key: '2',
      serialNumber: 2,
      campus: '盛邦校区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      channelCount: '',
      teachingQualityCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      frontendRatio: '',
      backendRatio: '',
    },
    {
      key: '3',
      serialNumber: 3,
      campus: '冀美校区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      channelCount: '',
      teachingQualityCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      frontendRatio: '',
      backendRatio: '',
    },
    {
      key: '4',
      serialNumber: 4,
      campus: '石美校区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      channelCount: '',
      teachingQualityCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      frontendRatio: '',
      backendRatio: '',
    },
    {
      key: '5',
      serialNumber: 5,
      campus: '晋美校区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      channelCount: '',
      teachingQualityCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      frontendRatio: '',
      backendRatio: '',
    },
    {
      key: '6',
      serialNumber: 6,
      campus: '原美校区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      channelCount: '',
      teachingQualityCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      frontendRatio: '',
      backendRatio: '',
    },
    {
      key: '7',
      serialNumber: 7,
      campus: '太美校区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      channelCount: '',
      teachingQualityCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      frontendRatio: '',
      backendRatio: '',
    },
    {
      key: '8',
      serialNumber: 8,
      campus: '桂美校区',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      channelCount: '',
      teachingQualityCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      frontendRatio: '',
      backendRatio: '',
    },
    {
      key: '9',
      serialNumber: 9,
      campus: '合计',
      campusStaffCount: '',
      cadreCount: '',
      grassrootsCount: '',
      cadreTargetRatio: '',
      cadreActualRatio: '',
      consultantCount: '',
      academicCount: '',
      channelCount: '',
      teachingQualityCount: '',
      logisticsCount: '',
      studentCount: '',
      teacherStudentRatio: '',
      frontendRatio: '',
      backendRatio: '',
    },
  ]);

  // 定义表格列
  const columns: ColumnsType<StaffingAndStudentCountRecord> = useMemo(() => [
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
    createSubColumn('校区职数', 'campusStaffCount', 'campusStaffCount', 100),
    createSubColumn('干部数量', 'cadreCount', 'cadreCount', 100),
    createSubColumn('基层数量', 'grassrootsCount', 'grassrootsCount', 100),
    createSubColumn('干部目标配比', 'cadreTargetRatio', 'cadreTargetRatio', 120),
    createSubColumn('干部实际配比', 'cadreActualRatio', 'cadreActualRatio', 120),
    createSubColumn('咨询人数', 'consultantCount', 'consultantCount', 100),
    createSubColumn('学术人数', 'academicCount', 'academicCount', 100),
    createSubColumn('渠道人数', 'channelCount', 'channelCount', 100),
    createSubColumn('教质人数', 'teachingQualityCount', 'teachingQualityCount', 100),
    createSubColumn('后勤人数', 'logisticsCount', 'logisticsCount', 100),
    createSubColumn('学生数量', 'studentCount', 'studentCount', 100),
    createSubColumn('师资配比', 'teacherStudentRatio', 'teacherStudentRatio', 100),
    createSubColumn('前端配比', 'frontendRatio', 'frontendRatio', 100),
    createSubColumn('后端配比', 'backendRatio', 'backendRatio', 100),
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
        管理中心人资部年度核心数据看板-职数和学生数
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
          /* 序号和校区列的数据单元格为黄色 */
          .ant-table-tbody > tr > td.ant-table-cell-fix-left {
            background-color: #fffacd !important;
            border: 1px solid #e6d9a5 !important;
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

export default StaffingAndStudentCountPage;
