// [通用模块] API 基础服务 - 公共模块，供所有模块使用
import axios, { type AxiosInstance, type AxiosRequestConfig, type AxiosResponse } from 'axios'
import { message } from 'antd'
import { useAuthStore } from '../stores/authStore'
import { useCampusStore } from '@/stores/campusStore'

// API响应接口
export interface ApiResponse<T = any> {
  success: boolean
  data: T
  message?: string
  total?: number
  code?: number
}

// 创建axios实例
// 优先使用环境变量，开发模式自动检测，生产环境使用相对路径
const getDefaultApiBaseUrl = () => {
  // 1. 优先使用环境变量（生产构建时会被替换）
  if (import.meta.env.VITE_API_BASE_URL) {
    return import.meta.env.VITE_API_BASE_URL
  }
  
  // 2. 开发模式下的自动检测
  if (typeof window !== 'undefined' && import.meta.env.DEV) {
    const hostname = window.location.hostname
    if (hostname === 'localhost' || hostname === '127.0.0.1') {
      return 'http://localhost:8000/api/v1'
    }
  }
  
  // 3. 生产环境：使用相对路径，由 nginx 反代到后端
  return '/api/v1'
}

const API_BASE_URL = getDefaultApiBaseUrl()
const refreshClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  withCredentials: true,
  headers: {
    'Content-Type': 'application/json',
  },
})

