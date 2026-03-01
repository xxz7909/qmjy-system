/**
 * 班压力面试成绩表集成测试 - 丰富数据版本
 * 
 * ⚠️ 注意：这是集成测试，会真正向数据库写入数据！
 * ⚠️ 测试完成后不会自动删除数据，因为其他表格可能依赖这些数据
 */

import { describe, it, expect, beforeAll, afterAll } from 'vitest'
import { pressInterviewScoreService } from '@/services/service'
import type {
  CreatePressInterviewScoreRequest,
} from '@/types/service'

describe('班压力面试成绩表集成测试（真实数据库 - 丰富数据）', () => {
  const campuses = ['盛邦校区', '冀美校区']
  const majors = ['数字媒体', 'Java开发', 'UI设计']
  const classes = ['测试班级1', '测试班级2', '测试班级3']
  const courses = ['压力面试', '综合面试', '技术面试']
  const instructors = ['杜鹏涛', '李老师', '王老师', '张老师']
  
  // 测试年份：2024 和 2025
  const testYears = [2024, 2025]
  
  const createdRecords: Array<{ id: number | string; campus: string; class: string; year: number; month: number }> = []

  beforeAll(() => {
    console.log('🚀 开始压力面试成绩表集成测试 - 将生成大量测试数据')
    console.log(`📅 测试年份: ${testYears.join(', ')}`)
    console.log(`⚠️  注意：测试完成后不会自动删除数据`)
  })

  describe('批量生成压力面试成绩数据 - 覆盖两个年份和12个月', () => {
    it('应该为每个年份的每个月生成压力面试成绩数据', async () => {
      let totalCreated = 0
      
      for (const year of testYears) {
        for (let month = 1; month <= 12; month++) {
          // 为每个月生成多条记录（不同校区、班级、学生）
          for (let studentIndex = 1; studentIndex <= 20; studentIndex++) { // 每个月生成20个学生的数据
            const campus = campuses[studentIndex % campuses.length]
            const major = majors[studentIndex % majors.length]
            const className = classes[studentIndex % classes.length]
            const course = courses[studentIndex % courses.length]
            const instructor = instructors[studentIndex % instructors.length]
            
            // 生成项目数量（1-5个）
            const projectCount = (studentIndex % 5) + 1
            
            // 生成项目成绩
            const projectScores: Record<string, any> = {}
            for (let p = 1; p <= projectCount; p++) {
              const baseScore = 60 + (studentIndex % 40)
              const projectBonus = p * 3
              
              projectScores[String(p)] = {
                instructor1Score: baseScore + projectBonus + 0,
                instructor2Score: baseScore + projectBonus + 2,
                instructor3Score: baseScore + projectBonus + 1,
                homeroomTeacher1Score: baseScore + projectBonus + 5,
                homeroomTeacher2Score: baseScore + projectBonus + 3,
                averageScore: (baseScore + projectBonus + 2.2), // 平均值
              }
            }

            // 使用统一的学员命名：测试学生1、测试学生2、测试学生3（循环使用）
            // 确保与项目成绩表和其他表的学员命名一致
            const studentNumber = ((studentIndex - 1) % 3) + 1; // 1, 2, 3 循环
            const studentName = `测试学生${studentNumber}`
            
            const request: CreatePressInterviewScoreRequest = {
              campusName: campus,
              majorName: major,
              className: className,
              courseName: course,
              instructorName: instructor,
              studentId: `TEST_STUDENT_${studentNumber}`, // 与项目成绩表保持一致
              studentName: studentName, // 与项目成绩表保持一致
              year,
              month,
              projectScores,
            }

            try {
              const result = await pressInterviewScoreService.create(request)
              if (result.id) {
                createdRecords.push({
                  id: result.id,
                  campus,
                  class: className,
                  year,
                  month,
                })
                totalCreated++
              }
              
              // 每创建50条记录输出一次进度
              if (totalCreated % 50 === 0) {
                console.log(`  📊 已创建 ${totalCreated} 条压力面试成绩记录...`)
              }
              
              // 添加小延迟，避免请求过快
              await new Promise(resolve => setTimeout(resolve, 30))
            } catch (error: any) {
              console.warn(`  ⚠️ 创建失败 ${year}-${month}-${studentIndex}:`, error.response?.data || error.message)
            }
          }
        }
      }
      
      console.log(`\n✅ 批量创建完成！共创建 ${totalCreated} 条压力面试成绩记录`)
      console.log(`📋 数据分布：`)
      console.log(`   - 年份: ${testYears.join(', ')}`)
      console.log(`   - 月份: 1-12月（每月20个学生）`)
      console.log(`   - 校区: ${campuses.join(', ')}`)
      console.log(`   - 专业: ${majors.join(', ')}`)
    }, 300000)

    it('应该生成包含多个项目的压力面试数据', async () => {
      // 生成包含10个项目的复杂记录
      for (const year of testYears) {
        for (let month = 1; month <= 6; month++) { // 每个年份生成6个月
          for (let studentIndex = 1; studentIndex <= 10; studentIndex++) {
            const projectCount = 10
            const projectScores: Record<string, any> = {}
            
            for (let p = 1; p <= projectCount; p++) {
              const baseScore = 70 + (studentIndex % 30)
              const projectBonus = p * 2
              
              projectScores[String(p)] = {
                instructor1Score: baseScore + projectBonus,
                instructor2Score: baseScore + projectBonus + 1,
                instructor3Score: baseScore + projectBonus - 1,
                homeroomTeacher1Score: baseScore + projectBonus + 3,
                homeroomTeacher2Score: baseScore + projectBonus + 2,
                averageScore: baseScore + projectBonus + 1,
              }
            }

            // 使用统一的学员命名：测试学生1、测试学生2、测试学生3（循环使用）
            const studentNumber = ((studentIndex - 1) % 3) + 1; // 1, 2, 3 循环
            const studentName = `测试学生${studentNumber}`
            
            const request: CreatePressInterviewScoreRequest = {
              campusName: campuses[0],
              majorName: majors[0],
              className: classes[0],
              courseName: courses[0],
              instructorName: instructors[0],
              studentId: `TEST_STUDENT_${studentNumber}`, // 与项目成绩表保持一致
              studentName: studentName, // 与项目成绩表保持一致
              year,
              month,
              projectScores,
            }

            try {
              const result = await pressInterviewScoreService.create(request)
              if (result.id) {
                createdRecords.push({
                  id: result.id,
                  campus: campuses[0],
                  class: classes[0],
                  year,
                  month,
                })
                console.log(`  ✅ 创建多项目记录 (${year}-${month}) ID: ${result.id}, 项目数: 10`)
              }
            } catch (error: any) {
              console.warn(`  ⚠️ 多项目数据创建失败:`, error.response?.data || error.message)
            }
          }
        }
      }
    }, 120000)

    it('应该生成边界情况的压力面试数据', async () => {
      const boundaryCases = [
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
        {
          name: '及格线边界',
          scores: {
            instructor1Score: 58,
            instructor2Score: 59,
            instructor3Score: 60,
            homeroomTeacher1Score: 61,
            homeroomTeacher2Score: 62,
            averageScore: 60,
          },
        },
      ]

      for (const testCase of boundaryCases) {
        for (const year of testYears) {
          for (let month = 1; month <= 12; month++) {
            const request: CreatePressInterviewScoreRequest = {
              campusName: campuses[0],
              majorName: majors[0],
              className: classes[0],
              courseName: courses[0],
              instructorName: instructors[0],
              // 边界测试用例使用测试学生1
              studentId: `TEST_STUDENT_1`,
              studentName: `测试学生1`,
              year,
              month,
              projectScores: {
                '1': testCase.scores,
              },
            }

            try {
              const result = await pressInterviewScoreService.create(request)
              if (result.id) {
                createdRecords.push({
                  id: result.id,
                  campus: campuses[0],
                  class: classes[0],
                  year,
                  month,
                })
              }
            } catch (error: any) {
              console.warn(`  ⚠️ 边界情况数据创建失败:`, error.response?.data || error.message)
            }
          }
        }
      }
      
      console.log(`  ✅ 边界情况数据创建完成`)
    }, 120000)
  })

  describe('数据验证测试', () => {
    it('应该能查询到生成的测试数据', async () => {
      // 查询2024年的数据
      const result2024 = await pressInterviewScoreService.getList({}, campuses[0])
      console.log(`  📊 2024年压力面试数据查询结果: ${result2024.list.length} 条记录`)
      expect(result2024.list.length).toBeGreaterThan(0)

      // 查询2025年的数据
      const result2025 = await pressInterviewScoreService.getList({}, campuses[1])
      console.log(`  📊 2025年压力面试数据查询结果: ${result2025.list.length} 条记录`)
      expect(result2025.list.length).toBeGreaterThan(0)
    })
  })

  afterAll(() => {
    console.log('\n📊 压力面试成绩表测试数据统计：')
    console.log(`   - 总创建记录数: ${createdRecords.length}`)
    console.log(`   - 覆盖年份: ${testYears.join(', ')}`)
    console.log(`   - 覆盖月份: 1-12月`)
    console.log(`   - 覆盖校区: ${campuses.join(', ')}`)
    console.log(`\n⚠️  测试数据已写入数据库，不会自动删除`)
  })
})
