/**
 * 校区辅助工具函数
 * 提供常用的校区数据处理功能
 */

import { sortCampuses } from './campusSort'

/**
 * 统一校区名称格式：确保包含"校区"后缀
 * @param campusName 校区名称（可能带或不带"校区"后缀）
 * @returns 统一格式的校区名称（带"校区"后缀）
 */
export const normalizeCampusName = (campusName: string | null | undefined): string => {
  if (!campusName) return ''
  
  // 如果已经包含"校区"，直接返回
  if (campusName.includes('校区')) {
    return campusName
  }
  
  // 否则添加"校区"后缀
  return `${campusName}校区`
}

/**
 * 批量统一校区名称格式
 * @param campusNames 校区名称数组
 * @returns 统一格式的校区名称数组
 */
export const normalizeCampusNames = (campusNames: (string | null | undefined)[]): string[] => {
  return campusNames.map(normalizeCampusName).filter(Boolean)
}

/**
 * 获取标准的校区列表（带"校区"后缀）
 * 返回排序后的校区列表，用于页面中的校区选择器
 */
export const getStandardCampusList = () => {
  const campuses = [
    { id: '河北盛邦校区', name: '河北盛邦校区' },
    { id: '河北冀美校区', name: '河北冀美校区' },
    { id: '河北石美校区', name: '河北石美校区' },
    { id: '山西晋美校区', name: '山西晋美校区' },
    { id: '山西原美校区', name: '山西原美校区' },
    { id: '山西太美校区', name: '山西太美校区' },
    { id: '广西桂美校区', name: '广西桂美校区' },
    { id: '广西邕美校区', name: '广西邕美校区' },
    { id: '贵州黔美校区', name: '贵州黔美校区' },
  ]
  
  return sortCampuses(campuses)
}

/**
 * 获取简化的校区列表（不带省份）
 * 返回排序后的校区列表
 */
export const getSimpleCampusList = () => {
  const campuses = [
    { id: '盛邦校区', name: '盛邦校区' },
    { id: '冀美校区', name: '冀美校区' },
    { id: '石美校区', name: '石美校区' },
    { id: '晋美校区', name: '晋美校区' },
    { id: '原美校区', name: '原美校区' },
    { id: '太美校区', name: '太美校区' },
    { id: '桂美校区', name: '桂美校区' },
    { id: '邕美校区', name: '邕美校区' },
    { id: '黔美校区', name: '黔美校区' },
  ]
  
  return sortCampuses(campuses)
}

/**
 * 根据环境自动选择校区列表
 * 生产环境和测试环境使用带省份的校区名称
 */
export const getEnvironmentCampusList = () => {
  // 可以根据环境变量判断
  const isProduction = import.meta.env.PROD || import.meta.env.MODE === 'production'
  const isTest = import.meta.env.MODE === 'test'
  
  // 生产和测试环境使用带省份的完整名称
  if (isProduction || isTest) {
    return getStandardCampusList()
  }
  
  // 开发环境可以使用简化名称，但也可以改为使用完整名称
  return getStandardCampusList()
}

/**
 * 将校区列表转换为 Select 组件的 options 格式
 */
export const campusListToOptions = (campusList: Array<{ id: string; name: string }>) => {
  return campusList.map(campus => ({
    value: campus.id,
    label: campus.name,
    key: campus.id,
  }))
}