const createApiInstance = (): AxiosInstance => {
  const instance = axios.create({
    baseURL: API_BASE_URL, // 默认指向后端 API，可通过 VITE_API_BASE_URL 覆盖
    timeout: 10000,
    withCredentials: true,
    headers: {
      'Content-Type': 'application/json',
    },
  })

  let isRefreshing = false
  let pendingRequests: Array<(token: string | null) => void> = []

  const resolvePending = (token: string | null) => {
    pendingRequests.forEach((callback) => callback(token))
    pendingRequests = []
  }

  const storeRedirectPath = () => {
    if (typeof window === 'undefined') return
    const redirectPath = `${window.location.pathname}${window.location.search}${window.location.hash}`
    if (!redirectPath.startsWith('/login')) {
      sessionStorage.setItem('auth.redirect', redirectPath)
    }
  }

  const refreshAccessToken = async (): Promise<string | null> => {
    const response = await refreshClient.post('/auth/refresh', {})
    const data = response.data as {
      access_token?: string
    }
    if (!data?.access_token) return null
    useAuthStore.getState().setToken(data.access_token)
    return data.access_token
  }

  // 请求拦截器
  instance.interceptors.request.use(
    (config) => {
      // Token 现在通过 HttpOnly Cookie 自动携带（withCredentials: true）
      // 不再需要手动设置 Authorization header，提高安全性（XSS 无法读取 Cookie）

      // 添加校区信息（注意：只有在业务接口明确需要并且不会与 query 参数冲突时才注入）
      // 当前学术模块的 /class-employment-summary 是按 query 参数"校区"过滤的；
      // 如果这里无条件注入 X-Campus，后端若优先按 Header 做数据隔离，会导致"URL 传了 A 校区，但返回 B 校区数据"的问题。
      const requestUrl = String(config.url || '')
      const shouldSkipCampusHeader = requestUrl.includes('/class-employment-summary')

      if (!shouldSkipCampusHeader) {
        const currentCampus = useCampusStore.getState().currentCampus
        if (currentCampus) {
          // Some backend gateways reject headers containing raw Chinese characters, so encode the campus name.
          config.headers['X-Campus'] = btoa(encodeURIComponent(currentCampus))
        }
      }

      // 调试：打印经理分析相关的请求
      if (requestUrl.includes('/campus-manager-analysis')) {
        console.log(`[axios interceptor] 发送请求: ${config.method?.toUpperCase()} ${requestUrl}`)
        console.log(`[axios interceptor] 请求参数:`, config.params)
        console.log(`[axios interceptor] 完整URL:`, config.baseURL + requestUrl)
      }

      // 调试：打印 consultant-plan 相关的请求
      if (requestUrl.includes('/consultant-plan')) {
        console.log(`🚀 [axios interceptor] 发送请求: ${config.method?.toUpperCase()} ${requestUrl}`)
        console.log(`🚀 [axios interceptor] 请求参数 config.params:`, config.params)
        console.log(`🚀 [axios interceptor] 参数类型:`, typeof config.params)
        if (config.params) {
          console.log(`🚀 [axios interceptor] 参数键值:`, Object.entries(config.params))
        }
      }

      return config
    },
    (error) => {
      return Promise.reject(error)
    },
  )

  // 响应拦截器
  instance.interceptors.response.use(
    (response: AxiosResponse<any>) => {
      const { data } = response

      // 如果API返回{success, data}格式，检查success字段
      if (data && typeof data === 'object' && 'success' in data) {
        if (!data.success) {
          message.error(data.message || '请求失败')
          return Promise.reject(new Error(data.message || '请求失败'))
        }
      }

      return response
    },
    (error) => {
      // 处理HTTP错误
      if (error.response) {
        const { status, data } = error.response
        if (status === 401) {
          if (data?.code === 'IMPORT_USER_MISMATCH') {
            return Promise.reject(error)
          }
          const originalConfig = error.config as AxiosRequestConfig & { _retry?: boolean }
          const requestUrl = originalConfig?.url || ''
          const isAuthRequest =
            requestUrl.includes('/auth/login') || requestUrl.includes('/auth/refresh')
          
          // 如果已经在登录页面，不要触发跳转循环
          const isOnLoginPage = typeof window !== 'undefined' && window.location.pathname === '/login'
          
          if (!isAuthRequest && !originalConfig?._retry) {
            if (isRefreshing) {
              return new Promise((resolve, reject) => {
                pendingRequests.push((token) => {
                  if (!token) {
                    reject(error)
                    return
                  }
                  // Token 已通过 Cookie 设置，直接重试请求
                  resolve(instance(originalConfig))
                })
              })
            }
            originalConfig._retry = true
            isRefreshing = true
            return refreshAccessToken()
              .then((newToken) => {
                isRefreshing = false
                resolvePending(newToken)
                if (!newToken) {
                  useAuthStore.getState().logout()
                  if (!isOnLoginPage) {
                    message.error('登录已过期，请重新登录')
                    storeRedirectPath()
                    window.location.href = '/login'
                  }
                  return Promise.reject(error)
                }
                // Token 已通过 Cookie 设置，直接重试请求
                return instance(originalConfig)
              })
              .catch((refreshError) => {
                isRefreshing = false
                resolvePending(null)
                useAuthStore.getState().logout()
                if (!isOnLoginPage) {
                  message.error('登录已过期，请重新登录')
                  storeRedirectPath()
                  window.location.href = '/login'
                }
                return Promise.reject(refreshError)
              })
          }
          
          // 对于 auth 请求（login/refresh）的 401，只清除状态，不跳转
          // 因为这些请求的调用方会处理失败情况
          if (isAuthRequest) {
            // 不显示消息，不跳转，让调用方处理
            return Promise.reject(error)
          }
          
          // 其他 401 情况（已重试但仍失败）
          if (!isOnLoginPage) {
            useAuthStore.getState().logout()
            message.error('登录已过期，请重新登录')
            storeRedirectPath()
            window.location.href = '/login'
          }
          return Promise.reject(error)
        }

        switch (status) {
          case 403:
            message.error('没有权限访问该资源')
            break
          case 404:
            message.error('请求的资源不存在')
            break
          case 500:
            message.error('服务器内部错误')
            break
          default:
            message.error(data?.message || data?.detail || '请求失败')
        }
      } else if (error.request) {
        // 网络错误
        message.error('网络连接失败，请检查网络设置')
      } else {
        // 其他错误
        message.error('请求配置错误')
      }

      return Promise.reject(error)
    },
  )

  return instance
}

// 导出API实例
export const api = createApiInstance()
export const request = api // 别名导出，供移动端页面使用

// 通用API方法
export const apiService = {
  // GET请求
  get: <T = any>(url: string, config?: AxiosRequestConfig): Promise<ApiResponse<T>> => {
    return api.get(url, config).then((response) => response.data)
  },

  // POST请求
  post: <T = any>(
    url: string,
    data?: any,
    config?: AxiosRequestConfig,
  ): Promise<ApiResponse<T>> => {
    return api.post(url, data, config).then((response) => response.data)
  },

  // PUT请求
  put: <T = any>(url: string, data?: any, config?: AxiosRequestConfig): Promise<ApiResponse<T>> => {
    return api.put(url, data, config).then((response) => response.data)
  },

  // DELETE请求
  delete: <T = any>(url: string, config?: AxiosRequestConfig): Promise<ApiResponse<T>> => {
    return api.delete(url, config).then((response) => response.data)
  },

  // PATCH请求
  patch: <T = any>(
    url: string,
    data?: any,
    config?: AxiosRequestConfig,
  ): Promise<ApiResponse<T>> => {
    return api.patch(url, data, config).then((response) => response.data)
  },
}

export default api
