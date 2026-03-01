import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import { fetchCampuses } from '@/services/configMaster'
import { sortCampuses } from '@/utils/campusSort'

export interface Campus {
  id: string
  name: string
  code?: string
  website: string
  mobileWebsite: string
  status?: 'active' | 'inactive' | 'maintenance'
  color: string
}

export interface CampusState {
  // 状态
  currentCampus: string | null
  campuses: Campus[]

  // 操作
  setCampus: (campus: string) => void
  getCurrentCampus: () => Campus | null
  getCampusByName: (name: string) => Campus | null
  getAllCampuses: () => Campus[]
  getFilteredCampuses: (accessibleCampuses?: string[]) => Campus[]  // 新增：根据权限过滤校区
  addCampus: (campus: Omit<Campus, 'id'> & { id?: string }) => void
  updateCampus: (id: string, campus: Partial<Campus>) => void
  removeCampus: (id: string) => void
  loadCampusesFromConfig: () => Promise<void>
}

// 校区数据
const CAMPUSES: Campus[] = [
  {
    id: '1',
    name: '盛邦校区',
    website: 'http://tsingmei.net',
    mobileWebsite: 'http://wap.tsingmei.net/',
    status: 'active',
    color: '#1890ff',
  },
  {
    id: '2',
    name: '冀美校区',
    website: 'http://www.qingmeijy.com',
    mobileWebsite: 'http://wap.qingmeijy.com',
    status: 'active',
    color: '#52c41a',
  },
  {
    id: '3',
    name: '石美校区',
    website: '#',
    mobileWebsite: '#',
    status: 'active',
    color: '#f5222d',
  },
  {
    id: '4',
    name: '晋美校区',
    website: 'http://www.qingmeijy.cn',
    mobileWebsite: 'http://wap.qingmeijy.cn',
    status: 'active',
    color: '#faad14',
  },
  {
    id: '5',
    name: '原美校区',
    website: 'http://www.qingmeiys.com',
    mobileWebsite: 'http://wap.qingmeiys.com',
    status: 'active',
    color: '#722ed1',
  },
  {
    id: '6',
    name: '太美校区',
    website: '#',
    mobileWebsite: '#',
    status: 'active',
    color: '#000000',
  },
  {
    id: '7',
    name: '桂美校区',
    website: 'http://www.tsingmeiit.com',
    mobileWebsite: 'http://wap.tsingmeiit.com',
    status: 'active',
    color: '#1890ff',
  },
  {
    id: '8',
    name: '黔美校区',
    website: '#',
    mobileWebsite: '#',
    status: 'active',
    color: '#eb2f96',
  },
]

