/**
 * 咨询师月度计划数据 API 服务
 * 003校区各咨询师数据汇总 - 咨询师月度计划收入和计划招生
 */

import request from '@/services/api'

const BASE_URL = '/consult/consultant-plan'

// ==================== 接口类型定义 ====================

/** 咨询师月度计划数据 */
export interface ConsultantMonthlyPlan {
  记录ID?: number
  年份: number
  月份: number
  校区: string
  咨询师: string
  计划收入: number
  计划招生: number
  创建人ID?: number
  创建人姓名?: string
  创建时间?: string
  更新时间?: string
}

/** 咨询师计划数据汇总 */
export interface ConsultantPlanSummary {
  咨询师: string
  计划收入合计: number
  计划招生合计: number
  月度数据: Array<{
    月份: number
    计划收入: number
    计划招生: number
  }>
}

/** 校区计划数据汇总 */
export interface CampusPlanSummary {
  年份: number
  校区: string
  咨询师汇总: ConsultantPlanSummary[]
  校区计划收入合计: number
  校区计划招生合计: number
}

/** 查询参数 */
export interface ConsultantPlanQuery {
  year: number
  campus?: string
  month?: number
  consultant?: string
}

// ==================== API 函数 ====================

/**
 * 获取咨询师月度计划数据列表
 */
export async function getConsultantPlanList(params: ConsultantPlanQuery) {
  const response = await request.get<{
    数据列表: ConsultantMonthlyPlan[]
    总数: number
  }>(`${BASE_URL}/list`, { params })
  return response
}

/**
 * 获取校区年度计划数据汇总（按咨询师分组）
 */
export async function getCampusPlanSummary(year: number, campus: string) {
  const response = await request.get<CampusPlanSummary>(`${BASE_URL}/campus-summary`, {
    params: { year, campus }
  })
  return response
}

/**
 * 创建/更新咨询师月度计划数据
 */
export async function upsertConsultantPlan(data: Omit<ConsultantMonthlyPlan, '记录ID'>) {
  const response = await request.post<ConsultantMonthlyPlan>(`${BASE_URL}`, data)
  return response
}

/**
 * 批量创建/更新咨询师月度计划数据
 */
export async function batchUpsertConsultantPlan(dataList: Omit<ConsultantMonthlyPlan, '记录ID'>[]) {
  const response = await request.post<{
    数据列表: ConsultantMonthlyPlan[]
    总数: number
  }>(`${BASE_URL}/batch`, {
    数据列表: dataList
  })
  return response
}

/**
 * 更新咨询师月度计划数据
 */
export async function updateConsultantPlan(
  recordId: number, 
  data: Partial<Pick<ConsultantMonthlyPlan, '计划收入' | '计划招生'>>
) {
  const response = await request.put<ConsultantMonthlyPlan>(`${BASE_URL}/${recordId}`, data)
  return response
}

/**
 * 删除咨询师月度计划数据
 */
export async function deleteConsultantPlan(recordId: number) {
  const response = await request.delete<{ success: boolean; message: string }>(`${BASE_URL}/${recordId}`)
  return response
}

// ==================== 工具函数 ====================

/**
 * 将咨询师计划列表转换为按咨询师+月份的Map
 * Map的key格式为: `${咨询师}_${月份}`
 */
export function buildPlanMap(plans: ConsultantMonthlyPlan[]): Map<string, ConsultantMonthlyPlan> {
  const map = new Map<string, ConsultantMonthlyPlan>()
  plans.forEach(plan => {
    const key = `${plan.咨询师}_${plan.月份}`
    map.set(key, plan)
  })
  return map
}

/**
 * 从Map中获取咨询师某月的计划数据
 */
export function getPlanFromMap(
  planMap: Map<string, ConsultantMonthlyPlan>,
  consultant: string,
  month: number
): ConsultantMonthlyPlan | undefined {
  return planMap.get(`${consultant}_${month}`)
}
