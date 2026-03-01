/**
 * 003校区各咨询师数据汇总 V2
 * 
 * 4个Tab：
 * - Tab1: 校区汇总 - 所有媒体来源汇总
 * - Tab2: 网络媒体 - SEM/新媒体/市场口碑/合作伙伴/免费推广
 * - Tab3: 渠道 - 渠道平台明细
 * - Tab4: 口碑 - 口碑平台明细
 * 
 * 功能特点：
 * - 接入全局校区选择器
 * - 自动从咨询量录入系统获取实际数据
 * - 支持手动填写计划数据
 */

import React, { useState, useEffect, useMemo, useCallback } from 'react';
import { Tabs, Card, Spin, message, Select, InputNumber, Table, Typography, Space, Button, Tooltip, Statistic, Row, Col } from 'antd';
import { ReloadOutlined, SaveOutlined, QuestionCircleOutlined, DownloadOutlined } from '@ant-design/icons';
import type { TableProps } from 'antd';
import { useCampusStore } from '@/stores/campusStore';
import { normalizeCampusName } from '@/utils/campusSort';
import {
  getFullPageData,
  savePlanData,
  formatPercent,
  formatMoney,
  formatNumber,
  getMonthLabel,
  calculateYearSummary,
} from '@/services/consult/consultantDataSummaryV2';
import type {
  FullPageResponse,
  TabResponse,
  MonthBlock,
  ConsultantRowData,
  SummaryStats,
  SourceStats,
} from '@/services/consult/consultantDataSummaryV2';
import styles from './index.module.css';

const { Title, Text } = Typography;

// ==================== 类型定义 ====================

interface TableRowData {
  key: string;
  rowType: 'month-summary' | 'consultant';
  月份: number;
  校区: string;
  咨询师: string;
  咨询师职数: number;
  // 动态字段
  [key: string]: any;
}

// ==================== 子组件：数据表格 ====================

interface DataTableProps {
  tabData: TabResponse | null;
  loading: boolean;
  onSavePlan: (data: any) => Promise<void>;
}

