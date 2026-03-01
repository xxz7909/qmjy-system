// 校区人资部年度核心数据看板-招聘及入职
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
interface CampusRecruitmentDetailRecord {
  key: string;
  date: number | string;
  department: string;
  authorizedHeadcount: number | string;
  currentHeadcount: number | string;
  requiredHeadcount: number | string;
  // 简历数
  resumeCountBoss: number | string;
  resumeCountZhiLian: number | string;
  // 邀约人数
  invitedCountBoss: number | string;
  invitedCountZhiLian: number | string;
  // 面试人数
  interviewCountBoss: number | string;
  interviewCountZhiLian: number | string;
  // 面试上门率
  interviewAttendanceRateBoss: number | string;
  interviewAttendanceRateZhiLian: number | string;
  // 入职人数
  onboardingCountBoss: number | string;
  onboardingCountZhiLian: number | string;
  // 其他
  recruitmentCompletionRate: number | string;
  overallOnboardingRate: number | string;
  newEmployeeRetentionCount: number | string;
  newEmployeeRetentionRate: number | string;
}

const CampusRecruitmentDetailPage: React.FC = () => {
  const { currentCampus } = useCampusStore();
  const campusName = currentCampus || '盛邦校区';

  // 初始化数据（31个日期，每个日期5行：咨询、渠道、学术、教质、合计/平均）
  const [dataSource] = useState<CampusRecruitmentDetailRecord[]>(() => {
    const data: CampusRecruitmentDetailRecord[] = [];
    const departments = ['咨询', '渠道', '学术', '教质', '合计/平均'];

    for (let date = 1; date <= 31; date++) {
      departments.forEach((dept, index) => {
        data.push({
          key: `${date}-${index}`,
          date: index === 0 ? date : '', // 只在第一行显示日期
          department: dept,
          authorizedHeadcount: '',
          currentHeadcount: '',
          requiredHeadcount: '',
          resumeCountBoss: '',
          resumeCountZhiLian: '',
          invitedCountBoss: '',
          invitedCountZhiLian: '',
          interviewCountBoss: '',
          interviewCountZhiLian: '',
          interviewAttendanceRateBoss: '',
          interviewAttendanceRateZhiLian: '',
          onboardingCountBoss: '',
          onboardingCountZhiLian: '',
          recruitmentCompletionRate: '#DIV/0!',
          overallOnboardingRate: '#DIV/0!',
          newEmployeeRetentionCount: '',
          newEmployeeRetentionRate: '#DIV/0!',
        });
      });
    }
    return data;
  });

  // 定义表格列（多级表头）
  const columns: ColumnsType<CampusRecruitmentDetailRecord> = useMemo(() => [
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
    createSubColumn('编制职数', 'authorizedHeadcount', 'authorizedHeadcount', 100),
    createSubColumn('现有职数', 'currentHeadcount', 'currentHeadcount', 100),
    createSubColumn('需招聘职数', 'requiredHeadcount', 'requiredHeadcount', 120),
    {
      title: '简历数',
      key: 'resumeCount',
      align: 'center',
      children: [
        createSubColumn('boss', 'resumeCountBoss', 'resumeCountBoss', 80),
        createSubColumn('智联', 'resumeCountZhiLian', 'resumeCountZhiLian', 80),
      ],
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda',
          fontWeight: 'bold',
          textAlign: 'center',
        },
      }),
    },
    {
      title: '邀约人数',
      key: 'invitedCount',
      align: 'center',
      children: [
        createSubColumn('boss', 'invitedCountBoss', 'invitedCountBoss', 80),
        createSubColumn('智联', 'invitedCountZhiLian', 'invitedCountZhiLian', 80),
      ],
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda',
          fontWeight: 'bold',
          textAlign: 'center',
        },
      }),
    },
    {
      title: '面试人数',
      key: 'interviewCount',
      align: 'center',
      children: [
        createSubColumn('boss', 'interviewCountBoss', 'interviewCountBoss', 80),
        createSubColumn('智联', 'interviewCountZhiLian', 'interviewCountZhiLian', 80),
      ],
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda',
          fontWeight: 'bold',
          textAlign: 'center',
        },
      }),
    },
    {
      title: '面试上门率',
      key: 'interviewAttendanceRate',
      align: 'center',
      children: [
        createSubColumn('boss', 'interviewAttendanceRateBoss', 'interviewAttendanceRateBoss', 100),
        createSubColumn('智联', 'interviewAttendanceRateZhiLian', 'interviewAttendanceRateZhiLian', 100),
      ],
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda',
          fontWeight: 'bold',
          textAlign: 'center',
        },
      }),
    },
    {
      title: '入职人数',
      key: 'onboardingCount',
      align: 'center',
      children: [
        createSubColumn('boss', 'onboardingCountBoss', 'onboardingCountBoss', 80),
        createSubColumn('智联', 'onboardingCountZhiLian', 'onboardingCountZhiLian', 80),
      ],
      onHeaderCell: () => ({
        style: {
          backgroundColor: '#d4edda',
          fontWeight: 'bold',
          textAlign: 'center',
        },
      }),
    },
    createSubColumn('招聘完成率', 'recruitmentCompletionRate', 'recruitmentCompletionRate', 120),
    createSubColumn('总入职率', 'overallOnboardingRate', 'overallOnboardingRate', 120),
    createSubColumn('新员工留存数', 'newEmployeeRetentionCount', 'newEmployeeRetentionCount', 120),
    createSubColumn('新员工留存率', 'newEmployeeRetentionRate', 'newEmployeeRetentionRate', 120),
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
        {campusName.replace('校区', '')}人资部年度核心数据看板-招聘及入职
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
          /* 第一行表头（主分类）保持浅绿色 */
          .ant-table-thead > tr:first-child > th {
            background-color: #d4edda !important;
          }
          /* 第二行表头（子列）保持浅绿色 */
          .ant-table-thead > tr:last-child > th {
            background-color: #d4edda !important;
          }
          /* 日期和部门列的数据单元格为白色 */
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

export default CampusRecruitmentDetailPage;

