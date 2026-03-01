import type { CampusEmploymentGoalsResultsRecord } from '@/types/campus-employment-goals-results'

const STORAGE_KEY = 'campus_employment_goals_results_store'
const UPDATE_EVENT = 'campusEmploymentGoalsResultsUpdated'

type StoreSchema = Record<
  string,
  {
    campus: string
    records: CampusEmploymentGoalsResultsRecord[]
    updatedAt: string
  }
>

const normalizeCampus = (name?: string | null) => (name || '').replace(/校区$/, '').trim()

const readStore = (): StoreSchema => {
  if (typeof window === 'undefined') return {}
  try {
    const saved = localStorage.getItem(STORAGE_KEY)
    if (!saved) return {}
    const parsed = JSON.parse(saved)
    return parsed && typeof parsed === 'object' ? parsed : {}
  } catch (error) {
    console.warn('[campusEmploymentGoalsResultsBridge] 读取存储失败:', error)
    return {}
  }
}

const writeStore = (store: StoreSchema) => {
  if (typeof window === 'undefined') return
  localStorage.setItem(STORAGE_KEY, JSON.stringify(store))
  window.dispatchEvent(new CustomEvent(UPDATE_EVENT))
}

export const saveCampusEmploymentGoalsResults = (
  campus: string,
  records: CampusEmploymentGoalsResultsRecord[],
) => {
  if (!campus) return
  const store = readStore()
  const normalizedCampus = normalizeCampus(campus)
  store[normalizedCampus] = {
    campus: normalizedCampus,
    records,
    updatedAt: new Date().toISOString(),
  }
  writeStore(store)
}

export const clearCampusEmploymentGoalsResults = (campus: string) => {
  if (!campus) return
  const store = readStore()
  const normalizedCampus = normalizeCampus(campus)
  if (store[normalizedCampus]) {
    delete store[normalizedCampus]
    writeStore(store)
  }
}

export type CampusEmploymentGoalsAggregate = {
  campus: string
  classCount: number
  archiveCount: number
  targetEmploymentCount: number
  actualEmploymentCount: number
  targetAvgSalary: number | null
  actualAvgSalary: number | null
  attainmentRate: number | null
  employmentRate: number | null
  salaryOver10kCount: number
}

export const readCampusEmploymentGoalsAggregates = (): Record<
  string,
  CampusEmploymentGoalsAggregate
> => {
  const store = readStore()
  const result: Record<string, CampusEmploymentGoalsAggregate> = {}
  Object.values(store).forEach(({ campus, records }) => {
    if (!records || records.length === 0) return

    let classCount = 0
    let archiveCount = 0
    let targetEmploymentCount = 0
    let actualEmploymentCount = 0
    let salaryOverTenThousand = 0
    let targetSalarySum = 0
    let targetSalaryCount = 0
    let actualSalarySum = 0
    let actualSalaryCount = 0
    let attainmentRateSum = 0
    let attainmentRateCount = 0
    let employmentRateSum = 0
    let employmentRateCount = 0

    records.forEach((item) => {
      if (item.className) {
        classCount += 1
      }
      archiveCount += item.employmentRate.fileCount || 0
      targetEmploymentCount += item.employmentRate.targetEmploymentCount || 0
      actualEmploymentCount += item.employmentRate.actualEmploymentCount || 0
      salaryOverTenThousand += item.salaryOverTenThousand || 0

      const targetSalary = item.salaryAttainment.targetAverageSalary || 0
      if (targetSalary > 0) {
        targetSalarySum += targetSalary
        targetSalaryCount += 1
      }

      const actualSalary = item.salaryAttainment.actualAverageSalary || 0
      if (actualSalary > 0) {
        actualSalarySum += actualSalary
        actualSalaryCount += 1
      }

      const attainmentRate = item.salaryAttainment.attainmentRate || 0
      if (attainmentRate > 0) {
        attainmentRateSum += attainmentRate
        attainmentRateCount += 1
      }

      const employmentRate = item.employmentRate.employmentRate || 0
      if (employmentRate > 0) {
        employmentRateSum += employmentRate
        employmentRateCount += 1
      }
    })

    result[campus] = {
      campus,
      classCount,
      archiveCount,
      targetEmploymentCount,
      actualEmploymentCount,
      targetAvgSalary: targetSalaryCount ? targetSalarySum / targetSalaryCount : null,
      actualAvgSalary: actualSalaryCount ? actualSalarySum / actualSalaryCount : null,
      attainmentRate: attainmentRateCount ? attainmentRateSum / attainmentRateCount : null,
      employmentRate: employmentRateCount ? employmentRateSum / employmentRateCount : null,
      salaryOver10kCount: salaryOverTenThousand,
    }
  })

  return result
}

export const CAMPUS_EMPLOYMENT_GOALS_STORAGE_KEY = STORAGE_KEY
export const CAMPUS_EMPLOYMENT_GOALS_EVENT = UPDATE_EVENT
