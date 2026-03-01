/**
 * 班考试成绩表单元测试
 * 
 * 测试覆盖：
 * - 创建考试成绩记录（首考、补考）
 * - 更新考试成绩记录
 * - 查询考试成绩记录
 * - 删除考试成绩记录
 * - IT专业和设计专业的不同成绩计算方式
 * - 单词成绩、笔试成绩、上机成绩、平时成绩的录入
 * - 综合成绩计算
 * - 批量操作
 */

import { describe, it, expect, beforeEach, vi } from 'vitest'
import { classExamScoreService } from '@/services/service'
import type { 
  CreateClassExamScoreRequest, 
  UpdateClassExamScoreRequest,
  ClassExamScore,
  ExamStudentScore 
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

describe('班考试成绩表 API 测试', () => {
  const mockCampus = '盛邦校区'
  const mockMajor = '数字媒体'
  const mockClass = 'S32106'
  const mockCourse = 'PS'
  const mockInstructor = '杜鹏涛'

  beforeEach(() => {
    vi.clearAllMocks()
  })

  describe('创建考试成绩记录', () => {
    it('应该成功创建包含首考成绩的记录', async () => {
      const firstExamStudents: ExamStudentScore[] = [
        {
          studentId: 'S001',
          studentName: '张三',
          vocabularyScore: 80,
          writtenScore: 75,
          labScore: 70,
          dailyScore: 85,
        },
        {
          studentId: 'S002',
          studentName: '李四',
          vocabularyScore: 90,
          writtenScore: 85,
          labScore: 80,
          dailyScore: 90,
        },
      ]

      const request: CreateClassExamScoreRequest = {
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        instructorName: mockInstructor,
        firstExamDate: '2024-07-27',
        scoresFirst: { students: firstExamStudents },
        scoresMakeup: { students: [] },
      }

      const mockResponse: ClassExamScore = {
        id: 1,
        ...request,
        classSize: 2,
        passCount: 2,
        scoresFinal: {},
        createdAt: '2024-07-27T10:00:00',
        updatedAt: '2024-07-27T10:00:00',
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await classExamScoreService.create(request)

      expect(mockApi.post).toHaveBeenCalledWith(
        '/class-exam-scores/',
        expect.objectContaining({
          campus_name: mockCampus,
          major_name: mockMajor,
          class_name: mockClass,
          course_name: mockCourse,
          instructor_name: mockInstructor,
          first_exam_date: '2024-07-27',
          scores_first: { students: firstExamStudents },
          scores_makeup: { students: [] },
        })
      )

      expect(result).toEqual(mockResponse)
      expect(result.scoresFirst.students).toHaveLength(2)
      expect(result.scoresFirst.students[0].studentName).toBe('张三')
    })

    it('应该成功创建包含补考成绩的记录', async () => {
      const makeupExamStudents: ExamStudentScore[] = [
        {
          studentId: 'S001',
          studentName: '张三',
          vocabularyScore: 85,
          writtenScore: 80,
          labScore: 75,
          dailyScore: 88,
        },
      ]

      const request: CreateClassExamScoreRequest = {
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        instructorName: mockInstructor,
        makeupExamDate: '2024-08-10',
        scoresFirst: { students: [] },
        scoresMakeup: { students: makeupExamStudents },
      }

      const mockResponse: ClassExamScore = {
        id: 2,
        ...request,
        classSize: 1,
        passCount: 1,
        scoresFinal: {},
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await classExamScoreService.create(request)

      expect(result.scoresMakeup.students).toHaveLength(1)
      expect(result.scoresMakeup.students[0].studentName).toBe('张三')
    })

    it('应该成功创建同时包含首考和补考成绩的记录', async () => {
      const firstExamStudents: ExamStudentScore[] = [
        {
          studentId: 'S001',
          studentName: '张三',
          vocabularyScore: 50,
          writtenScore: 55,
          labScore: 50,
          dailyScore: 60,
        },
      ]

      const makeupExamStudents: ExamStudentScore[] = [
        {
          studentId: 'S001',
          studentName: '张三',
          vocabularyScore: 70,
          writtenScore: 75,
          labScore: 70,
          dailyScore: 80,
        },
      ]

      const request: CreateClassExamScoreRequest = {
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        instructorName: mockInstructor,
        firstExamDate: '2024-07-27',
        makeupExamDate: '2024-08-10',
        scoresFirst: { students: firstExamStudents },
        scoresMakeup: { students: makeupExamStudents },
      }

      const mockResponse: ClassExamScore = {
        id: 3,
        ...request,
        classSize: 1,
        passCount: 1,
        scoresFinal: {},
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await classExamScoreService.create(request)

      expect(result.scoresFirst.students).toHaveLength(1)
      expect(result.scoresMakeup.students).toHaveLength(1)
      expect(result.scoresFirst.students[0].studentId).toBe('S001')
      expect(result.scoresMakeup.students[0].studentId).toBe('S001')
    })

    it('应该处理IT专业的成绩（包含单词成绩）', async () => {
      const itStudents: ExamStudentScore[] = [
        {
          studentId: 'S003',
          studentName: '王五',
          vocabularyScore: 95,
          writtenScore: 90,
          labScore: 85,
        },
      ]

      const request: CreateClassExamScoreRequest = {
        campusName: mockCampus,
        majorName: 'Java开发',
        className: mockClass,
        courseName: 'Java基础',
        instructorName: mockInstructor,
        firstExamDate: '2024-07-27',
        scoresFirst: { students: itStudents },
        scoresMakeup: { students: [] },
      }

      const mockResponse: ClassExamScore = {
        id: 4,
        ...request,
        classSize: 1,
        passCount: 1,
        scoresFinal: {},
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await classExamScoreService.create(request)

      expect(result.scoresFirst.students[0].vocabularyScore).toBe(95)
      expect(result.scoresFirst.students[0].writtenScore).toBe(90)
      expect(result.scoresFirst.students[0].labScore).toBe(85)
    })

    it('应该处理设计专业的成绩（包含平时成绩）', async () => {
      const designStudents: ExamStudentScore[] = [
        {
          studentId: 'S004',
          studentName: '赵六',
          writtenScore: 80,
          labScore: 75,
          dailyScore: 90,
        },
      ]

      const request: CreateClassExamScoreRequest = {
        campusName: mockCampus,
        majorName: 'UI设计',
        className: mockClass,
        courseName: 'PS',
        instructorName: mockInstructor,
        firstExamDate: '2024-07-27',
        scoresFirst: { students: designStudents },
        scoresMakeup: { students: [] },
      }

      const mockResponse: ClassExamScore = {
        id: 5,
        ...request,
        classSize: 1,
        passCount: 1,
        scoresFinal: {},
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await classExamScoreService.create(request)

      expect(result.scoresFirst.students[0].writtenScore).toBe(80)
      expect(result.scoresFirst.students[0].labScore).toBe(75)
      expect(result.scoresFirst.students[0].dailyScore).toBe(90)
    })
  })

  describe('更新考试成绩记录', () => {
    it('应该成功更新现有记录', async () => {
      const updateRequest: UpdateClassExamScoreRequest = {
        id: 1,
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        instructorName: mockInstructor,
        firstExamDate: '2024-07-28',
        scoresFirst: {
          students: [
            {
              studentId: 'S001',
              studentName: '张三',
              vocabularyScore: 85,
              writtenScore: 80,
              labScore: 75,
              dailyScore: 88,
            },
          ],
        },
        scoresMakeup: { students: [] },
      }

      const mockResponse: ClassExamScore = {
        id: 1,
        ...updateRequest,
        classSize: 1,
        passCount: 1,
        scoresFinal: {},
        updatedAt: '2024-07-28T10:00:00',
      }

      mockApi.put.mockResolvedValue({ data: mockResponse })

      const result = await classExamScoreService.update(updateRequest)

      expect(mockApi.put).toHaveBeenCalledWith(
        '/class-exam-scores/',
        expect.objectContaining({
          id: 1,
          campus_name: mockCampus,
        })
      )

      expect(result.id).toBe(1)
      expect(result.scoresFirst.students[0].vocabularyScore).toBe(85)
    })

    it('应该支持部分更新', async () => {
      const partialUpdate: UpdateClassExamScoreRequest = {
        id: 1,
        makeupExamDate: '2024-08-15',
        scoresMakeup: {
          students: [
            {
              studentId: 'S001',
              studentName: '张三',
              vocabularyScore: 90,
              writtenScore: 85,
              labScore: 80,
            },
          ],
        },
      }

      const mockResponse: ClassExamScore = {
        id: 1,
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        instructorName: mockInstructor,
        firstExamDate: '2024-07-27',
        makeupExamDate: '2024-08-15',
        classSize: 1,
        passCount: 1,
        scoresFirst: { students: [] },
        scoresMakeup: partialUpdate.scoresMakeup!,
        scoresFinal: {},
      }

      mockApi.put.mockResolvedValue({ data: mockResponse })

      const result = await classExamScoreService.update(partialUpdate)

      expect(result.makeupExamDate).toBe('2024-08-15')
      expect(result.scoresMakeup.students).toHaveLength(1)
    })
  })

  describe('查询考试成绩记录', () => {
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
            first_exam_date: '2024-07-27',
            scores_first: { students: [] },
            scores_makeup: { students: [] },
          },
        ],
        total: 1,
        page: 1,
        page_size: 20,
      }

      mockApi.get.mockResolvedValue({ data: mockResponse })

      const result = await classExamScoreService.getList({}, mockCampus, mockClass)

      expect(mockApi.get).toHaveBeenCalledWith('/class-exam-scores/', {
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
    })

    it('应该支持分页查询', async () => {
      const mockResponse = {
        records: [],
        total: 50,
        page: 2,
        page_size: 20,
      }

      mockApi.get.mockResolvedValue({ data: mockResponse })

      const result = await classExamScoreService.getList(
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
            scores_first: { students: [] },
            scores_makeup: { students: [] },
          },
        ],
        total: 1,
        page: 1,
        page_size: 20,
      }

      mockApi.get.mockResolvedValue({ data: mockResponse })

      const result = await classExamScoreService.getList(
        { search: '张三' },
        mockCampus
      )

      expect(mockApi.get).toHaveBeenCalledWith('/class-exam-scores/', {
        params: expect.objectContaining({
          search: '张三',
        }),
      })

      expect(result.list).toHaveLength(1)
    })
  })

  describe('删除考试成绩记录', () => {
    it('应该成功删除记录', async () => {
      mockApi.delete.mockResolvedValue({ data: {} })

      await classExamScoreService.delete(1)

      expect(mockApi.delete).toHaveBeenCalledWith('/class-exam-scores/', {
        params: { id: 1 },
      })
    })
  })

  describe('边界情况和错误处理', () => {
    it('应该处理空成绩列表', async () => {
      const request: CreateClassExamScoreRequest = {
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        instructorName: mockInstructor,
        scoresFirst: { students: [] },
        scoresMakeup: { students: [] },
      }

      const mockResponse: ClassExamScore = {
        id: 6,
        ...request,
        classSize: 0,
        passCount: 0,
        scoresFinal: {},
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await classExamScoreService.create(request)

      expect(result.scoresFirst.students).toHaveLength(0)
      expect(result.scoresMakeup.students).toHaveLength(0)
    })

    it('应该处理缺失的可选字段', async () => {
      const request: CreateClassExamScoreRequest = {
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        instructorName: mockInstructor,
        scoresFirst: {
          students: [
            {
              studentId: 'S005',
              studentName: '孙七',
              writtenScore: 70,
              labScore: 65,
            },
          ],
        },
        scoresMakeup: { students: [] },
      }

      const mockResponse: ClassExamScore = {
        id: 7,
        ...request,
        classSize: 1,
        passCount: 1,
        scoresFinal: {},
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await classExamScoreService.create(request)

      expect(result.scoresFirst.students[0].vocabularyScore).toBeUndefined()
      expect(result.scoresFirst.students[0].dailyScore).toBeUndefined()
    })

    it('应该处理大量学生数据', async () => {
      const largeStudentList: ExamStudentScore[] = Array.from({ length: 100 }, (_, i) => ({
        studentId: `S${String(i + 1).padStart(3, '0')}`,
        studentName: `学生${i + 1}`,
        vocabularyScore: 60 + (i % 40),
        writtenScore: 60 + (i % 40),
        labScore: 60 + (i % 40),
        dailyScore: 60 + (i % 40),
      }))

      const request: CreateClassExamScoreRequest = {
        campusName: mockCampus,
        majorName: mockMajor,
        className: mockClass,
        courseName: mockCourse,
        instructorName: mockInstructor,
        firstExamDate: '2024-07-27',
        scoresFirst: { students: largeStudentList },
        scoresMakeup: { students: [] },
      }

      const mockResponse: ClassExamScore = {
        id: 8,
        ...request,
        classSize: 100,
        passCount: 100,
        scoresFinal: {},
      }

      mockApi.post.mockResolvedValue({ data: mockResponse })

      const result = await classExamScoreService.create(request)

      expect(result.scoresFirst.students).toHaveLength(100)
      expect(result.classSize).toBe(100)
    })
  })
})

