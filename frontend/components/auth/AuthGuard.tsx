import React, { useEffect, useState } from 'react'
import { Navigate, useLocation } from 'react-router-dom'
import { Spin } from 'antd'
import { useAuthStore } from '@/stores/authStore'

interface AuthGuardProps {
  children: React.ReactNode
}

const AuthGuard: React.FC<AuthGuardProps> = ({ children }) => {
  const { isAuthenticated, refreshSession, loading } = useAuthStore()
  const location = useLocation()
  const [checked, setChecked] = useState(false)

  useEffect(() => {
    let active = true
    refreshSession().finally(() => {
      if (active) {
        setChecked(true)
      }
    })
    return () => {
      active = false
    }
  }, [refreshSession])

  // 如果正在加载，显示加载动画
  if (!checked || loading) {
    return (
      <div
        style={{
          display: 'flex',
          justifyContent: 'center',
          alignItems: 'center',
          height: '100vh',
          flexDirection: 'column',
        }}
      >
        <Spin size="large" />
        <div style={{ marginTop: 16, color: '#666' }}>正在验证身份...</div>
      </div>
    )
  }

  // 如果未认证，重定向到登录页
  if (!isAuthenticated) {
    const redirectPath = `${location.pathname}${location.search}${location.hash}`
    if (!redirectPath.startsWith('/login')) {
      sessionStorage.setItem('auth.redirect', redirectPath)
    }
    return <Navigate to="/login" state={{ from: location }} replace />
  }

  // 如果已认证，渲染子组件
  return <>{children}</>
}

export default AuthGuard
