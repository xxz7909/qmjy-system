/**
 * 班压力面试成绩表单元测试
 * 
 * 测试覆盖：
 * - 创建压力面试成绩记录
 * - 更新压力面试成绩记录
 * - 查询压力面试成绩记录
 * - 删除压力面试成绩记录
 * - 多个项目的成绩录入
 * - 每个项目的5个评分人（教员1、教员2、教员3、班主任1、班主任2）
 * - 平均分计算
 * - 年份和月份的录入
 * - 批量操作
 */

import { describe, it, expect, beforeEach, vi } from 'vitest'
import { pressInterviewScoreService } from '@/services/service'
import type {
  CreatePressInterviewScoreRequest,
  UpdatePressInterviewScoreRequest,
  PressInterviewScore,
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

describe('班压力面试成绩表 API 测试', () => {
  const mockCampus = '盛邦校区'
  const mockMajor = '数字媒体'
  const mockClass = 'S32106'
  const mockCourse = '压力面试'
  const mockInstructor = '杜鹏涛'
  const mockYear = 2024
  const mockMonth = 7

  beforeEach(() => {
    vi.clearAllMocks()
  })

  describe('创建压力面试成绩记录', () => {
    it('应该成功创建包含单个项目成绩的记录', async () => {
      const request: CreatePressInterviewScoreRequest = {
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        instructorName: mockInstructor,
        studentId: 'S001',
        studentName: '张三',
        year: mockYear,
        month: mockMonth,
        projectScores: {
          '1': {
            instructor1Score: 80,
            instructor2Score: 85,
            instructor3Score: 75,
            homeroomTeacher1Score: 90,
            homeroomTeacher2Score: 88,
            averageScore: 83.6,
          },
        },
      }

      // Mock 响应应该使用后端格式（下划线命名）
      const mockResponse = {
        id: 1,
        campus_name: mockCampus,
        major_name: mockMajor,
        class_name: mockClass,
        course_name: mockCourse,
        instructor_name: mockInstructor,
        student_id: 'S001',
        student_name: '张三',
        year: mockYear,
        month: mockMonth,
        project_scores: {
          '1': {
            instructor1Score: 80,
            instructor2Score: 85,
            instructor3Score: 75,
            homeroomTeacher1Score: 90,
            homeroomTeacher2Score: 88,
            averageScore: 83.6,
          },
        },
        created_at: '2024-07-01T10:00:00',
        updated_at: '2024-07-01T10:00:00',
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await pressInterviewScoreService.create(request)

      expect(mockApi.post).toHaveBeenCalledWith(
        '/press-interview-scores/',
        expect.objectContaining({
          campus_name: mockCampus,
          major_name: mockMajor,
          class_name: mockClass,
          course_name: mockCourse,
          instructor_name: mockInstructor,
          student_id: 'S001',
          student_name: '张三',
          year: mockYear,
          month: mockMonth,
          project_scores: {
            '1': {
              instructor1Score: 80,
              instructor2Score: 85,
              instructor3Score: 75,
              homeroomTeacher1Score: 90,
              homeroomTeacher2Score: 88,
              averageScore: 83.6,
            },
          },
        })
      )

      expect(result.studentName).toBe('张三')
      expect(result.campusName).toBe(mockCampus)
      expect(result.projectScores['1']).toBeDefined()
      expect(result.projectScores['1'].averageScore).toBe(83.6)
    })

    it('应该成功创建包含多个项目成绩的记录', async () => {
      const request: CreatePressInterviewScoreRequest = {
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        instructorName: mockInstructor,
        studentId: 'S002',
        studentName: '李四',
        year: mockYear,
        month: mockMonth,
        projectScores: {
          '1': {
            instructor1Score: 75,
            instructor2Score: 80,
            instructor3Score: 70,
            homeroomTeacher1Score: 85,
            homeroomTeacher2Score: 82,
            averageScore: 78.4,
          },
          '2': {
            instructor1Score: 80,
            instructor2Score: 85,
            instructor3Score: 75,
            homeroomTeacher1Score: 90,
            homeroomTeacher2Score: 88,
            averageScore: 83.6,
          },
          '3': {
            instructor1Score: 85,
            instructor2Score: 90,
            instructor3Score: 80,
            homeroomTeacher1Score: 95,
            homeroomTeacher2Score: 92,
            averageScore: 88.4,
          },
        },
      }

      // Mock 响应应该使用后端格式
      const mockResponse = {
        id: 2,
        campus_name: mockCampus,
        major_name: mockMajor,
        class_name: mockClass,
        course_name: mockCourse,
        instructor_name: mockInstructor,
        student_id: 'S002',
        student_name: '李四',
        year: mockYear,
        month: mockMonth,
        project_scores: request.projectScores,
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await pressInterviewScoreService.create(request)

      expect(Object.keys(result.projectScores)).toHaveLength(3)
      expect(result.projectScores['1'].averageScore).toBe(78.4)
      expect(result.projectScores['2'].averageScore).toBe(83.6)
      expect(result.projectScores['3'].averageScore).toBe(88.4)
    })

    it('应该正确计算平均分', async () => {
      const request: CreatePressInterviewScoreRequest = {
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        instructorName: mockInstructor,
        studentId: 'S003',
        studentName: '王五',
        year: mockYear,
        month: mockMonth,
        projectScores: {
          '1': {
            instructor1Score: 70,
            instructor2Score: 75,
            instructor3Score: 80,
            homeroomTeacher1Score: 85,
            homeroomTeacher2Score: 90,
            averageScore: 80, // (70+75+80+85+90)/5 = 80
          },
        },
      }

      // Mock 响应应该使用后端格式
      const mockResponse = {
        id: 3,
        campus_name: mockCampus,
        major_name: mockMajor,
        class_name: mockClass,
        course_name: mockCourse,
        instructor_name: mockInstructor,
        student_id: 'S003',
        student_name: '王五',
        year: mockYear,
        month: mockMonth,
        project_scores: request.projectScores,
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await pressInterviewScoreService.create(request)

      const scores = result.projectScores['1']
      const calculatedAverage =
        (scores.instructor1Score +
          scores.instructor2Score +
          scores.instructor3Score +
          scores.homeroomTeacher1Score +
          scores.homeroomTeacher2Score) /
        5

      expect(scores.averageScore).toBe(calculatedAverage)
    })

    it('应该处理不同年份和月份', async () => {
      const testCases = [
        { year: 2023, month: 1 },
        { year: 2023, month: 12 },
        { year: 2024, month: 6 },
        { year: 2024, month: 7 },
        { year: 2025, month: 1 },
      ]

      for (const { year, month } of testCases) {
        const request: CreatePressInterviewScoreRequest = {
          campusName: mockCampus,
          majorName: mockMajor,
          className: mockClass,
          courseName: mockCourse,
          instructorName: mockInstructor,
          studentId: 'S004',
          studentName: '赵六',
          year,
          month,
          projectScores: {
            '1': {
              instructor1Score: 80,
              instructor2Score: 85,
              instructor3Score: 75,
              homeroomTeacher1Score: 90,
              homeroomTeacher2Score: 88,
              averageScore: 83.6,
            },
          },
        }

        // Mock 响应应该使用后端格式
        const mockResponse = {
          id: 4,
          campus_name: mockCampus,
          major_name: mockMajor,
          class_name: mockClass,
          course_name: mockCourse,
          instructor_name: mockInstructor,
          student_id: 'S004',
          student_name: '赵六',
          year,
          month,
          project_scores: request.projectScores,
        }

        mockApi.post.mockResolvedValue({ data: mockResponse })

        const result = await pressInterviewScoreService.create(request)

        expect(result.year).toBe(year)
        expect(result.month).toBe(month)
      }
    })

    it('应该处理多个学生的批量创建', async () => {
      const students = [
        { studentId: 'S005', studentName: '孙七' },
        { studentId: 'S006', studentName: '周八' },
        { studentId: 'S007', studentName: '吴九' },
      ]

      for (const student of students) {
        const request: CreatePressInterviewScoreRequest = {
          campusName: mockCampus,
          majorName: mockMajor,
          className: mockClass,
          courseName: mockCourse,
          instructorName: mockInstructor,
          studentId: student.studentId,
          studentName: student.studentName,
          year: mockYear,
          month: mockMonth,
          projectScores: {
            '1': {
              instructor1Score: 75 + Math.floor(Math.random() * 20),
              instructor2Score: 75 + Math.floor(Math.random() * 20),
              instructor3Score: 75 + Math.floor(Math.random() * 20),
              homeroomTeacher1Score: 75 + Math.floor(Math.random() * 20),
              homeroomTeacher2Score: 75 + Math.floor(Math.random() * 20),
              averageScore: 80,
            },
          },
        }

        // Mock 响应应该使用后端格式
        const mockResponse = {
          id: 5,
          campus_name: mockCampus,
          major_name: mockMajor,
          class_name: mockClass,
          course_name: mockCourse,
          instructor_name: mockInstructor,
          student_id: student.studentId,
          student_name: student.studentName,
          year: mockYear,
          month: mockMonth,
          project_scores: request.projectScores,
        }

        mockApi.post.mockResolvedValue({ data: mockResponse })

        const result = await pressInterviewScoreService.create(request)

        expect(result.studentId).toBe(student.studentId)
        expect(result.studentName).toBe(student.studentName)
      }
    })
  })

  describe('更新压力面试成绩记录', () => {
    it('应该成功更新现有记录', async () => {
      const updateRequest: UpdatePressInterviewScoreRequest = {
        id: 1,
        projectScores: {
          '1': {
            instructor1Score: 90,
            instructor2Score: 95,
            instructor3Score: 85,
            homeroomTeacher1Score: 100,
            homeroomTeacher2Score: 98,
            averageScore: 93.6,
          },
        },
      }

      // Mock 响应应该使用后端格式
      const mockResponse = {
        id: 1,
        campus_name: mockCampus,
        major_name: mockMajor,
        class_name: mockClass,
        course_name: mockCourse,
        instructor_name: mockInstructor,
        student_id: 'S001',
        student_name: '张三',
        year: mockYear,
        month: mockMonth,
        project_scores: updateRequest.projectScores,
        updated_at: '2024-07-02T10:00:00',
      }

      mockApi.put.mockResolvedValue({ data: mockResponse })

      const result = await pressInterviewScoreService.update(updateRequest)

      expect(mockApi.put).toHaveBeenCalledWith(
        '/press-interview-scores/',
        expect.objectContaining({
          id: 1,
          project_scores: updateRequest.projectScores,
        })
      )

      expect(result.id).toBe(1)
      expect(result.projectScores['1'].instructor1Score).toBe(90)
      expect(result.projectScores['1'].averageScore).toBe(93.6)
    })

    it('应该支持添加新项目', async () => {
      const updateRequest: UpdatePressInterviewScoreRequest = {
        id: 1,
        projectScores: {
          '1': {
            instructor1Score: 80,
            instructor2Score: 85,
            instructor3Score: 75,
            homeroomTeacher1Score: 90,
            homeroomTeacher2Score: 88,
            averageScore: 83.6,
          },
          '2': {
            instructor1Score: 85,
            instructor2Score: 90,
            instructor3Score: 80,
            homeroomTeacher1Score: 95,
            homeroomTeacher2Score: 92,
            averageScore: 88.4,
          },
        },
      }

      // Mock 响应应该使用后端格式
      const mockResponse = {
        id: 1,
        campus_name: mockCampus,
        major_name: mockMajor,
        class_name: mockClass,
        course_name: mockCourse,
        instructor_name: mockInstructor,
        student_id: 'S001',
        student_name: '张三',
        year: mockYear,
        month: mockMonth,
        project_scores: updateRequest.projectScores,
      }

      mockApi.put.mockResolvedValue({ data: mockResponse })

      const result = await pressInterviewScoreService.update(updateRequest)

      expect(Object.keys(result.projectScores)).toHaveLength(2)
      expect(result.projectScores['2']).toBeDefined()
    })

    it('应该支持部分更新单个项目的分数', async () => {
      const updateRequest: UpdatePressInterviewScoreRequest = {
        id: 1,
        projectScores: {
          '1': {
            instructor1Score: 95,
            instructor2Score: 85,
            instructor3Score: 75,
            homeroomTeacher1Score: 90,
            homeroomTeacher2Score: 88,
            averageScore: 86.6,
          },
        },
      }

      // Mock 响应应该使用后端格式
      const mockResponse = {
        id: 1,
        campus_name: mockCampus,
        major_name: mockMajor,
        class_name: mockClass,
        course_name: mockCourse,
        instructor_name: mockInstructor,
        student_id: 'S001',
        student_name: '张三',
        year: mockYear,
        month: mockMonth,
        project_scores: updateRequest.projectScores,
      }

      mockApi.put.mockResolvedValue({ data: mockResponse })

      const result = await pressInterviewScoreService.update(updateRequest)

      expect(result.projectScores['1'].instructor1Score).toBe(95)
    })
  })

  describe('查询压力面试成绩记录', () => {
    it('应该成功查询所有记录', async () => {
      const mockResponse = {
        records: [
          {
            id: 1,
            campus_name: mockCampus,
            major_name: mockMajor,
            class_name: mockClass,
            course_name: mockCourse,
            instructor_name: mockInstructor,
            student_id: 'S001',
            student_name: '张三',
            year: mockYear,
            month: mockMonth,
            project_scores: {
              '1': {
                instructor1Score: 80,
                instructor2Score: 85,
                instructor3Score: 75,
                homeroomTeacher1Score: 90,
                homeroomTeacher2Score: 88,
                averageScore: 83.6,
              },
            },
          },
        ],
        total: 1,
        page: 1,
        page_size: 20,
      }

      mockApi.get.mockResolvedValue({ data: mockResponse })

      const result = await pressInterviewScoreService.getList({}, mockCampus, mockClass)

      expect(mockApi.get).toHaveBeenCalledWith('/press-interview-scores/', {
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
      expect(result.list[0].studentName).toBe('张三')
    })

    it('应该支持分页查询', async () => {
      const mockResponse = {
        records: [],
        total: 50,
        page: 2,
        page_size: 20,
      }

      mockApi.get.mockResolvedValue({ data: mockResponse })

      const result = await pressInterviewScoreService.getList(
        { page: 2, pageSize: 20 },
        mockCampus
      )

      expect(result.page).toBe(2)
      expect(result.pageSize).toBe(20)
      expect(result.totalPages).toBe(3)
    })

    it('应该支持搜索查询', async () => {
      const mockResponse = {
        records: [
          {
            id: 1,
            campus_name: mockCampus,
            major_name: mockMajor,
            class_name: mockClass,
            course_name: mockCourse,
            instructor_name: mockInstructor,
            student_id: 'S001',
            student_name: '张三',
            year: mockYear,
            month: mockMonth,
            project_scores: {},
          },
        ],
        total: 1,
        page: 1,
        page_size: 20,
      }

      mockApi.get.mockResolvedValue({ data: mockResponse })

      const result = await pressInterviewScoreService.getList(
        { search: '张三' },
        mockCampus
      )

      expect(mockApi.get).toHaveBeenCalledWith('/press-interview-scores/', {
        params: expect.objectContaining({
          search: '张三',
        }),
      })

      expect(result.list).toHaveLength(1)
    })
  })

  describe('删除压力面试成绩记录', () => {
    it('应该成功删除记录', async () => {
      mockApi.delete.mockResolvedValue({ data: {} })

      await pressInterviewScoreService.delete(1)

      expect(mockApi.delete).toHaveBeenCalledWith('/press-interview-scores/', {
        params: { id: 1 },
      })
    })
  })

  describe('边界情况和错误处理', () => {
    it('应该处理空项目成绩', async () => {
      const request: CreatePressInterviewScoreRequest = {
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        instructorName: mockInstructor,
        studentId: 'S008',
        studentName: '郑十',
        year: mockYear,
        month: mockMonth,
        projectScores: {},
      }

      const mockResponse: PressInterviewScore = {
        id: 8,
        ...request,
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await pressInterviewScoreService.create(request)

      expect(Object.keys(result.projectScores)).toHaveLength(0)
    })

    it('应该处理分数边界值（0分和100分）', async () => {
      const testCases = [
        {
          name: '最低分',
          scores: {
            instructor1Score: 0,
            instructor2Score: 0,
            instructor3Score: 0,
            homeroomTeacher1Score: 0,
            homeroomTeacher2Score: 0,
            averageScore: 0,
          },
        },
        {
          name: '最高分',
          scores: {
            instructor1Score: 100,
            instructor2Score: 100,
            instructor3Score: 100,
            homeroomTeacher1Score: 100,
            homeroomTeacher2Score: 100,
            averageScore: 100,
          },
        },
      ]

      for (const testCase of testCases) {
        const request: CreatePressInterviewScoreRequest = {
          campusName: mockCampus,
          majorName: mockMajor,
          className: mockClass,
          courseName: mockCourse,
          instructorName: mockInstructor,
          studentId: 'S009',
          studentName: '王十一',
          year: mockYear,
          month: mockMonth,
          projectScores: {
            '1': testCase.scores,
          },
        }

        // Mock 响应应该使用后端格式
        const mockResponse = {
          id: 9,
          campus_name: mockCampus,
          major_name: mockMajor,
          class_name: mockClass,
          course_name: mockCourse,
          instructor_name: mockInstructor,
          student_id: 'S009',
          student_name: '王十一',
          year: mockYear,
          month: mockMonth,
          project_scores: {
            '1': testCase.scores,
          },
        }

        mockApi.post.mockResolvedValue({ data: mockResponse })

        const result = await pressInterviewScoreService.create(request)

        expect(result.projectScores['1'].averageScore).toBe(testCase.scores.averageScore)
      }
    })

    it('应该处理大量项目的成绩', async () => {
      const projectScores: Record<string, any> = {}
      for (let i = 1; i <= 10; i++) {
        projectScores[String(i)] = {
          instructor1Score: 70 + i,
          instructor2Score: 75 + i,
          instructor3Score: 70 + i,
          homeroomTeacher1Score: 80 + i,
          homeroomTeacher2Score: 78 + i,
          averageScore: 74.6 + i,
        }
      }

      const request: CreatePressInterviewScoreRequest = {
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        instructorName: mockInstructor,
        studentId: 'S010',
        studentName: '李十二',
        year: mockYear,
        month: mockMonth,
        projectScores,
      }

      // Mock 响应应该使用后端格式
      const mockResponse = {
        id: 10,
        campus_name: mockCampus,
        major_name: mockMajor,
        class_name: mockClass,
        course_name: mockCourse,
        instructor_name: mockInstructor,
        student_id: 'S010',
        student_name: '李十二',
        year: mockYear,
        month: mockMonth,
        project_scores: projectScores,
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await pressInterviewScoreService.create(request)

      expect(Object.keys(result.projectScores)).toHaveLength(10)
      expect(result.projectScores['1']).toBeDefined()
      expect(result.projectScores['10']).toBeDefined()
    })
  })
})