const DataTable: React.FC<DataTableProps> = ({ tabData, loading, onSavePlan }) => {
  const [editingCell, setEditingCell] = useState<string | null>(null);
  const [editValue, setEditValue] = useState<number>(0);

  // 将MonthBlock数据转换为表格行
  const tableData = useMemo(() => {
    if (!tabData?.月度数据) return [];
    
    const rows: TableRowData[] = [];
    
    tabData.月度数据.forEach((block, blockIndex) => {
      // 添加月汇总行
      rows.push({
        key: `summary-${block.月份}`,
        rowType: 'month-summary',
        ...flattenRowData(block.月汇总, tabData.tab_name),
      });
      
      // 添加各咨询师行
      block.咨询师数据.forEach((consultant, idx) => {
        rows.push({
          key: `consultant-${block.月份}-${idx}`,
          rowType: 'consultant',
          ...flattenRowData(consultant, tabData.tab_name),
        });
      });
    });
    
    return rows;
  }, [tabData]);

  // 展平行数据
  function flattenRowData(row: ConsultantRowData, tabName: string): TableRowData {
    const base: any = {
      月份: row.月份,
      校区: row.校区,
      咨询师: row.咨询师,
      咨询师职数: row.咨询师职数,
    };

    // 根据tab类型展平嵌套数据
    const primaryStats = 
      row.所有媒体来源 || row.网络媒体 || row.渠道平台 || row.口碑平台;
    
    if (primaryStats) {
      base['计划收入'] = primaryStats.计划收入;
      base['实际收入'] = primaryStats.实际收入;
      base['收入完成率'] = primaryStats.收入完成率;
      base['计划招生'] = primaryStats.计划招生;
      base['实际招生'] = primaryStats.实际招生;
      base['总转化率'] = primaryStats.总转化率;
      base['退费数'] = primaryStats.退费数;
      base['上门量'] = primaryStats.上门量;
      base['上门率'] = primaryStats.上门率;
      base['咨询量'] = primaryStats.咨询量;
    }

    // 展平分来源数据
    const sourceFields = ['SEM', '新媒体', '市场口碑', '合作伙伴', '免费推广', '渠道',
                          '咨询口碑', '教质口碑', '学术口碑', '校园口碑', '其他口碑'];
    
    sourceFields.forEach(source => {
      const stats = (row as any)[source] as SourceStats | undefined;
      if (stats) {
        base[`${source}_实际收入`] = stats.实际收入;
        base[`${source}_报名转化率`] = stats.报名转化率;
        base[`${source}_实际招生`] = stats.实际招生;
        base[`${source}_上门率`] = stats.上门率;
        base[`${source}_上门量`] = stats.上门量;
        base[`${source}_咨询量`] = stats.咨询量;
      }
    });

    return base as TableRowData;
  }

  // 处理单元格编辑
  const handleCellEdit = async (record: TableRowData, field: string, value: number) => {
    if (record.rowType === 'month-summary') {
      message.warning('汇总行不可编辑');
      return;
    }

    try {
      await onSavePlan({
        campus: record.校区,
        year: tabData?.年份,
        month: record.月份,
        consultant: record.咨询师,
        plan_income: field === '计划收入' ? value : undefined,
        plan_enrollment: field === '计划招生' ? value : undefined,
        staff_count: field === '咨询师职数' ? value : undefined,
      });
      message.success('保存成功');
    } catch (error) {
      message.error('保存失败');
    }
    setEditingCell(null);
  };

  // 渲染可编辑单元格
  const renderEditableCell = (record: TableRowData, field: string, value: number) => {
    const cellKey = `${record.key}-${field}`;
    const isEditing = editingCell === cellKey;
    const isEditable = record.rowType === 'consultant';

    if (isEditing) {
      return (
        <InputNumber
          size="small"
          value={editValue}
          onChange={(v) => setEditValue(v || 0)}
          onBlur={() => handleCellEdit(record, field, editValue)}
          onPressEnter={() => handleCellEdit(record, field, editValue)}
          autoFocus
          style={{ width: '100%' }}
        />
      );
    }

    return (
      <div
        className={isEditable ? styles.editableCell : ''}
        onClick={() => {
          if (isEditable) {
            setEditingCell(cellKey);
            setEditValue(value || 0);
          }
        }}
      >
        {field === '计划收入' ? formatMoney(value) : formatNumber(value)}
      </div>
    );
  };

  // 构建列配置
  const columns: TableProps<TableRowData>['columns'] = useMemo(() => {
    if (!tabData?.columns) return [];

    const buildColumn = (col: any, parentKey?: string): any => {
      const key = parentKey ? `${parentKey}_${col.key}` : col.key;
      
      if (col.children && col.children.length > 0) {
        return {
          title: col.title,
          children: col.children.map((child: any) => buildColumn(child, col.key)),
        };
      }

      const isRateField = ['收入完成率', '总转化率', '上门率', '报名转化率'].includes(col.key);
      const isMoneyField = ['计划收入', '实际收入'].includes(col.key) || col.key.includes('实际收入');
      const isEditable = col.editable;

      return {
        title: col.title,
        dataIndex: parentKey ? `${parentKey}_${col.key}` : col.key,
        key: key,
        width: col.width || 80,
        fixed: col.fixed,
        align: 'right' as const,
        render: (value: any, record: TableRowData) => {
          if (isEditable) {
            return renderEditableCell(record, parentKey ? `${parentKey}_${col.key}` : col.key, value);
          }
          if (isRateField) {
            return formatPercent(value);
          }
          if (isMoneyField) {
            return formatMoney(value);
          }
          return formatNumber(value);
        },
      };
    };

    // 固定列
    const fixedColumns: TableProps<TableRowData>['columns'] = [
      {
        title: '月份',
        dataIndex: '月份',
        key: '月份',
        width: 60,
        fixed: 'left',
        render: (value: number) => getMonthLabel(value),
      },
      {
        title: '咨询师',
        dataIndex: '咨询师',
        key: '咨询师',
        width: 80,
        fixed: 'left',
        render: (value: string, record: TableRowData) => (
          <span style={{ fontWeight: record.rowType === 'month-summary' ? 'bold' : 'normal' }}>
            {value}
          </span>
        ),
      },
    ];

    // 从tab columns构建动态列
    const dynamicColumns = tabData.columns
      .filter(col => !['月份', '校区'].includes(col.key))
      .map(col => buildColumn(col));

    return [...fixedColumns, ...dynamicColumns];
  }, [tabData, editingCell, editValue]);

  // 行样式
  const rowClassName = (record: TableRowData) => {
    if (record.rowType === 'month-summary') {
      return styles.summaryRow;
    }
    return '';
  };

  return (
    <Table<TableRowData>
      columns={columns}
      dataSource={tableData}
      loading={loading}
      rowClassName={rowClassName}
      size="small"
      scroll={{ x: 'max-content', y: 600 }}
      pagination={false}
      bordered
    />
  );
};

