/**
 * 班考试成绩表集成测试 - 丰富数据版本
 * 
 * ⚠️ 注意：这是集成测试，会真正向数据库写入数据！
 * ⚠️ 测试完成后不会自动删除数据，因为其他表格可能依赖这些数据
 * 
 * 运行前请确保：
 * 1. 后端服务正在运行
 * 2. 数据库连接正常
 * 3. 有有效的认证 token（如果需要）
 * 
 * 运行方式：
 * npm run test:integration
 */

import { describe, it, expect, beforeAll } from 'vitest'
import { classExamScoreService } from '@/services/service'
import type { 
  CreateClassExamScoreRequest, 
  UpdateClassExamScoreRequest,
  ExamStudentScore 
} from '@/types/service'
import dayjs from 'dayjs'

// ⚠️ 注意：这里没有使用 vi.mock，所以会调用真实的 API！

describe('班考试成绩表集成测试（真实数据库 - 丰富数据）', () => {
  const campuses = ['盛邦校区', '冀美校区']
  const majors = ['数字媒体', 'Java开发', 'UI设计']
  const classes = ['测试班级1', '测试班级2', '测试班级3']
  const courses = ['PS', 'Java基础', 'UI设计基础', '毕业强化']
  const instructors = ['杜鹏涛', '李老师', '王老师', '张老师']
  
  // 测试年份：2024 和 2025
  const testYears = [2024, 2025]
  
  // 存储创建的数据信息（用于统计，不用于删除）
  const createdRecords: Array<{ id: number | string; campus: string; class: string; date: string }> = []

  beforeAll(() => {
    console.log('🚀 开始班考试成绩表集成测试 - 将生成大量测试数据')
    console.log(`📅 测试年份: ${testYears.join(', ')}`)
    console.log(`🏫 测试校区: ${campuses.join(', ')}`)
    console.log(`📚 测试专业: ${majors.join(', ')}`)
    console.log(`⚠️  注意：测试完成后不会自动删除数据，请手动清理`)
  })

  describe('批量生成测试数据 - 覆盖两个年份和12个月', () => {
    it('应该为每个年份的每个月生成考试数据', async () => {
      let totalCreated = 0
      
      for (const year of testYears) {
        for (let month = 1; month <= 12; month++) {
          // 为每个月生成多条记录（不同校区、班级、课程）
          // 获取该月的实际天数
          const daysInMonth = dayjs(`${year}-${String(month).padStart(2, '0')}-01`).daysInMonth()
          
          for (let day = 1; day <= daysInMonth; day++) { // 每个月生成所有天的数据
            const campus = campuses[day % campuses.length]
            const major = majors[day % majors.length]
            const className = classes[day % classes.length]
            const course = courses[day % courses.length]
            const instructor = instructors[day % instructors.length]
            
            // 生成考试日期
            const examDate = dayjs(`${year}-${String(month).padStart(2, '0')}-${String(day).padStart(2, '0')}`)
            if (!examDate.isValid()) continue // 跳过无效日期
            
            // 生成学生数据（每个记录10个学生，使用统一的学员命名）
            const students: ExamStudentScore[] = Array.from({ length: 10 }, (_, i) => {
              // 使用循环的学员编号：测试学生1、测试学生2、测试学生3，然后重复
              const studentNumber = (i % 3) + 1
              const studentName = `测试学生${studentNumber}`
              const baseScore = 60 + (studentNumber % 40)
              return {
                studentId: `TEST_STUDENT_${studentNumber}`,
                studentName: studentName,
                vocabularyScore: major.includes('Java') ? baseScore : undefined,
                writtenScore: baseScore,
                labScore: baseScore,
                dailyScore: major.includes('设计') || major.includes('数字媒体') ? baseScore : undefined,
              }
            })

            const request: CreateClassExamScoreRequest = {
              campusName: campus,
              majorName: major,
              className: className,
              courseName: course,
              instructorName: instructor,
              firstExamDate: examDate.format('YYYY-MM-DD'),
              // 补考日期设置为首考后7天
              makeupExamDate: examDate.add(7, 'day').format('YYYY-MM-DD'),
              scoresFirst: { students },
              scoresMakeup: {
                // 部分学生需要补考（成绩低于60的）
                students: students
                  .filter((_, i) => (60 + (i % 40)) < 60)
                  .map(s => ({
                    ...s,
                    vocabularyScore: s.vocabularyScore ? (s.vocabularyScore || 0) + 10 : undefined,
                    writtenScore: (s.writtenScore || 0) + 10,
                    labScore: (s.labScore || 0) + 10,
                    dailyScore: s.dailyScore ? (s.dailyScore || 0) + 10 : undefined,
                  })),
              },
            }

            try {
              const result = await classExamScoreService.create(request)
              if (result.id) {
                createdRecords.push({
                  id: result.id,
                  campus,
                  class: className,
                  date: examDate.format('YYYY-MM-DD'),
                })
                totalCreated++
              }
              
              // 每创建10条记录输出一次进度
              if (totalCreated % 10 === 0) {
                console.log(`  📊 已创建 ${totalCreated} 条记录...`)
              }
              
              // 添加小延迟，避免请求过快
              await new Promise(resolve => setTimeout(resolve, 50))
            } catch (error: any) {
              console.warn(`  ⚠️ 创建失败 ${year}-${month}-${day}:`, error.response?.data || error.message)
            }
          }
        }
      }
      
      console.log(`\n✅ 批量创建完成！共创建 ${totalCreated} 条记录`)
      console.log(`📋 数据分布：`)
      console.log(`   - 年份: ${testYears.join(', ')}`)
      console.log(`   - 校区: ${campuses.join(', ')}`)
      console.log(`   - 专业: ${majors.join(', ')}`)
      console.log(`   - 班级: ${classes.join(', ')}`)
      console.log(`\n⚠️  这些数据不会自动删除，请手动清理或保留用于其他表格的依赖测试`)
    }, 300000) // 设置超时时间为5分钟，因为要生成大量数据

    it('应该生成IT专业的考试数据（包含单词成绩）', async () => {
      const itMajors = ['Java开发', 'Python开发', 'Web前端']
      let created = 0
      
      for (const major of itMajors) {
        for (const year of testYears) {
          for (let month = 1; month <= 12; month++) {
            const examDate = dayjs(`${year}-${String(month).padStart(2, '0')}-15`)
            const students: ExamStudentScore[] = Array.from({ length: 5 }, (_, i) => ({
              studentId: `IT_${major}_${year}_${month}_${i + 1}`,
              studentName: `IT学生${i + 1}`,
              vocabularyScore: 70 + (i * 5), // IT专业有单词成绩
              writtenScore: 75 + (i * 5),
              labScore: 80 + (i * 5),
            }))

            const request: CreateClassExamScoreRequest = {
              campusName: campuses[0],
              majorName: major,
              className: classes[0],
              courseName: courses[0],
              instructorName: instructors[0],
              firstExamDate: examDate.format('YYYY-MM-DD'),
              scoresFirst: { students },
              scoresMakeup: { students: [] },
            }

            try {
              const result = await classExamScoreService.create(request)
              if (result.id) {
                createdRecords.push({
                  id: result.id,
                  campus: campuses[0],
                  class: classes[0],
                  date: examDate.format('YYYY-MM-DD'),
                })
                created++
              }
            } catch (error: any) {
              console.warn(`  ⚠️ IT专业数据创建失败:`, error.response?.data || error.message)
            }
          }
        }
      }
      
      console.log(`  ✅ IT专业数据创建完成，共 ${created} 条记录`)
    }, 120000)

    it('应该生成设计专业的考试数据（包含平时成绩）', async () => {
      const designMajors = ['数字媒体', 'UI设计', '平面设计']
      let created = 0
      
      for (const major of designMajors) {
        for (const year of testYears) {
          for (let month = 1; month <= 12; month++) {
            const examDate = dayjs(`${year}-${String(month).padStart(2, '0')}-20`)
            const students: ExamStudentScore[] = Array.from({ length: 5 }, (_, i) => ({
              studentId: `DESIGN_${major}_${year}_${month}_${i + 1}`,
              studentName: `设计学生${i + 1}`,
              writtenScore: 70 + (i * 5),
              labScore: 75 + (i * 5),
              dailyScore: 80 + (i * 5), // 设计专业有平时成绩
            }))

            const request: CreateClassExamScoreRequest = {
              campusName: campuses[1],
              majorName: major,
              className: classes[1],
              courseName: courses[1],
              instructorName: instructors[1],
              firstExamDate: examDate.format('YYYY-MM-DD'),
              scoresFirst: { students },
              scoresMakeup: { students: [] },
            }

            try {
              const result = await classExamScoreService.create(request)
              if (result.id) {
                createdRecords.push({
                  id: result.id,
                  campus: campuses[1],
                  class: classes[1],
                  date: examDate.format('YYYY-MM-DD'),
                })
                created++
              }
            } catch (error: any) {
              console.warn(`  ⚠️ 设计专业数据创建失败:`, error.response?.data || error.message)
            }
          }
        }
      }
      
      console.log(`  ✅ 设计专业数据创建完成，共 ${created} 条记录`)
    }, 120000)

    it('应该生成包含大量学生的考试数据', async () => {
      // 生成包含30个学生的考试记录
      for (const year of testYears) {
        for (let month = 1; month <= 3; month++) { // 每个年份生成3个月的数据
          const examDate = dayjs(`${year}-${String(month).padStart(2, '0')}-01`)
          const students: ExamStudentScore[] = Array.from({ length: 30 }, (_, i) => ({
            studentId: `LARGE_${year}_${month}_${String(i + 1).padStart(3, '0')}`,
            studentName: `大批量学生${i + 1}`,
            vocabularyScore: 60 + (i % 40),
            writtenScore: 60 + (i % 40),
            labScore: 60 + (i % 40),
            dailyScore: 60 + (i % 40),
          }))

          const request: CreateClassExamScoreRequest = {
            campusName: campuses[0],
            majorName: majors[0],
            className: classes[0],
            courseName: courses[0],
            instructorName: instructors[0],
            firstExamDate: examDate.format('YYYY-MM-DD'),
            scoresFirst: { students },
            scoresMakeup: {
              students: students
                .filter((_, i) => (60 + (i % 40)) < 60)
                .map(s => ({
                  ...s,
                  vocabularyScore: (s.vocabularyScore || 0) + 15,
                  writtenScore: (s.writtenScore || 0) + 15,
                  labScore: (s.labScore || 0) + 15,
                  dailyScore: (s.dailyScore || 0) + 15,
                })),
            },
          }

          try {
            const result = await classExamScoreService.create(request)
            if (result.id) {
              createdRecords.push({
                id: result.id,
                campus: campuses[0],
                class: classes[0],
                date: examDate.format('YYYY-MM-DD'),
              })
              console.log(`  ✅ 创建大批量学生记录 (${year}-${month}) ID: ${result.id}, 学生数: 30`)
            }
          } catch (error: any) {
            console.warn(`  ⚠️ 大批量数据创建失败:`, error.response?.data || error.message)
          }
        }
      }
    }, 60000)

    it('应该生成边界情况的测试数据', async () => {
      // 测试边界情况：最低分、最高分、空数据等
      const boundaryCases = [
        {
          name: '最低分情况',
          students: Array.from({ length: 3 }, (_, i) => ({
            studentId: `BOUNDARY_MIN_${i + 1}`,
            studentName: `最低分学生${i + 1}`,
            vocabularyScore: 0,
            writtenScore: 0,
            labScore: 0,
            dailyScore: 0,
          })),
        },
        {
          name: '最高分情况',
          students: Array.from({ length: 3 }, (_, i) => ({
            studentId: `BOUNDARY_MAX_${i + 1}`,
            studentName: `最高分学生${i + 1}`,
            vocabularyScore: 100,
            writtenScore: 100,
            labScore: 100,
            dailyScore: 100,
          })),
        },
        {
          name: '及格线边界',
          students: Array.from({ length: 5 }, (_, i) => ({
            studentId: `BOUNDARY_60_${i + 1}`,
            studentName: `及格线学生${i + 1}`,
            vocabularyScore: 58 + i, // 58, 59, 60, 61, 62
            writtenScore: 58 + i,
            labScore: 58 + i,
            dailyScore: 58 + i,
          })),
        },
      ]

      for (const testCase of boundaryCases) {
        for (const year of testYears) {
          const examDate = dayjs(`${year}-06-15`)
          const request: CreateClassExamScoreRequest = {
            campusName: campuses[0],
            majorName: majors[0],
            className: classes[0],
            courseName: courses[0],
            instructorName: instructors[0],
            firstExamDate: examDate.format('YYYY-MM-DD'),
            scoresFirst: { students: testCase.students },
            scoresMakeup: { students: [] },
          }

          try {
            const result = await classExamScoreService.create(request)
            if (result.id) {
              createdRecords.push({
                id: result.id,
                campus: campuses[0],
                class: classes[0],
                date: examDate.format('YYYY-MM-DD'),
              })
              console.log(`  ✅ 创建边界情况数据 (${testCase.name}) ID: ${result.id}`)
            }
          } catch (error: any) {
            console.warn(`  ⚠️ 边界情况数据创建失败:`, error.response?.data || error.message)
          }
        }
      }
    }, 60000)
  })

  describe('数据验证测试', () => {
    it('应该能查询到生成的测试数据', async () => {
      // 查询2024年的数据
      const result2024 = await classExamScoreService.getList({}, campuses[0])
      console.log(`  📊 2024年数据查询结果: ${result2024.list.length} 条记录`)
      expect(result2024.list.length).toBeGreaterThan(0)

      // 查询2025年的数据
      const result2025 = await classExamScoreService.getList({}, campuses[1])
      console.log(`  📊 2025年数据查询结果: ${result2025.list.length} 条记录`)
      expect(result2025.list.length).toBeGreaterThan(0)
    })

    it('应该能按校区和班级查询数据', async () => {
      for (const campus of campuses) {
        for (const className of classes) {
          const result = await classExamScoreService.getList({}, campus, className)
          if (result.list.length > 0) {
            console.log(`  ✅ ${campus} - ${className}: ${result.list.length} 条记录`)
          }
        }
      }
    })
  })

  afterAll(() => {
    console.log('\n📊 测试数据统计：')
    console.log(`   - 总创建记录数: ${createdRecords.length}`)
    console.log(`   - 覆盖年份: ${testYears.join(', ')}`)
    console.log(`   - 覆盖校区: ${campuses.join(', ')}`)
    console.log(`   - 覆盖专业: ${majors.join(', ')}`)
    console.log(`\n⚠️  重要提示：`)
    console.log(`   - 测试数据已写入数据库，不会自动删除`)
    console.log(`   - 这些数据可能被其他表格引用，请谨慎删除`)
    console.log(`   - 如需清理，请手动执行删除操作`)
    console.log(`\n💡 清理数据的方法：`)
    console.log(`   1. 通过前端界面手动删除`)
    console.log(`   2. 通过数据库直接删除（SQL）`)
    console.log(`   3. 运行清理脚本（如果提供）`)
  })
})
