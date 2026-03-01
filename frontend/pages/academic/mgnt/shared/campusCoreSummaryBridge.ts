import { useCampusStore, getCampusNamesWithFallback } from '@/stores/campusStore'

// Bridge adapter: read campus-level core summary data and map to core-summary shape
// Source storage key used by campus-level page
const CAMPUS_STORAGE_KEY = 'campus_core_summary_data'

export type CoreSummaryRecord = {
  id: string
  serialNumber: number
  campus: string
  enrolledStudents: number
  classCount: number
  academicStaffCount: number
  cadreCount: number
  employeeCount: number
  employmentClassCount: number
  graduateCount: number
  employmentRate: number
  employmentSalary: number
  highSalaryCount: number
  wordOfMouthEnrollments: number
  wordOfMouthRevenue: number
  newStudentEnrollments: number
  newStudentAttrition: number
  createdAt?: string
  updatedAt?: string
}

// Normalize campus name (remove "校区" suffix if present)
function normalizeCampus(name: string): string {
  return name.replace(/校区$/, '').trim()
}

// Accept both Chinese-keyed objects (as created by campus-level page)
// and English-keyed objects (in case of future refactors)
type AnyCampusRow = any

function mapRow(row: AnyCampusRow, index: number): CoreSummaryRecord | null {
  if (!row) return null

  // Try Chinese keys first
  const campusCN = row['校区']
  const mappedFromCN = typeof campusCN !== 'undefined' && campusCN !== null

  const campusRaw = mappedFromCN
    ? String(row['校区'] ?? '')
    : String(row.campus ?? row.campusName ?? '')
  if (!campusRaw) return null

  // Normalize campus name to match CAMPUS_LIST
  const campus = normalizeCampus(campusRaw)

  const getNum = (v: any) => (typeof v === 'number' ? v : Number(v || 0)) || 0

  return {
    id: row.id ? String(row.id) : `campus-${index + 1}`,
    serialNumber: index + 1,
    campus,
    enrolledStudents: getNum(
      mappedFromCN ? row['在校生人数'] : (row.enrolledStudents ?? row.studentsCount),
    ),
    classCount: getNum(mappedFromCN ? row['班级数量'] : row.classCount),
    academicStaffCount: getNum(mappedFromCN ? row['学术部人数'] : row.academicStaffCount),
    cadreCount: getNum(mappedFromCN ? row['干部人数'] : (row.cadreCount ?? row.managersCount)),
    employeeCount: getNum(
      mappedFromCN ? row['员工人数'] : (row.employeeCount ?? row.employeesCount),
    ),
    employmentClassCount: getNum(mappedFromCN ? row['就业班级数量'] : row.employmentClassCount),
    graduateCount: getNum(
      mappedFromCN ? row['毕业生人数'] : (row.graduateCount ?? row.graduatesCount),
    ),
    employmentRate: getNum(mappedFromCN ? row['就业率'] : row.employmentRate),
    employmentSalary: getNum(
      mappedFromCN ? row['就业薪资'] : (row.employmentSalary ?? row.maintenanceNewIncome),
    ),
    highSalaryCount: getNum(
      mappedFromCN ? row['薪资过万人数'] : (row.highSalaryCount ?? row.salaryOver10kCount),
    ),
    wordOfMouthEnrollments: getNum(
      mappedFromCN
        ? row['口碑招生人数']
        : (row.wordOfMouthEnrollments ?? row.reputationEnrollmentCount),
    ),
    wordOfMouthRevenue: getNum(
      mappedFromCN
        ? row['口碑招生收入']
        : (row.wordOfMouthRevenue ?? row.reputationEnrollmentIncome),
    ),
    newStudentEnrollments: getNum(
      mappedFromCN ? row['新生入学人数'] : (row.newStudentEnrollments ?? row.newStudentsCount),
    ),
    newStudentAttrition: getNum(
      mappedFromCN ? row['新生流失人数'] : (row.newStudentAttrition ?? row.studentLossCount),
    ),
    createdAt: row.createdAt,
    updatedAt: row.updatedAt,
  }
}

const getCampusNames = (): string[] =>
  getCampusNamesWithFallback()
    .map((name) => normalizeCampus(name) || name)
    .filter(Boolean)

// Read from localStorage and map to core-summary list, ensuring all campuses are present
export function readCampusCoreSummaryAsCoreRecords(): CoreSummaryRecord[] {
  let raw: AnyCampusRow[] = []
  try {
    const saved = localStorage.getItem(CAMPUS_STORAGE_KEY)
    if (saved) raw = JSON.parse(saved)
  } catch (e) {
    console.error('读取校区核心数据失败:', e)
    // ignore and fall back to empty list
  }

  // Build a map from normalized campus name -> row
  const mapped: Record<string, CoreSummaryRecord> = {}
  raw.forEach((r, idx) => {
    const rec = mapRow(r, idx)
    if (rec && rec.campus) {
      // Use normalized campus name as key
      const normalizedKey = normalizeCampus(rec.campus)
      // If multiple rows for same campus, keep the last one
      mapped[normalizedKey] = rec
    }
  })

  // Ensure fixed campuses exist in the returned list (ordered)
  const campusNames = getCampusNames()
  const list: CoreSummaryRecord[] = campusNames.map((name, i) => {
    const normalizedName = normalizeCampus(name)
    const existing = mapped[normalizedName]
    return (
      existing || {
        id: `campus-${i + 1}`,
        serialNumber: i + 1,
        campus: name,
        enrolledStudents: 0,
        classCount: 0,
        academicStaffCount: 0,
        cadreCount: 0,
        employeeCount: 0,
        employmentClassCount: 0,
        graduateCount: 0,
        employmentRate: 0,
        employmentSalary: 0,
        highSalaryCount: 0,
        wordOfMouthEnrollments: 0,
        wordOfMouthRevenue: 0,
        newStudentEnrollments: 0,
        newStudentAttrition: 0,
      }
    )
  })

  return list
}
