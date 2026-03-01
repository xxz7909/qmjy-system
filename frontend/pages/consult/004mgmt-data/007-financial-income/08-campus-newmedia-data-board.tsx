import React from 'react'
import DataBoard from './DataBoard'

interface Props {
  year: string
  refreshTrigger?: number
  onSummaryChange?: (summary: { planIncome: number; actualIncome: number; planCount: number; actualCount: number; refundCount: number }) => void
}

/**
 * 08 校区新媒体数据核心数据看板
 */
export default function CampusNewMediaDataBoard({ year, refreshTrigger, onSummaryChange }: Props) {
  return (
    <DataBoard
      title={`管理中心 ${year}年度校区新媒体数据核心数据看板`}
      dataTypeLabel="校区新媒体招生数据"
      dataType="校区新媒体"
      year={year}
      refreshTrigger={refreshTrigger}
      onSummaryChange={onSummaryChange}
    />
  )
}
