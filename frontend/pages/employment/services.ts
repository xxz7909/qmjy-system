/**
 * 就业信息 - API 服务
 */

import { buildApiUrl } from '@/utils/apiBase'
import type { EmploymentDetailRow, EmploymentSummaryRow, ClassFileStudent } from './types'
import { normalizeCampus } from './utils'

// 从班档案表获取学员列表
export const fetchClassFileStudents = async (
  campus: string,
  className: string
): Promise<ClassFileStudent[]> => {
  const normalizedCampus = normalizeCampus(campus)
  
  // 尝试多种校区名格式
  const tryFetch = async (campusArg: string) => {
    const url = buildApiUrl(
      `/teaching-quality/class-file?campus=${encodeURIComponent(campusArg)}&class=${encodeURIComponent(className)}`
    )
    const res = await fetch(url)
    if (!res.ok) return null
    const result = await res.json()
    return result?.行列表 || result || []
  }
  
  // 优先尝试规范化后的校区名
  let students = await tryFetch(normalizedCampus)
  if (!students || students.length === 0) {
    // 尝试原始校区名
    students = await tryFetch(campus)
  }
  if (!students || students.length === 0) {
    // 尝试添加"校区"后缀
    students = await tryFetch(`${normalizedCampus}校区`)
  }
  
  return (students || []).map((s: any) => ({
    serialNumber: s.serialNumber,
    name: s.name || '',
    gender: s.gender || '',
    idCard: s.idCard || '',
    enrollmentAge: s.enrollmentAge || '',
    graduationAge: s.graduationAge || '',
    education: s.education || '',
    reportedMajor: s.reportedMajor || '',
    graduateSchool: s.graduateSchool || '',
    highestEducationAndType: s.highestEducationAndType || '',
    phone: s.phone || '',
    address: s.address || '',
    studentStatus: s.studentStatus || '',
    className: className,
  }))
}

// 保存就业明细数据
export const saveEmploymentDetail = async (
  campus: string,
  className: string,
  rows: EmploymentDetailRow[]
): Promise<boolean> => {
  const normalizedCampus = normalizeCampus(campus)
  const url = buildApiUrl('/employment/detail')
  
  try {
    const res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      credentials: 'include',
      body: JSON.stringify({
        campus: normalizedCampus,
        className,
        rows: rows.filter(r => r.name && r.name.trim()),
      }),
    })
    return res.ok
  } catch (error) {
    console.error('保存就业明细失败:', error)
    return false
  }
}

// 加载就业明细数据
export const loadEmploymentDetail = async (
  campus: string,
  className: string
): Promise<EmploymentDetailRow[]> => {
  const normalizedCampus = normalizeCampus(campus)
  const url = buildApiUrl(
    `/employment/detail?campus=${encodeURIComponent(normalizedCampus)}&class=${encodeURIComponent(className)}`
  )
  
  try {
    const res = await fetch(url, { credentials: 'include' })
    if (!res.ok) return []
    const data = await res.json()
    return data?.rows || []
  } catch (error) {
    console.error('加载就业明细失败:', error)
    return []
  }
}

// 保存就业总结数据
export const saveEmploymentSummary = async (
  campus: string,
  rows: EmploymentSummaryRow[]
): Promise<boolean> => {
  const normalizedCampus = normalizeCampus(campus)
  const url = buildApiUrl('/employment/summary')
  
  try {
    const res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      credentials: 'include',
      body: JSON.stringify({
        campus: normalizedCampus,
        rows,
      }),
    })
    return res.ok
  } catch (error) {
    console.error('保存就业总结失败:', error)
    return false
  }
}

// 加载就业总结数据
export const loadEmploymentSummary = async (
  campus: string
): Promise<EmploymentSummaryRow[]> => {
  const normalizedCampus = normalizeCampus(campus)
  const url = buildApiUrl(
    `/employment/summary?campus=${encodeURIComponent(normalizedCampus)}`
  )
  
  try {
    const res = await fetch(url, { credentials: 'include' })
    if (!res.ok) return []
    const data = await res.json()
    return data?.rows || []
  } catch (error) {
    console.error('加载就业总结失败:', error)
    return []
  }
}
