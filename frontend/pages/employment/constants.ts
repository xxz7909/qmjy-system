/**
 * 就业信息明细表 - 常量定义
 */

// 性别选项
export const GENDER_OPTIONS = [
  { value: '男', label: '男' },
  { value: '女', label: '女' },
]

// 学历选项
export const EDUCATION_OPTIONS = [
  { value: '高中', label: '高中' },
  { value: '中专', label: '中专' },
  { value: '大专', label: '大专' },
  { value: '本科', label: '本科' },
  { value: '硕士', label: '硕士' },
  { value: '博士', label: '博士' },
]

// 回访情况选项
export const FOLLOW_UP_STATUS_OPTIONS = [
  { value: '在职', label: '在职' },
  { value: '已离职', label: '已离职' },
  { value: '未回访', label: '未回访' },
  { value: '转岗', label: '转岗' },
]

// 就业审批状态选项
export const EMPLOYMENT_APPROVAL_STATUS_OPTIONS = [
  { value: '', label: '需就业' },
  { value: '升学', label: '升学' },
  { value: '自主创业', label: '自主创业' },
  { value: '参军', label: '参军' },
  { value: '退费', label: '退费' },
  { value: '其他', label: '其他' },
]

// 默认行数
export const DEFAULT_ROW_COUNT = 20

// 存储键前缀
export const STORAGE_KEY_PREFIX = 'employment_detail_'
export const SUMMARY_STORAGE_KEY_PREFIX = 'employment_summary_'
