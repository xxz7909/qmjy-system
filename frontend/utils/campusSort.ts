/**
 * 校区排序工具
 * 统一管理校区的排序规则，支持带省份和不带省份的校区名称
 */

// 定义校区排序顺序（不带省份）
const CAMPUS_SORT_ORDER = [
  '盛邦',
  '冀美',
  '石美',
  '晋美',
  '原美',
  '太美',
  '桂美',
  '邕美',
  '黔美',
]

// 定义校区排序顺序（带省份）
const CAMPUS_SORT_ORDER_WITH_PROVINCE = [
  '河北盛邦',
  '河北冀美',
  '河北石美',
  '山西晋美',
  '山西原美',
  '山西太美',
  '广西桂美',
  '广西邕美',
  '贵州黔美',
]

/**
 * 获取校区名称的排序索引
 * @param campusName 校区名称（可以带或不带省份）
 * @returns 排序索引，找不到则返回最大值
 */
export const getCampusSortIndex = (campusName: string): number => {
  // 先尝试匹配带省份的完整名称
  const indexWithProvince = CAMPUS_SORT_ORDER_WITH_PROVINCE.findIndex(name =>
    campusName.includes(name)
  )

  if (indexWithProvince !== -1) {
    return indexWithProvince
  }

  // 再尝试匹配不带省份的简称
  const indexWithoutProvince = CAMPUS_SORT_ORDER.findIndex(name =>
    campusName.includes(name)
  )

  if (indexWithoutProvince !== -1) {
    return indexWithoutProvince
  }

  // 如果都找不到，返回最大值，使其排在最后
  return Math.max(CAMPUS_SORT_ORDER.length, CAMPUS_SORT_ORDER_WITH_PROVINCE.length)
}

/**
 * 对校区数组进行排序
 * @param campuses 校区数组（可以是字符串数组或对象数组）
 * @param keyName 如果是对象数组，指定校区名称的字段名（默认 'name'）
 * @returns 排序后的校区数组
 */
export const sortCampuses = <T extends string | Record<string, any>>(
  campuses: T[],
  keyName: string = 'name'
): T[] => {
  return [...campuses].sort((a, b) => {
    const nameA = typeof a === 'string' ? a : a[keyName]
    const nameB = typeof b === 'string' ? b : b[keyName]

    const indexA = getCampusSortIndex(nameA)
    const indexB = getCampusSortIndex(nameB)

    // 如果两个都在排序规则中，按规则排序
    if (indexA !== indexB) {
      return indexA - indexB
    }

    // 如果都不在规则中，或索引相同，按字母顺序排序
    return String(nameA).localeCompare(String(nameB), 'zh-CN')
  })
}

/**
 * 获取排序后的校区名称列表
 * @param campusNames 校区名称数组
 * @returns 排序后的校区名称数组
 */
export const getSortedCampusNames = (campusNames: string[]): string[] => {
  return sortCampuses(campusNames)
}

/**
 * 获取排序后的校区选项列表（用于 Select 组件）
 * @param campusOptions 校区选项数组
 * @returns 排序后的校区选项数组
 */
export const getSortedCampusOptions = <T extends { value: string; label: string }>(
  campusOptions: T[]
): T[] => {
  return sortCampuses(campusOptions, 'label')
}

/**
 * 标准化校区名称（移除省份前缀）
 * @param campusName 校区名称
 * @returns 标准化后的校区名称
 */
export const normalizeCampusName = (campusName: string): string => {
  // 移除省份前缀
  return campusName
    .replace(/^(河北|山西|广西|贵州|山东|河南|湖北|湖南|广东|四川|云南|江苏|浙江|福建|安徽|江西、辽宁|吉林|黑龙江)/, '')
    .replace(/^(内蒙古|新疆|西藏、青海、宁夏、重庆、北京、天津、上海、重庆)/, '')
    .trim()
}

/**
 * 比较两个校区名称是否相同（忽略省份）
 * @param name1 校区名称1
 * @param name2 校区名称2
 * @returns 是否相同
 */
export const isSameCampus = (name1: string, name2: string): boolean => {
  return normalizeCampusName(name1) === normalizeCampusName(name2)
}
