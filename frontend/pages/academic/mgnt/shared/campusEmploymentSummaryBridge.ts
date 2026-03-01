// Bridge adapter: read class-level employment summary data and aggregate by campus

type ClassEmploymentSummaryStorage = {
  campus?: string
  classCode?: string
  archiveCount?: number
  needEmploymentCount?: number
  targetEmploymentCount?: number
  actualEmploymentCount?: number
  targetEmploymentRate?: number
  actualEmploymentRate?: number
  targetAverageSalary?: number
  actualAverageSalary?: number
  salaryOverTenThousand?: number
  createdAt?: string
  updatedAt?: string
}

export type CampusEmploymentAggregate = {
  campus: string
  classCount: number
  targetAvgSalary: number | null
  actualAvgSalary: number | null
  attainmentRate: number | null
  archiveCount: number
  targetEmploymentCount: number
  actualEmploymentCount: number
  employmentRate: number | null
  salaryOverTenThousand: number
}

const STORAGE_KEY = 'class_employment_summary_data'

const normalizeCampus = (name?: string) => (name || '').replace(/校区$/, '').trim()
const normalizeClassCode = (code?: string) => (code || '').trim()

const parseNumber = (value: unknown) => {
  const num = typeof value === 'number' ? value : Number(value)
  return Number.isFinite(num) ? num : 0
}

const getTimestamp = (row: ClassEmploymentSummaryStorage) => {
  const source = row.updatedAt || row.createdAt
  if (!source) return 0
  const time = new Date(source).getTime()
  return Number.isFinite(time) ? time : 0
}

const readRawRows = (): ClassEmploymentSummaryStorage[] => {
  if (typeof window === 'undefined') {
    return []
  }
  try {
    const saved = window.localStorage?.getItem(STORAGE_KEY)
    if (!saved) return []
    const parsed = JSON.parse(saved)
    return Array.isArray(parsed) ? parsed : []
  } catch (error) {
    console.warn('[EmploymentSummaryBridge] 解析本地就业汇总数据失败:', error)
    return []
  }
}

const dedupeLatestRows = (
  rows: ClassEmploymentSummaryStorage[],
): ClassEmploymentSummaryStorage[] => {
  const map = new Map<string, ClassEmploymentSummaryStorage>()
  rows.forEach((row) => {
    const campus = normalizeCampus(row.campus)
    const classCode = normalizeClassCode(row.classCode)
    if (!campus || !classCode) return
    const key = `${campus}::${classCode}`
    const prev = map.get(key)
    if (!prev || getTimestamp(row) >= getTimestamp(prev)) {
      map.set(key, row)
    }
  })
  return Array.from(map.values())
}

export const readCampusEmploymentSummaryAggregates = (): Record<
  string,
  CampusEmploymentAggregate
> => {
  const rawRows = readRawRows()
  if (!rawRows.length) {
    return {}
  }

  const rows = dedupeLatestRows(rawRows)
  type Accumulator = {
    campus: string
    classCount: number
    archiveCount: number
    targetEmploymentCount: number
    actualEmploymentCount: number
    salaryOverTenThousand: number
    targetSalarySum: number
    targetSalaryCount: number
    actualSalarySum: number
    actualSalaryCount: number
  }

  const accumulators: Record<string, Accumulator> = {}

  rows.forEach((row) => {
    const campus = normalizeCampus(row.campus)
    if (!campus) return

    if (!accumulators[campus]) {
      accumulators[campus] = {
        campus,
        classCount: 0,
        archiveCount: 0,
        targetEmploymentCount: 0,
        actualEmploymentCount: 0,
        salaryOverTenThousand: 0,
        targetSalarySum: 0,
        targetSalaryCount: 0,
        actualSalarySum: 0,
        actualSalaryCount: 0,
      }
    }

    const acc = accumulators[campus]
    acc.classCount += 1
    acc.archiveCount += parseNumber(row.archiveCount)
    acc.targetEmploymentCount += parseNumber(row.targetEmploymentCount)
    acc.actualEmploymentCount += parseNumber(row.actualEmploymentCount)
    acc.salaryOverTenThousand += parseNumber(row.salaryOverTenThousand)

    const targetSalary = parseNumber(row.targetAverageSalary)
    if (targetSalary > 0) {
      acc.targetSalarySum += targetSalary
      acc.targetSalaryCount += 1
    }

    const actualSalary = parseNumber(row.actualAverageSalary)
    if (actualSalary > 0) {
      acc.actualSalarySum += actualSalary
      acc.actualSalaryCount += 1
    }
  })

  return Object.entries(accumulators).reduce<Record<string, CampusEmploymentAggregate>>(
    (result, [campus, acc]) => {
      const targetAvg = acc.targetSalaryCount ? acc.targetSalarySum / acc.targetSalaryCount : null
      const actualAvg = acc.actualSalaryCount ? acc.actualSalarySum / acc.actualSalaryCount : null
      const attainmentRate = targetAvg && actualAvg ? (actualAvg / targetAvg) * 100 : null
      const employmentRate =
        acc.archiveCount > 0 ? (acc.actualEmploymentCount / acc.archiveCount) * 100 : null

      result[campus] = {
        campus,
        classCount: acc.classCount,
        targetAvgSalary: targetAvg,
        actualAvgSalary: actualAvg,
        attainmentRate,
        archiveCount: acc.archiveCount,
        targetEmploymentCount: acc.targetEmploymentCount,
        actualEmploymentCount: acc.actualEmploymentCount,
        employmentRate,
        salaryOverTenThousand: acc.salaryOverTenThousand,
      }

      return result
    },
    {},
  )
}
