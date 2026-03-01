/**
 * 就业信息 - 工具函数
 */

import type { EmploymentDetailRow, EmploymentSummaryRow } from './types'
import { DEFAULT_ROW_COUNT, STORAGE_KEY_PREFIX, SUMMARY_STORAGE_KEY_PREFIX } from './constants'

// 规范化校区名称（去掉"校区"后缀）
export const normalizeCampus = (campus: string): string => {
  if (!campus) return ''
  return campus.endsWith('校区') ? campus.slice(0, -2) : campus
}

// 从身份证号提取出生日期
export const extractBirthDateFromIdCard = (idCard: string): string | null => {
  if (!idCard || idCard.length < 14) return null
  const year = idCard.slice(6, 10)
  const month = idCard.slice(10, 12)
  const day = idCard.slice(12, 14)
  return `${year}-${month}-${day}`
}

// 计算年龄
export const calculateAge = (birthDate: string, referenceDate?: string): number | null => {
  if (!birthDate) return null
  const birth = new Date(birthDate)
  const ref = referenceDate ? new Date(referenceDate) : new Date()
  let age = ref.getFullYear() - birth.getFullYear()
  const monthDiff = ref.getMonth() - birth.getMonth()
  if (monthDiff < 0 || (monthDiff === 0 && ref.getDate() < birth.getDate())) {
    age--
  }
  return age
}

// 创建空的就业明细行
export const createEmptyDetailRow = (serialNumber: number): EmploymentDetailRow => ({
  key: String(serialNumber),
  serialNumber,
  name: '',
  gender: '',
  idCard: '',
  age: null,
  graduationAge: '',
  reportedMajor: '',
  education: '',
  major: '',
  graduateSchool: '',
  highestDegreeCert: '',
  phone: '',
  address: '',
  entryDate: null,
  employmentRegion: '',
  employmentCompany: '',
  employmentPosition: '',
  probationarySalary: null,
  regularSalary: null,
  regularAmount: null,
  followUpStatus: '',
  followUpRegularSalary: null,
  followUpRegularAmount: null,
  remark: '',
})

// 创建初始就业明细数据
export const createInitialDetailData = (): EmploymentDetailRow[] =>
  Array.from({ length: DEFAULT_ROW_COUNT }, (_, idx) => createEmptyDetailRow(idx + 1))

// 创建空的就业总结行
export const createEmptySummaryRow = (className: string): EmploymentSummaryRow => ({
  key: className,
  className,
  archiveCount: null,
  needEmploymentCount: null,
  targetEmploymentCount: null,
  actualEmploymentCount: null,
  targetEmploymentRate: null,
  actualEmploymentRate: null,
  targetNeedEmploymentRate: null,
  actualNeedEmploymentRate: null,
  targetAvgSalary: null,
  actualAvgSalary: null,
  employmentAchievementRate: null,
  teacherName: '',
  homeroomTeacherName: '',
  remark: '',
})

// 获取存储键名
export const getDetailStorageKey = (className: string, campus: string): string => {
  return `${STORAGE_KEY_PREFIX}${normalizeCampus(campus)}_${className}`
}

export const getSummaryStorageKey = (campus: string): string => {
  return `${SUMMARY_STORAGE_KEY_PREFIX}${normalizeCampus(campus)}`
}

// 计算就业率
export const calculateEmploymentRate = (
  employedCount: number | null,
  totalCount: number | null
): number | null => {
  if (totalCount === null || totalCount === 0 || employedCount === null) return null
  return Math.round((employedCount / totalCount) * 10000) / 100 // 保留两位小数的百分比
}

// 计算平均薪资
export const calculateAvgSalary = (salaries: (number | null)[]): number | null => {
  const validSalaries = salaries.filter((s): s is number => s !== null && s > 0)
  if (validSalaries.length === 0) return null
  return Math.round(validSalaries.reduce((a, b) => a + b, 0) / validSalaries.length)
}

// 格式化货币显示
export const formatCurrency = (value: number | null): string => {
  if (value === null) return ''
  return value.toLocaleString('zh-CN', { minimumFractionDigits: 0, maximumFractionDigits: 0 })
}

// 格式化百分比显示
export const formatPercentage = (value: number | null): string => {
  if (value === null) return ''
  return `${value}%`
}