export const useCampusStore = create<CampusState>()(
  persist(
    (set, get) => ({
      // 初始状态
      currentCampus: null,
      campuses: CAMPUSES,

      // 设置当前校区
      setCampus: (campus: string) => {
        // 确保校区名称包含"校区"后缀，防止被错误地去除
        // 如果传入的校区名称不包含"校区"，自动添加
        let normalizedCampus = campus
        if (campus && !campus.includes('校区')) {
          // 添加调试日志，追踪谁在设置不完整的校区名称
          console.warn('[campusStore] 检测到不完整的校区名称:', campus)
          console.trace('[campusStore] 调用堆栈:')
          
          // 检查是否是已知的校区简称，如果是则添加"校区"后缀
          const knownPrefixes = ['盛邦', '冀美', '石美', '晋美', '原美', '太美', '桂美', '邕美', '黔美', '测试']
          const matchedPrefix = knownPrefixes.find(prefix => campus.includes(prefix))
          if (matchedPrefix) {
            normalizedCampus = `${campus}校区`
            console.log('[campusStore] 自动修复为:', normalizedCampus)
          }
        }
        set({ currentCampus: normalizedCampus })
      },

      // 获取当前校区信息
      getCurrentCampus: () => {
        const { currentCampus, campuses } = get()
        if (!currentCampus) return null
        return campuses.find((c) => c.name === currentCampus) || null
      },

      // 根据名称获取校区信息
      getCampusByName: (name: string) => {
        const { campuses } = get()
        return campuses.find((c) => c.name === name) || null
      },

      // 获取所有校区
      getAllCampuses: () => {
        const { campuses } = get()
        // 如果持久化数据异常导致 campuses 为空，回退到默认内置校区列表
        if (!campuses || campuses.length === 0) {
          return CAMPUSES
        }
        // 返回排序后的校区列表
        return sortCampuses(campuses)
      },

      // 根据用户可访问校区列表过滤校区
      getFilteredCampuses: (accessibleCampuses?: string[]) => {
        const { campuses } = get()
        const allCampuses = campuses && campuses.length > 0 ? campuses : CAMPUSES

        // 如果没有提供可访问校区列表，或列表为空，返回所有校区
        if (!accessibleCampuses || accessibleCampuses.length === 0) {
          return sortCampuses(allCampuses)
        }

        // 过滤出用户可访问的校区并排序
        return sortCampuses(
          allCampuses.filter(campus => accessibleCampuses.includes(campus.name))
        )
      },

      // 添加校区
      addCampus: (campus) => {
        const { campuses } = get()
        const newCampus: Campus = {
          id: campus.id || `campus-${Date.now()}`,
          name: campus.name,
          website: campus.website || '#',
          mobileWebsite: campus.mobileWebsite || '#',
          status: campus.status || 'active',
          color: campus.color || '#1890ff',
        }
        set({ campuses: [...campuses, newCampus] })
      },

      // 更新校区
      updateCampus: (id, updatedCampus) => {
        const { campuses } = get()
        set({
          campuses: campuses.map((c) => (c.id === id ? { ...c, ...updatedCampus } : c)),
        })
      },

      // 删除校区
      removeCampus: (id) => {
        const { campuses } = get()
        set({ campuses: campuses.filter((c) => c.id !== id) })
      },

      // 从配置中心加载校区列表
      loadCampusesFromConfig: async () => {
        try {
          const res = await fetchCampuses()
          const palette = ['#1890ff', '#52c41a', '#f5222d', '#faad14', '#722ed1', '#13c2c2']
          const mapped: Campus[] = (res || []).map((c, idx) => {
            // 统一校区名称格式：确保包含"校区"后缀
            let campusName = c.name || c.code || `校区${idx + 1}`
            if (campusName && !campusName.includes('校区')) {
              campusName = `${campusName}校区`
            }
            
            return {
              id: c.code || c.name || `campus-${idx + 1}`,
              code: c.code,
              name: campusName,
              website: '#',
              mobileWebsite: '#',
              status: c.is_active === false ? 'inactive' : 'active',
              color: palette[idx % palette.length],
            }
          })

          if (mapped.length === 0) return

          set((state) => {
            // 优先选择当前校区（如果存在于新列表中）
            // 否则优先选择名称包含"校区"的校区，避免选择简称导致API查询问题
            let nextCampus = state.currentCampus
            
            // 如果当前校区不包含"校区"后缀，尝试添加后再匹配
            if (nextCampus && !nextCampus.includes('校区')) {
              const normalizedCurrent = `${nextCampus}校区`
              if (mapped.some((c) => c.name === normalizedCurrent)) {
                nextCampus = normalizedCurrent
              }
            }
            
            if (!nextCampus || !mapped.some((c) => c.name === nextCampus)) {
              const campusWithSuffix = mapped.find((c) => c.name.includes('校区'))
              nextCampus = campusWithSuffix ? campusWithSuffix.name : mapped[0].name
            }
            
            return {
              campuses: mapped,
              currentCampus: nextCampus,
            }
          })
        } catch (error) {
          console.error('加载配置中心校区失败，已回退默认列表', error)
        }
      },
    }),
    {
      name: 'campus-storage',
      partialize: (state) => ({
        currentCampus: state.currentCampus,
        campuses: state.campuses,
      }),
    },
  ),
)

// 提供统一的校区名称获取，优先配置中心，兜底内置列表
export const getCampusNamesWithFallback = (): string[] => {
  try {
    const { getAllCampuses } = useCampusStore.getState()
    const names = getAllCampuses()
      .map((c) => c.name)
      .filter(Boolean)
    if (names.length) {
      // 使用排序工具对校区名称进行排序
      return Array.from(new Set(names))
    }
  } catch (error) {
    console.error('获取校区名称失败，使用默认列表', error)
  }
  return CAMPUSES.map((c) => c.name)
}
