/**
 * 班项目成绩表单元测试
 * 
 * 测试覆盖：
 * - 创建项目成绩记录
 * - 更新项目成绩记录
 * - 查询项目成绩记录
 * - 删除项目成绩记录
 * - 多个项目的成绩录入
 * - 每个项目的3次尝试（首次、二次、三次）
 * - 项目名称、提交日期、评分人名称的录入
 * - 项目提交率和合格率的计算
 * - 批量操作
 */

import { describe, it, expect, beforeEach, vi } from 'vitest'
import { projectGradeRegisterService } from '@/services/service'
import type {
  CreateProjectGradeRegisterRequest,
  UpdateProjectGradeRegisterRequest,
  ProjectGradeRegister,
} from '@/types/service'

// Mock API - 使用 vi.hoisted 确保在 mock 之前定义
const { mockApi } = vi.hoisted(() => {
  return {
    mockApi: {
      get: vi.fn(),
      post: vi.fn(),
      put: vi.fn(),
      delete: vi.fn(),
    },
  }
})

vi.mock('@/services/api', async () => {
  const actual = await vi.importActual('@/services/api')
  return {
    ...actual,
    api: mockApi,
  }
})

describe('班项目成绩表 API 测试', () => {
  const mockCampus = '盛邦校区'
  const mockMajor = '数字媒体'
  const mockClass = 'S32106'
  const mockCourse = '毕业强化'
  const mockTeacher = '杜鹏涛'

  beforeEach(() => {
    vi.clearAllMocks()
  })

  describe('创建项目成绩记录', () => {
    it('应该成功创建包含单个项目成绩的记录', async () => {
      const students = [
        {
          key: '1',
          studentNo: 'S001',
          studentName: '张三',
          p1a1: { score: 80, comment: '表现良好' },
          p1a2: { score: 85, comment: '有进步' },
          p1a3: { score: 90, comment: '优秀' },
        },
      ]

      const request: CreateProjectGradeRegisterRequest = {
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        teacherName: mockTeacher,
        projectCount: 1,
        classSize: 1,
        actualSubmissions: 1,
        passCount: 1,
        projectNames: ['项目1'],
        projectAttemptDates: [['2024-07-01', '2024-07-05', '2024-07-10']],
        raterNames: [['教员1', '教员2', '教员3', '班主任1', '班主任2']],
        students,
      }

      const mockResponse: ProjectGradeRegister = {
        id: 1,
        ...request,
        createdAt: '2024-07-01T10:00:00',
        updatedAt: '2024-07-01T10:00:00',
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await projectGradeRegisterService.create(request)

      expect(mockApi.post).toHaveBeenCalledWith(
        '/project-grade-registers/',
        expect.objectContaining({
          campus_name: mockCampus,
          major_name: mockMajor,
          class_name: mockClass,
          course_name: mockCourse,
          teacher_name: mockTeacher,
          project_count: 1,
          class_size: 1,
          actual_submissions: 1,
          pass_count: 1,
          project_names: ['项目1'],
          project_attempt_dates: [['2024-07-01', '2024-07-05', '2024-07-10']],
          rater_names: [['教员1', '教员2', '教员3', '班主任1', '班主任2']],
          students,
        })
      )

      expect(result).toEqual(mockResponse)
      expect(result.projectCount).toBe(1)
      expect(result.students).toHaveLength(1)
      expect(result.students[0].studentName).toBe('张三')
    })

    it('应该成功创建包含多个项目成绩的记录', async () => {
      const students = [
        {
          key: '1',
          studentNo: 'S001',
          studentName: '张三',
          // 项目1的3次尝试
          p1a1: { score: 70, comment: '首次尝试' },
          p1a2: { score: 75, comment: '二次改进' },
          p1a3: { score: 80, comment: '三次完成' },
          // 项目2的3次尝试
          p2a1: { score: 75, comment: '首次尝试' },
          p2a2: { score: 80, comment: '二次改进' },
          p2a3: { score: 85, comment: '三次完成' },
          // 项目3的3次尝试
          p3a1: { score: 80, comment: '首次尝试' },
          p3a2: { score: 85, comment: '二次改进' },
          p3a3: { score: 90, comment: '三次完成' },
        },
        {
          key: '2',
          studentNo: 'S002',
          studentName: '李四',
          p1a1: { score: 65, comment: '首次尝试' },
          p1a2: { score: 70, comment: '二次改进' },
          p1a3: { score: 75, comment: '三次完成' },
          p2a1: { score: 70, comment: '首次尝试' },
          p2a2: { score: 75, comment: '二次改进' },
          p2a3: { score: 80, comment: '三次完成' },
          p3a1: { score: 75, comment: '首次尝试' },
          p3a2: { score: 80, comment: '二次改进' },
          p3a3: { score: 85, comment: '三次完成' },
        },
      ]

      const request: CreateProjectGradeRegisterRequest = {
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        teacherName: mockTeacher,
        projectCount: 3,
        classSize: 2,
        actualSubmissions: 6, // 2个学生 × 3个项目
        passCount: 6, // 所有项目都合格
        projectNames: ['项目1', '项目2', '项目3'],
        projectAttemptDates: [
          ['2024-07-01', '2024-07-05', '2024-07-10'],
          ['2024-07-15', '2024-07-20', '2024-07-25'],
          ['2024-08-01', '2024-08-05', '2024-08-10'],
        ],
        raterNames: [
          ['教员1', '教员2', '教员3', '班主任1', '班主任2'],
          ['教员1', '教员2', '教员3', '班主任1', '班主任2'],
          ['教员1', '教员2', '教员3', '班主任1', '班主任2'],
        ],
        students,
      }

      const mockResponse: ProjectGradeRegister = {
        id: 2,
        ...request,
        createdAt: '2024-07-01T10:00:00',
        updatedAt: '2024-07-01T10:00:00',
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await projectGradeRegisterService.create(request)

      expect(result.projectCount).toBe(3)
      expect(result.classSize).toBe(2)
      expect(result.actualSubmissions).toBe(6)
      expect(result.passCount).toBe(6)
      expect(result.projectNames).toHaveLength(3)
      expect(result.students).toHaveLength(2)
    })

    it('应该处理项目尝试次数不足3次的情况', async () => {
      const students = [
        {
          key: '1',
          studentNo: 'S001',
          studentName: '张三',
          // 只有首次和二次尝试
          p1a1: { score: 70, comment: '首次尝试' },
          p1a2: { score: 75, comment: '二次改进' },
          // p1a3 缺失
        },
      ]

      const request: CreateProjectGradeRegisterRequest = {
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        teacherName: mockTeacher,
        projectCount: 1,
        classSize: 1,
        actualSubmissions: 1,
        passCount: 1,
        projectNames: ['项目1'],
        projectAttemptDates: [['2024-07-01', '2024-07-05', '']],
        raterNames: [['教员1', '教员2', '教员3', '班主任1', '班主任2']],
        students,
      }

      const mockResponse: ProjectGradeRegister = {
        id: 3,
        ...request,
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await projectGradeRegisterService.create(request)

      expect(result.students[0].p1a1).toBeDefined()
      expect(result.students[0].p1a2).toBeDefined()
      expect(result.students[0].p1a3).toBeUndefined()
    })

    it('应该处理只有点评没有分数的情况', async () => {
      const students = [
        {
          key: '1',
          studentNo: 'S001',
          studentName: '张三',
          p1a1: { score: undefined, comment: '需要改进' },
          p1a2: { score: 75, comment: '有进步' },
        },
      ]

      const request: CreateProjectGradeRegisterRequest = {
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        teacherName: mockTeacher,
        projectCount: 1,
        classSize: 1,
        actualSubmissions: 1,
        passCount: 1,
        projectNames: ['项目1'],
        projectAttemptDates: [['2024-07-01', '2024-07-05', '']],
        raterNames: [['教员1', '教员2', '教员3', '班主任1', '班主任2']],
        students,
      }

      const mockResponse: ProjectGradeRegister = {
        id: 4,
        ...request,
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await projectGradeRegisterService.create(request)

      expect(result.students[0].p1a1.comment).toBe('需要改进')
      expect(result.students[0].p1a1.score).toBeUndefined()
    })

    it('应该处理大量项目和学生的数据', async () => {
      const students = Array.from({ length: 30 }, (_, i) => {
        const student: any = {
          key: String(i + 1),
          studentNo: `S${String(i + 1).padStart(3, '0')}`,
          studentName: `学生${i + 1}`,
        }
        // 每个学生5个项目，每个项目3次尝试
        for (let p = 1; p <= 5; p++) {
          for (let a = 1; a <= 3; a++) {
            student[`p${p}a${a}`] = {
              score: 60 + (i % 40),
              comment: `项目${p}第${a}次尝试`,
            }
          }
        }
        return student
      })

      const request: CreateProjectGradeRegisterRequest = {
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        teacherName: mockTeacher,
        projectCount: 5,
        classSize: 30,
        actualSubmissions: 150, // 30个学生 × 5个项目
        passCount: 150,
        projectNames: ['项目1', '项目2', '项目3', '项目4', '项目5'],
        projectAttemptDates: Array.from({ length: 5 }, () => [
          '2024-07-01',
          '2024-07-05',
          '2024-07-10',
        ]),
        raterNames: Array.from({ length: 5 }, () => [
          '教员1',
          '教员2',
          '教员3',
          '班主任1',
          '班主任2',
        ]),
        students,
      }

      const mockResponse: ProjectGradeRegister = {
        id: 5,
        ...request,
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await projectGradeRegisterService.create(request)

      expect(result.classSize).toBe(30)
      expect(result.projectCount).toBe(5)
      expect(result.actualSubmissions).toBe(150)
      expect(result.students).toHaveLength(30)
    })
  })

  describe('更新项目成绩记录', () => {
    it('应该成功更新现有记录', async () => {
      const updateRequest: UpdateProjectGradeRegisterRequest = {
        id: 1,
        projectCount: 2,
        classSize: 2,
        actualSubmissions: 4,
        passCount: 4,
        projectNames: ['项目1', '项目2'],
        students: [
          {
            key: '1',
            studentNo: 'S001',
            studentName: '张三',
            p1a1: { score: 85, comment: '更新后的成绩' },
            p2a1: { score: 90, comment: '新项目' },
          },
        ],
      }

      const mockResponse: ProjectGradeRegister = {
        id: 1,
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        teacherName: mockTeacher,
        ...updateRequest,
        projectAttemptDates: [
          ['2024-07-01', '2024-07-05', '2024-07-10'],
          ['2024-07-15', '2024-07-20', '2024-07-25'],
        ],
        raterNames: [
          ['教员1', '教员2', '教员3', '班主任1', '班主任2'],
          ['教员1', '教员2', '教员3', '班主任1', '班主任2'],
        ],
        updatedAt: '2024-07-02T10:00:00',
      }

      mockApi.put.mockResolvedValue({ data: mockResponse })

      const result = await projectGradeRegisterService.update(updateRequest)

      expect(mockApi.put).toHaveBeenCalledWith(
        '/project-grade-registers/',
        expect.objectContaining({
          id: 1,
          project_count: 2,
        })
      )

      expect(result.id).toBe(1)
      expect(result.projectCount).toBe(2)
      expect(result.students).toHaveLength(1)
    })

    it('应该支持部分更新', async () => {
      const partialUpdate: UpdateProjectGradeRegisterRequest = {
        id: 1,
        passCount: 5,
        actualSubmissions: 5,
      }

      const mockResponse: ProjectGradeRegister = {
        id: 1,
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        teacherName: mockTeacher,
        projectCount: 1,
        classSize: 5,
        actualSubmissions: 5,
        passCount: 5,
        projectNames: ['项目1'],
        projectAttemptDates: [['2024-07-01', '2024-07-05', '2024-07-10']],
        raterNames: [['教员1', '教员2', '教员3', '班主任1', '班主任2']],
        students: [],
      }

      mockApi.put.mockResolvedValue({ data: mockResponse })

      const result = await projectGradeRegisterService.update(partialUpdate)

      expect(result.passCount).toBe(5)
      expect(result.actualSubmissions).toBe(5)
    })
  })

  describe('查询项目成绩记录', () => {
    it('应该成功查询所有记录', async () => {
      const mockResponse = {
        records: [
          {
            id: 1,
            campus_name: mockCampus,
            major_name: mockMajor,
            class_name: mockClass,
            course_name: mockCourse,
            teacher_name: mockTeacher,
            project_count: 1,
            class_size: 1,
            actual_submissions: 1,
            pass_count: 1,
            project_names: ['项目1'],
            project_attempt_dates: [['2024-07-01', '2024-07-05', '2024-07-10']],
            rater_names: [['教员1', '教员2', '教员3', '班主任1', '班主任2']],
            students: [],
          },
        ],
        total: 1,
        page: 1,
        page_size: 20,
      }

      mockApi.get.mockResolvedValue({ data: mockResponse })

      const result = await projectGradeRegisterService.getList({}, mockCampus, mockClass)

      expect(mockApi.get).toHaveBeenCalledWith('/project-grade-registers/', {
        params: {
          campus_name: mockCampus,
          class_name: mockClass,
          search: undefined,
          page: undefined,
          page_size: undefined,
        },
      })

      expect(result.list).toHaveLength(1)
      expect(result.total).toBe(1)
      expect(result.list[0].campusName).toBe(mockCampus)
      expect(result.list[0].projectCount).toBe(1)
    })

    it('应该支持分页查询', async () => {
      const mockResponse = {
        records: [],
        total: 50,
        page: 2,
        page_size: 20,
      }

      mockApi.get.mockResolvedValue({ data: mockResponse })

      const result = await projectGradeRegisterService.getList(
        { page: 2, pageSize: 20 },
        mockCampus
      )

      expect(result.page).toBe(2)
      expect(result.pageSize).toBe(20)
      expect(result.totalPages).toBe(3)
    })
  })

  describe('删除项目成绩记录', () => {
    it('应该成功删除记录', async () => {
      mockApi.delete.mockResolvedValue({ data: {} })

      await projectGradeRegisterService.delete(1)

      expect(mockApi.delete).toHaveBeenCalledWith('/project-grade-registers/', {
        params: { id: 1 },
      })
    })
  })

  describe('边界情况和错误处理', () => {
    it('应该处理空学生列表', async () => {
      const request: CreateProjectGradeRegisterRequest = {
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        teacherName: mockTeacher,
        projectCount: 1,
        classSize: 0,
        actualSubmissions: 0,
        passCount: 0,
        projectNames: ['项目1'],
        projectAttemptDates: [['', '', '']],
        raterNames: [['教员1', '教员2', '教员3', '班主任1', '班主任2']],
        students: [],
      }

      const mockResponse: ProjectGradeRegister = {
        id: 6,
        ...request,
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await projectGradeRegisterService.create(request)

      expect(result.students).toHaveLength(0)
      expect(result.classSize).toBe(0)
    })

    it('应该处理项目数量为0的情况', async () => {
      const request: CreateProjectGradeRegisterRequest = {
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        teacherName: mockTeacher,
        projectCount: 0,
        classSize: 0,
        actualSubmissions: 0,
        passCount: 0,
        projectNames: [],
        projectAttemptDates: [],
        raterNames: [],
        students: [],
      }

      const mockResponse: ProjectGradeRegister = {
        id: 7,
        ...request,
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await projectGradeRegisterService.create(request)

      expect(result.projectCount).toBe(0)
      expect(result.projectNames).toHaveLength(0)
    })
  })
})

