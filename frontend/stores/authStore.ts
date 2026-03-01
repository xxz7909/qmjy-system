import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import { authService, type LoginSuccessResponse } from '@/services/auth'

export interface User {
  id: string
  username: string
  name: string
  role: string
  is_superuser?: boolean
  campus?: string | null
  department?: string | null
  position?: string | null
  email?: string | null
}

export interface AuthState {
  // 状态
  // Token 现在存储在 HttpOnly Cookie 中，前端无法访问（防止 XSS 攻击）
  // isAuthenticated 基于 user 是否存在判断
  isAuthenticated: boolean
  user: User | null
  token: string | null  // 保留字段但不再使用，仅为兼容性
  loading: boolean
  permissions: string[]  // 用户权限列表
  roles: string[]  // 用户角色列表
  permissionsLoaded: boolean  // 权限是否已加载
  accessibleCampuses: string[]  // 用户可访问的校区列表
  campusRestricted: boolean  // 是否受校区访问限制

  // 操作
  login: (username: string, password: string, remember?: boolean) => Promise<void>
  logout: () => Promise<void>  // 现在是异步函数，会先调用后端清除 Cookie
  setUser: (user: User) => void
  setToken: (token: string | null) => void  // 保留但实际不存储 token
  setLoading: (loading: boolean) => void
  checkAuth: () => boolean
  refreshSession: () => Promise<boolean>
  refreshUserInfo: () => Promise<void>  // 刷新用户信息（不需要重新登录）
  fetchPermissions: () => Promise<void>  // 获取用户权限
  fetchAccessibleCampuses: () => Promise<void>  // 获取用户可访问的校区列表
  hasPermission: (permission: string) => boolean  // 检查单个权限
  hasAnyPermission: (...permissions: string[]) => boolean  // 检查是否有任一权限
}

const mapBackendUser = (payload: LoginSuccessResponse['user']): User => ({
  id: String(payload.user_id),
  username: payload.username,
  name: payload.real_name,
  role: payload.role,
  campus: payload.campus ?? null,
  department: payload.department ?? null,
  position: payload.position ?? null,
  email: payload.email ?? null,
})

