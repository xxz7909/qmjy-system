// [通用模块] 校区基础服务 - 公共模块，供所有模块使用
import { apiService, type ApiResponse } from './api'
import { type Campus } from '@/stores/campusStore'

// 校区统计接口
export interface CampusStats {
  totalStudents: number
  totalStaff: number
  totalCourses: number
  totalCampuses: number
  activeCampuses: number
  inactiveCampuses: number
  maintenanceCampuses: number
}

// 校区详情接口
export interface CampusDetail extends Campus {
  description?: string
  address?: string
  phone?: string
  email?: string
  establishedDate?: string
  capacity?: number
  currentStudents?: number
  currentStaff?: number
}

// 校区服务
export const campusService = {
  // 获取所有校区
  getAllCampuses: async (): Promise<ApiResponse<Campus[]>> => {
    return apiService.get<Campus[]>('/campus/list')
  },

  // 获取校区详情
  getCampusDetail: async (id: string): Promise<ApiResponse<CampusDetail>> => {
    return apiService.get<CampusDetail>(`/campus/${id}`)
  },

  // 创建校区
  createCampus: async (campus: Omit<Campus, 'id'>): Promise<ApiResponse<Campus>> => {
    return apiService.post<Campus>('/campus', campus)
  },

  // 更新校区
  updateCampus: async (id: string, campus: Partial<Campus>): Promise<ApiResponse<Campus>> => {
    return apiService.put<Campus>(`/campus/${id}`, campus)
  },

  // 删除校区
  deleteCampus: async (id: string): Promise<ApiResponse<void>> => {
    return apiService.delete<void>(`/campus/${id}`)
  },

  // 获取校区统计
  getCampusStats: async (): Promise<ApiResponse<CampusStats>> => {
    return apiService.get<CampusStats>('/campus/stats')
  },

  // 切换校区状态
  toggleCampusStatus: async (
    id: string,
    status: Campus['status'],
  ): Promise<ApiResponse<Campus>> => {
    return apiService.patch<Campus>(`/campus/${id}/status`, { status })
  },
}

export default campusService
