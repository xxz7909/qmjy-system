/**
 * 就业信息明细表/汇总表 - 类型定义
 * 融合版：适用于【学术部 + 教质部】
 */

// 就业信息明细表行数据
export interface EmploymentDetailRow {
  key: string
  serialNumber: number           // 序号
  name: string                   // 姓名
  gender: string                 // 性别
  idCard: string                 // 身份证号 (教质部特有)
  age: number | null             // 年龄
  graduationAge: string          // 毕业年龄 (教质部特有)
  reportedMajor: string          // 所报专业
  education: string              // 学历
  major: string                  // 专业
  graduateSchool: string         // 毕业学校
  highestDegreeCert: string      // 目前所获最高学历证书及性质
  phone: string                  // 联系电话
  address: string                // 通信地址 (教质部特有)
  entryDate: string | null       // 入职时间
  employmentRegion: string       // 就业地区
  employmentCompany: string      // 就业单位
  employmentPosition: string     // 就业岗位
  probationarySalary: number | null  // 试用期薪资
  regularSalary: number | null       // 转正薪资
  regularAmount: number | null       // 转正金额 (学术部特有，等同于转正薪资)
  followUpStatus: string             // 回访情况
  followUpRegularSalary: number | null   // 回访转正薪资
  followUpRegularAmount: number | null   // 回访转正金额 (学术部特有)
  remark: string                 // 备注
  className?: string             // 班级名称
  employmentApprovalStatus?: string  // 就业审批状态
}

// 就业总结表行数据
export interface EmploymentSummaryRow {
  key: string
  className: string                  // 班级
  archiveCount: number | null        // 档案人数
  needEmploymentCount: number | null // 需就业人数 = 档案人数 − 升学/自主创业/参军等
  targetEmploymentCount: number | null   // 目标就业人数
  actualEmploymentCount: number | null   // 实际就业人数 = 已入职并可回访确认
  targetEmploymentRate: number | null    // 目标就业率
  actualEmploymentRate: number | null    // 实际就业率
  targetNeedEmploymentRate: number | null  // 目标需就业率
  actualNeedEmploymentRate: number | null  // 实际需就业率
  targetAvgSalary: number | null     // 目标平均薪资
  actualAvgSalary: number | null     // 实际平均薪资
  employmentAchievementRate: number | null  // 就业达标率
  teacherName: string                // 教员 (从 config.teacher_profiles 获取)
  homeroomTeacherName: string        // 班主任 (从 config.homeroom_teachers 获取)
  remark: string                     // 备注
}

// 从班档案表导入的学员基础信息
export interface ClassFileStudent {
  serialNumber?: number
  name: string
  gender: string
  idCard: string
  enrollmentAge?: string
  graduationAge?: string
  education: string
  reportedMajor: string
  graduateSchool: string
  highestEducationAndType?: string
  phone: string
  address?: string
  studentStatus?: string
  className?: string
}

// 班级配置信息（包含教员和班主任）
export interface ClassConfigInfo {
  className: string
  campusName: string
  teacherName?: string
  homeroomTeacherName?: string
  majorName?: string
  programLength?: string
  startDate?: string
  endDate?: string
}