export const useAuthStore = create<AuthState>()(
  persist(
    (set, get) => ({
      // 初始状态
      isAuthenticated: false,
      user: null,
      token: null,
      loading: false,
      permissions: [],
      roles: [],
      permissionsLoaded: false,
      accessibleCampuses: [],
      campusRestricted: false,

      // 登录
      login: async (username: string, password: string, _remember = false) => {
        set({ loading: true })

        try {
          const data = await authService.login(username, password)
          const mappedUser = mapBackendUser(data.user)

          // Token 已通过后端设置在 HttpOnly Cookie 中
          // 前端只保存用户信息，基于 user 存在判断 isAuthenticated
          set({
            isAuthenticated: true,
            user: mappedUser,
            token: null,  // 不再存储 token，它在 HttpOnly Cookie 中
            loading: false,
          })

          // 登录成功后立即获取权限和可访问校区（不阻塞登录流程）
          Promise.all([
            get().fetchPermissions().catch(err => console.error('获取权限失败:', err)),
            get().fetchAccessibleCampuses().catch(err => console.error('获取可访问校区失败:', err))
          ]).catch(() => {
            // 忽略错误，不影响登录
          })
        } catch (error: any) {
          const errorMessage =
            error?.response?.data?.detail || error?.message || '登录失败，请稍后重试'
          set({
            loading: false,
            isAuthenticated: false,
            user: null,
            token: null,
            permissions: [],
            roles: [],
            permissionsLoaded: false,
            accessibleCampuses: [],
            campusRestricted: false,
          })
          throw new Error(errorMessage)
        }
      },

      // 登出：先清除本地状态，再调用后端清除 Cookie
      logout: async () => {
        // 立即清除本地状态，防止在等待后端响应期间出现自动登录
        set({
          isAuthenticated: false,
          user: null,
          token: null,
          loading: false,
          permissions: [],
          roles: [],
          accessibleCampuses: [],
          campusRestricted: false,
          permissionsLoaded: false,
        })
        
        // 然后调用后端清除 Cookie（设置超时防止后端无响应时阻塞）
        try {
          await Promise.race([
            authService.logout(),
            new Promise((_, reject) => setTimeout(() => reject(new Error('timeout')), 3000))
          ])
        } catch {
          // 忽略错误（可能是超时或后端无响应），本地状态已清除
          console.warn('[认证] 后端登出调用失败或超时，本地状态已清除')
        }
      },

      // 设置用户信息
      setUser: (user: User) => {
        set({ user })
      },

      // 设置Token（保留兼容性，但不再实际使用）
      setToken: (_token: string | null) => {
        // Token 现在在 HttpOnly Cookie 中，前端不存储
        // 仅更新 isAuthenticated 状态
        set({ isAuthenticated: !!_token })
      },

      // 设置加载状态
      setLoading: (loading: boolean) => {
        set({ loading })
      },

      // 检查认证状态（现在基于 user 判断，因为 token 在 HttpOnly Cookie 中）
      checkAuth: () => {
        const { user } = get()
        const isAuth = !!user
        set({ isAuthenticated: isAuth })
        return isAuth
      },

      refreshSession: async () => {
        const { user } = get()
        
        // 如果没有用户信息，说明用户已登出，不尝试刷新
        if (!user) {
          set({
            isAuthenticated: false,
            user: null,
            token: null,
            loading: false,
            permissions: [],
            roles: [],
            permissionsLoaded: false,
            accessibleCampuses: [],
            campusRestricted: false,
          })
          return false
        }
        
        // 如果有用户信息，尝试刷新 session
        // Token 在 HttpOnly Cookie 中自动携带
        set({ loading: true })
        try {
          const data = await authService.refresh()
          if (!data?.access_token) {
            throw new Error('refresh failed')
          }
          // Token 已通过后端设置在 HttpOnly Cookie 中
          set({ isAuthenticated: true })
          if (!user) {
            const me = await authService.getMe()
            set({ user: mapBackendUser(me) })
          }
          // 刷新会话时也获取最新权限和可访问校区
          await get().fetchPermissions()
          await get().fetchAccessibleCampuses()
          set({ loading: false })
          return true
        } catch {
          set({
            isAuthenticated: false,
            user: null,
            token: null,
            loading: false,
            permissions: [],
            roles: [],
            permissionsLoaded: false,
            accessibleCampuses: [],
            campusRestricted: false,
          })
          return false
        }
      },

      // 刷新用户信息（从后端获取最新的用户数据，包括 department/position/campus）
      refreshUserInfo: async () => {
        try {
          const me = await authService.getMe()
          const mappedUser = mapBackendUser(me)
          set({ user: mappedUser })
          console.log('[authStore] 用户信息已刷新:', mappedUser)
          // 刷新权限和可访问校区
          await get().fetchPermissions()
          await get().fetchAccessibleCampuses()
        } catch (error) {
          console.error('[authStore] 刷新用户信息失败:', error)
          throw error
        }
      },

      // 获取用户权限
      fetchPermissions: async () => {
        try {
          const data = await authService.getMyPermissions()
          set({
            permissions: data.permissions || [],
            // 将角色对象数组转换为角色代码数组
            roles: (data.roles || []).map(r => r.code),
            permissionsLoaded: true,
          })
        } catch (error) {
          console.error('获取权限失败:', error)
          set({
            permissions: [],
            roles: [],
            permissionsLoaded: true,  // 标记为已加载，即使失败
          })
        }
      },

      // 获取用户可访问的校区列表
      fetchAccessibleCampuses: async () => {
        try {
          const data = await authService.getMyAccessibleCampuses()
          set({
            accessibleCampuses: data.campuses || [],
            campusRestricted: data.restricted || false,
          })
          console.log('[authStore] 可访问校区已加载:', {
            campuses: data.campuses,
            restricted: data.restricted,
          })
        } catch (error) {
          console.error('获取可访问校区失败:', error)
          // 失败时允许访问所有校区（安全降级）
          set({
            accessibleCampuses: [],
            campusRestricted: false,
          })
        }
      },

      // 检查单个权限
      hasPermission: (permission: string): boolean => {
        const { permissions, user } = get()
        
        // 超级管理员拥有所有权限
        if (user?.role === 'admin') {
          return true
        }
        
        // 检查通配符权限 *
        if (permissions.includes('*')) {
          return true
        }
        
        // 完全匹配
        if (permissions.includes(permission)) {
          return true
        }
        
        // 通配符匹配，如：academic.* 可以匹配 academic.enterprise_culture.view
        const parts = permission.split('.')
        for (let i = 0; i < parts.length; i++) {
          const wildcard = parts.slice(0, i + 1).join('.') + '.*'
          if (permissions.includes(wildcard)) {
            return true
          }
        }
        
        return false
      },

      // 检查是否有任一权限
      hasAnyPermission: (...requiredPermissions: string[]): boolean => {
        const { hasPermission } = get()
        return requiredPermissions.some(perm => hasPermission(perm))
      },
    }),
    {
      name: 'auth-storage',
      partialize: (state) => ({
        user: state.user,
      }),
    },
  ),
)