// ==================== 主组件 ====================

const ConsultantDataSummaryV2: React.FC = () => {
  const { currentCampus, getAllCampuses, loadCampusesFromConfig, setCampus } = useCampusStore();
  const allCampuses = getAllCampuses();
  const defaultCampus = allCampuses[0]?.name ?? '盛邦校区';
  
  const [selectedCampus, setSelectedCampus] = useState<string>(currentCampus ?? defaultCampus);
  const [selectedYear, setSelectedYear] = useState<number>(new Date().getFullYear());
  const [activeTab, setActiveTab] = useState<string>('summary');
  const [loading, setLoading] = useState(false);
  const [data, setData] = useState<FullPageResponse | null>(null);

  const apiCampus = useMemo(() => {
    const normalized = normalizeCampusName(selectedCampus || '');
    if (!normalized) return '';
    return normalized.includes('校区') ? normalized : `${normalized}校区`;
  }, [selectedCampus]);

  // 年份选项
  const yearOptions = useMemo(() => {
    const currentYear = new Date().getFullYear();
    return Array.from({ length: 5 }, (_, i) => ({
      label: `${currentYear - 2 + i}年`,
      value: currentYear - 2 + i,
    }));
  }, []);

  // 校区选项
  const campusOptions = useMemo(() => {
    return allCampuses.map(c => ({
      label: c.name,
      value: c.name,
    }));
  }, [allCampuses]);

  // 加载数据
  const loadData = useCallback(async () => {
    if (!apiCampus) {
      message.warning('请先选择校区');
      return;
    }

    setLoading(true);
    try {
      const result = await getFullPageData(selectedYear, apiCampus);
      setData(result);
    } catch (error) {
      console.error('加载数据失败:', error);
      message.error('加载数据失败');
    } finally {
      setLoading(false);
    }
  }, [apiCampus, selectedYear]);

  // 初始加载
  useEffect(() => {
    void loadCampusesFromConfig();
  }, [loadCampusesFromConfig]);

  useEffect(() => {
    if (currentCampus && currentCampus !== selectedCampus) {
      setSelectedCampus(currentCampus);
    } else if (!currentCampus && !selectedCampus && defaultCampus) {
      setSelectedCampus(defaultCampus);
    }
  }, [currentCampus, selectedCampus, defaultCampus]);

  useEffect(() => {
    if (apiCampus) {
      loadData();
    }
  }, [apiCampus, selectedYear, loadData]);

  // 保存计划数据
  const handleSavePlan = async (planData: any) => {
    await savePlanData({
      ...planData,
      campus: apiCampus || planData.campus,
      year: selectedYear,
    });
    // 重新加载数据
    await loadData();
  };

  // 获取当前Tab数据
  const currentTabData = useMemo((): TabResponse | null => {
    if (!data) return null;
    
    const tabMap: Record<string, TabResponse> = {
      summary: data.校区汇总,
      network: data.网络媒体,
      channel: data.渠道,
      koubei: data.口碑,
    };
    
    return tabMap[activeTab] || null;
  }, [data, activeTab]);

  // 计算年度汇总统计
  const yearSummary = useMemo(() => {
    if (!data?.校区汇总?.月度数据) return null;
    return calculateYearSummary(data.校区汇总.月度数据);
  }, [data]);

  // Tab配置
  const tabItems = [
    {
      key: 'summary',
      label: '校区汇总',
      children: (
        <DataTable
          tabData={data?.校区汇总 || null}
          loading={loading}
          onSavePlan={handleSavePlan}
        />
      ),
    },
    {
      key: 'network',
      label: '网络媒体',
      children: (
        <DataTable
          tabData={data?.网络媒体 || null}
          loading={loading}
          onSavePlan={handleSavePlan}
        />
      ),
    },
    {
      key: 'channel',
      label: '渠道',
      children: (
        <DataTable
          tabData={data?.渠道 || null}
          loading={loading}
          onSavePlan={handleSavePlan}
        />
      ),
    },
    {
      key: 'koubei',
      label: '口碑',
      children: (
        <DataTable
          tabData={data?.口碑 || null}
          loading={loading}
          onSavePlan={handleSavePlan}
        />
      ),
    },
  ];

  return (
    <div className={styles.container}>
      {/* 顶部筛选栏 */}
      <Card className={styles.filterCard} size="small">
        <Space size="large" wrap>
          <Space>
            <Text strong>校区：</Text>
            <Select
              value={selectedCampus}
              onChange={(value) => {
                setSelectedCampus(value);
                setCampus(value);
              }}
              options={campusOptions}
              placeholder="选择校区"
              style={{ width: 120 }}
            />
          </Space>
          
          <Space>
            <Text strong>年份：</Text>
            <Select
              value={selectedYear}
              onChange={setSelectedYear}
              options={yearOptions}
              style={{ width: 100 }}
            />
          </Space>

          <Button
            icon={<ReloadOutlined />}
            onClick={loadData}
            loading={loading}
          >
            刷新
          </Button>

          <Tooltip title="实际数据自动从咨询量录入系统获取；计划数据需手动填写（点击单元格编辑）">
            <QuestionCircleOutlined style={{ color: '#999', cursor: 'pointer' }} />
          </Tooltip>
        </Space>
      </Card>

      {/* 年度汇总统计 */}
      {yearSummary && (
        <Card className={styles.summaryCard} size="small">
          <Row gutter={16}>
            <Col span={3}>
              <Statistic
                title="年度咨询量"
                value={yearSummary.总咨询量}
                valueStyle={{ fontSize: 18 }}
              />
            </Col>
            <Col span={3}>
              <Statistic
                title="年度上门量"
                value={yearSummary.总上门量}
                valueStyle={{ fontSize: 18 }}
              />
            </Col>
            <Col span={3}>
              <Statistic
                title="实际招生"
                value={yearSummary.总实际招生}
                valueStyle={{ fontSize: 18 }}
              />
            </Col>
            <Col span={3}>
              <Statistic
                title="计划招生"
                value={yearSummary.总计划招生}
                valueStyle={{ fontSize: 18 }}
              />
            </Col>
            <Col span={4}>
              <Statistic
                title="实际收入"
                value={yearSummary.总实际收入}
                valueStyle={{ fontSize: 18 }}
                prefix="¥"
                precision={0}
              />
            </Col>
            <Col span={4}>
              <Statistic
                title="计划收入"
                value={yearSummary.总计划收入}
                valueStyle={{ fontSize: 18 }}
                prefix="¥"
                precision={0}
              />
            </Col>
            <Col span={2}>
              <Statistic
                title="退费数"
                value={yearSummary.总退费数}
                valueStyle={{ fontSize: 18, color: yearSummary.总退费数 > 0 ? '#cf1322' : undefined }}
              />
            </Col>
            <Col span={2}>
              <Statistic
                title="总转化率"
                value={yearSummary.总咨询量 > 0 ? (yearSummary.总实际招生 / yearSummary.总咨询量 * 100).toFixed(1) : 0}
                suffix="%"
                valueStyle={{ fontSize: 18 }}
              />
            </Col>
          </Row>
        </Card>
      )}

      {/* 数据表格 */}
      <Card className={styles.tableCard}>
        <Tabs
          activeKey={activeTab}
          onChange={setActiveTab}
          items={tabItems}
          size="large"
        />
      </Card>
    </div>
  );
};

export default ConsultantDataSummaryV2;
