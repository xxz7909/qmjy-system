import React from 'react'
import { createBrowserRouter, RouterProvider } from 'react-router-dom'
import { generateRoutes } from '@/config/router'

// 使用配置驱动的路由生成器，避免手写两套路由造成漂移
const router = createBrowserRouter(generateRoutes())

const AppRouter: React.FC = () => <RouterProvider router={router} />

export default AppRouter
