/**
 * 班项目成绩表集成测试 - 丰富数据版本
 * 
 * ⚠️ 注意：这是集成测试，会真正向数据库写入数据！
 * ⚠️ 测试完成后不会自动删除数据，因为其他表格可能依赖这些数据
 */

import { describe, it, expect, beforeAll, afterAll } from 'vitest'
import { projectGradeRegisterService } from '@/services/service'
import type {
  CreateProjectGradeRegisterRequest,
} from '@/types/service'
import dayjs from 'dayjs'

describe('班项目成绩表集成测试（真实数据库 - 丰富数据）', () => {
  const campuses = ['盛邦校区', '冀美校区']
  const majors = ['数字媒体', 'Java开发', 'UI设计']
  const classes = ['测试班级1', '测试班级2', '测试班级3']
  const courses = ['毕业强化', '项目实战', '综合实训']
  const teachers = ['杜鹏涛', '李老师', '王老师', '张老师']
  
  // 测试年份：2024 和 2025
  const testYears = [2024, 2025]
  
  const createdRecords: Array<{ id: number | string; campus: string; class: string }> = []

  beforeAll(() => {
    console.log('🚀 开始项目成绩表集成测试 - 将生成大量测试数据')
    console.log(`📅 测试年份: ${testYears.join(', ')}`)
    console.log(`⚠️  注意：测试完成后不会自动删除数据`)
  })

  describe('批量生成项目成绩数据 - 覆盖两个年份和12个月', () => {
    it('应该为每个年份的每个月生成项目成绩数据', async () => {
      let totalCreated = 0
      
      for (const year of testYears) {
        for (let month = 1; month <= 12; month++) {
          // 为每个月生成多条记录（不同校区、班级）
          for (let day = 1; day <= 15; day++) { // 每个月生成15天的数据
            const campus = campuses[day % campuses.length]
            const major = majors[day % majors.length]
            const className = classes[day % classes.length]
            const course = courses[day % courses.length]
            const teacher = teachers[day % teachers.length]
            
            // 生成项目数量（1-5个）
            const projectCount = (day % 5) + 1
            
            // 生成学生数据（每个记录20个学生，使用统一的学员命名）
            const students = Array.from({ length: 20 }, (_, i) => {
              // 使用循环的学员编号：测试学生1、测试学生2、测试学生3，然后重复
              const studentNumber = (i % 3) + 1
              const studentName = `测试学生${studentNumber}`
              const student: any = {
                key: String(i + 1),
                studentNo: `TEST_STUDENT_${studentNumber}`,
                studentName: studentName,
              }
              
              // 为每个项目生成3次尝试的成绩
              for (let p = 1; p <= projectCount; p++) {
                for (let a = 1; a <= 3; a++) {
                  const baseScore = 60 + (studentNumber % 40) + (a * 5) // 每次尝试分数递增
                  const score = baseScore > 100 ? 100 : baseScore
                  student[`p${p}a${a}`] = {
                    score: score,
                    comment: `项目${p}第${a}次尝试，表现${score >= 80 ? '优秀' : score >= 60 ? '良好' : '需改进'}`,
                  }
                }
              }
              
              return student
            })

            // 生成项目名称
            const projectNames = Array.from({ length: projectCount }, (_, p) => 
              `项目${p + 1}_${year}年${month}月${day}日`
            )

            // 生成项目提交日期（每个项目3次尝试的日期）
            // 前端期望格式：string[][]，每个项目有3个日期字符串
            const projectAttemptDates = Array.from({ length: projectCount }, (_, p) => {
              const baseDate = dayjs(`${year}-${String(month).padStart(2, '0')}-${String(day).padStart(2, '0')}`)
              return [
                baseDate.add(p * 7, 'day').format('YYYY/M/D'), // 格式：YYYY/M/D
                baseDate.add(p * 7 + 3, 'day').format('YYYY/M/D'),
                baseDate.add(p * 7 + 6, 'day').format('YYYY/M/D'),
              ]
            })

            // 生成评分人名称
            const raterNames = Array.from({ length: projectCount }, () => [
              `教员1_${teacher}`,
              `教员2_${teacher}`,
              `教员3_${teacher}`,
              `班主任1`,
              `班主任2`,
            ])

            // 计算统计信息
            const classSize = students.length
            const actualSubmissions = classSize * projectCount
            const passCount = Math.floor(actualSubmissions * 0.8) // 80%合格率

            const request: CreateProjectGradeRegisterRequest = {
              campusName: campus,
              majorName: major,
              className: className,
              courseName: course,
              teacherName: teacher,
              projectCount,
              classSize,
              actualSubmissions,
              passCount,
              projectNames,
              projectAttemptDates,
              raterNames,
              students,
            }

            try {
              const result = await projectGradeRegisterService.create(request)
              if (result.id) {
                createdRecords.push({
                  id: result.id,
                  campus,
                  class: className,
                })
                totalCreated++
              }
              
              // 每创建10条记录输出一次进度
              if (totalCreated % 10 === 0) {
                console.log(`  📊 已创建 ${totalCreated} 条项目成绩记录...`)
              }
              
              // 添加小延迟，避免请求过快
              await new Promise(resolve => setTimeout(resolve, 50))
            } catch (error: any) {
              console.warn(`  ⚠️ 创建失败 ${year}-${month}-${day}:`, error.response?.data || error.message)
            }
          }
        }
      }
      
      console.log(`\n✅ 批量创建完成！共创建 ${totalCreated} 条项目成绩记录`)
    }, 300000)

    it('应该生成包含多个项目的复杂数据', async () => {
      // 生成包含5个项目的复杂记录
      for (const year of testYears) {
        for (let month = 1; month <= 3; month++) { // 每个年份生成3个月
          const campus = campuses[0]
          const major = majors[0]
          const className = classes[0]
          const course = courses[0]
          const teacher = teachers[0]
          const projectCount = 5
          
          // 生成30个学生
          const students = Array.from({ length: 30 }, (_, i) => {
            const student: any = {
              key: String(i + 1),
              studentNo: `COMPLEX_${year}_${month}_${String(i + 1).padStart(3, '0')}`,
              studentName: `复杂项目学生${i + 1}`,
            }
            
            // 每个项目3次尝试
            for (let p = 1; p <= projectCount; p++) {
              for (let a = 1; a <= 3; a++) {
                const baseScore = 60 + (i % 40)
                const attemptBonus = a * 5 // 每次尝试+5分
                const projectBonus = p * 2 // 每个项目+2分
                const score = Math.min(100, baseScore + attemptBonus + projectBonus)
                
                student[`p${p}a${a}`] = {
                  score,
                  comment: `项目${p}第${a}次：${score >= 90 ? '优秀' : score >= 80 ? '良好' : score >= 60 ? '及格' : '不及格'}`,
                }
              }
            }
            
            return student
          })

          const projectNames = [
            '基础项目',
            '进阶项目',
            '综合项目',
            '实战项目',
            '毕业项目',
          ]

          const baseDate = dayjs(`${year}-${String(month).padStart(2, '0')}-01`)
          const projectAttemptDates = [
            [baseDate.format('YYYY/M/D'), baseDate.add(3, 'day').format('YYYY/M/D'), baseDate.add(6, 'day').format('YYYY/M/D')],
            [baseDate.add(10, 'day').format('YYYY/M/D'), baseDate.add(13, 'day').format('YYYY/M/D'), baseDate.add(16, 'day').format('YYYY/M/D')],
            [baseDate.add(20, 'day').format('YYYY/M/D'), baseDate.add(23, 'day').format('YYYY/M/D'), baseDate.add(26, 'day').format('YYYY/M/D')],
            [baseDate.add(30, 'day').format('YYYY/M/D'), baseDate.add(33, 'day').format('YYYY/M/D'), baseDate.add(36, 'day').format('YYYY/M/D')],
            [baseDate.add(40, 'day').format('YYYY/M/D'), baseDate.add(43, 'day').format('YYYY/M/D'), baseDate.add(46, 'day').format('YYYY/M/D')],
          ]

          const raterNames = Array.from({ length: projectCount }, () => [
            '教员1', '教员2', '教员3', '班主任1', '班主任2',
          ])

          const request: CreateProjectGradeRegisterRequest = {
            campusName: campus,
            majorName: major,
            className: className,
            courseName: course,
            teacherName: teacher,
            projectCount,
            classSize: 30,
            actualSubmissions: 150, // 30学生 × 5项目
            passCount: 120, // 80%合格率
            projectNames,
            projectAttemptDates,
            raterNames,
            students,
          }

          try {
            const result = await projectGradeRegisterService.create(request)
            if (result.id) {
              createdRecords.push({
                id: result.id,
                campus,
                class: className,
              })
              console.log(`  ✅ 创建复杂项目记录 (${year}-${month}) ID: ${result.id}, 项目数: 5, 学生数: 30`)
            }
          } catch (error: any) {
            console.warn(`  ⚠️ 复杂项目数据创建失败:`, error.response?.data || error.message)
          }
        }
      }
    }, 120000)
  })

  afterAll(() => {
    console.log('\n📊 项目成绩表测试数据统计：')
    console.log(`   - 总创建记录数: ${createdRecords.length}`)
    console.log(`   - 覆盖年份: ${testYears.join(', ')}`)
    console.log(`   - 覆盖校区: ${campuses.join(', ')}`)
    console.log(`\n⚠️  测试数据已写入数据库，不会自动删除`)
  })
})
