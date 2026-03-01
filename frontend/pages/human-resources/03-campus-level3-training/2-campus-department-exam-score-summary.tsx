//XX校区XX部门考试成绩汇总表
import React, { useState, useMemo } from 'react';
import { Card, Table, Row, Col, Input, Typography } from 'antd';
import type { ColumnsType } from 'antd/es/table';
import { useCampusStore } from '@/stores/campusStore';

const { Text } = Typography;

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
interface ExamScoreRecord {
  key: string;
  participant: string;
  theoreticalScore: number | string;
  practicalScore: number | string;
  overallScore: number | string;
  rank: number | string;
  remarks: string;
}

const CampusDepartmentExamScoreSummaryPage: React.FC = () => {
  const { currentCampus } = useCampusStore();
  const campusName = currentCampus || '盛邦校区';
  const [department] = useState(''); // 部门名称，可以根据需要设置

  // 初始化数据（20行）
  const [dataSource] = useState<ExamScoreRecord[]>(() => {
    const data: ExamScoreRecord[] = [];
    for (let i = 1; i <= 20; i++) {
      data.push({
        key: `row-${i}`,
        participant: '',
        theoreticalScore: '',
        practicalScore: '',
        overallScore: '',
        rank: '',
        remarks: '',
      });
    }
    return data;
  });

  // 定义表格列
  const columns: ColumnsType<ExamScoreRecord> = useMemo(() => [
    {
      title: '参训人员',
      dataIndex: 'participant',
      key: 'participant',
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
    createSubColumn('理论成绩', 'theoreticalScore', 'theoreticalScore', 100),
    createSubColumn('实操成绩', 'practicalScore', 'practicalScore', 100),
    createSubColumn('综合得分', 'overallScore', 'overallScore', 100),
    createSubColumn('排名', 'rank', 'rank', 80),
    {
      title: '备注',
      dataIndex: 'remarks',
      key: 'remarks',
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
          textAlign: 'center',
          fontSize: '20px',
          fontWeight: 'bold',
          padding: '16px',
          backgroundColor: '#fffacd',
          borderRadius: 4,
          border: '1px solid #d9d9d9',
        }}
      >
        {campusName}{department ? department : 'XX部门'}考试成绩汇总表
      </div>

      <Card>
        {/* 汇总信息区域 */}
        <div style={{ marginBottom: 24 }}>
          <Row gutter={[16, 16]}>
            <Col span={12}>
              <div style={{ display: 'flex', alignItems: 'center', marginBottom: 8 }}>
                <Text strong style={{ width: 120 }}>培训日期：</Text>
                <Input placeholder="___年___月___日" style={{ flex: 1 }} />
              </div>
            </Col>
            <Col span={12}>
              <div style={{ display: 'flex', alignItems: 'center', marginBottom: 8 }}>
                <Text strong style={{ width: 120 }}>培训时长(小时)：</Text>
                <Input style={{ flex: 1 }} />
              </div>
            </Col>
            <Col span={12}>
              <div style={{ display: 'flex', alignItems: 'center', marginBottom: 8 }}>
                <Text strong style={{ width: 120 }}>应参加人数：</Text>
                <Input style={{ flex: 1 }} />
              </div>
            </Col>
            <Col span={12}>
              <div style={{ display: 'flex', alignItems: 'center', marginBottom: 8 }}>
                <Text strong style={{ width: 120 }}>实际参加人数：</Text>
                <Input style={{ flex: 1 }} />
              </div>
            </Col>
            <Col span={12}>
              <div style={{ display: 'flex', alignItems: 'center', marginBottom: 8 }}>
                <Text strong style={{ width: 120 }}>平均培训时长：</Text>
                <Input value="#DIV/0!" readOnly style={{ flex: 1, backgroundColor: '#f5f5f5' }} />
              </div>
            </Col>
            <Col span={12}>
              <div style={{ display: 'flex', alignItems: 'center', marginBottom: 8 }}>
                <Text strong style={{ width: 120 }}>平均分：</Text>
                <div style={{ flex: 1, padding: '4px 11px', border: '1px solid #d9d9d9', borderRadius: '6px', backgroundColor: '#f5f5f5' }}>
                  <Text type="secondary" style={{ fontSize: '12px' }}>总分数÷实际参加人数</Text>
                </div>
              </div>
            </Col>
            <Col span={12}>
              <div style={{ display: 'flex', alignItems: 'center', marginBottom: 8 }}>
                <Text strong style={{ width: 120 }}>总花费：</Text>
                <Input style={{ flex: 1 }} />
              </div>
            </Col>
            <Col span={12}>
              <div style={{ display: 'flex', alignItems: 'center', marginBottom: 8 }}>
                <Text strong style={{ width: 120 }}>人均成本：</Text>
                <div style={{ flex: 1, padding: '4px 11px', border: '1px solid #d9d9d9', borderRadius: '6px', backgroundColor: '#f5f5f5' }}>
                  <Text type="secondary" style={{ fontSize: '12px' }}>总花费÷实际参加人数</Text>
                </div>
              </div>
            </Col>
            <Col span={12}>
              <div style={{ display: 'flex', alignItems: 'center', marginBottom: 8 }}>
                <Text strong style={{ width: 120 }}>合格率：</Text>
                <div style={{ flex: 1, padding: '4px 11px', border: '1px solid #d9d9d9', borderRadius: '6px', backgroundColor: '#f5f5f5' }}>
                  <Text type="secondary" style={{ fontSize: '12px' }}>合格人数÷实际参加人数×100%</Text>
                </div>
              </div>
            </Col>
            <Col span={12}>
              <div style={{ display: 'flex', alignItems: 'center', marginBottom: 8 }}>
                <Text strong style={{ width: 120 }}></Text>
                <Input style={{ flex: 1 }} />
              </div>
            </Col>
          </Row>
        </div>

        {/* 数据表格 */}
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

        {/* 备注说明 */}
        <div style={{ marginTop: 24, padding: '16px', backgroundColor: '#f9f9f9', borderRadius: 4 }}>
          <Text strong>备注：</Text>
          <ul style={{ marginTop: 8, marginBottom: 0, paddingLeft: 20 }}>
            <li>第一名和倒数第一名用黄色进行标注</li>
            <li>排名由第一名依次往下</li>
          </ul>
        </div>

        <style>{`
          /* 所有表头都是浅绿色 */
          .ant-table-thead > tr > th {
            background-color: #d4edda !important;
            font-weight: bold;
            text-align: center;
            border: 1px solid #b3d9c3 !important;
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

export default CampusDepartmentExamScoreSummaryPage;
