import React, { useEffect, useState, useMemo, useRef } from 'react'
import { Card, Form, Input, Button, Checkbox, Typography, Spin, message } from 'antd'
import {
  UserOutlined,
  LockOutlined,
  EyeTwoTone,
  EyeInvisibleOutlined,
  SafetyCertificateOutlined,
} from '@ant-design/icons'
import { useAuthStore } from '@/stores/authStore'
import { useNavigate, useLocation } from 'react-router-dom'
import Captcha, { type CaptchaRef } from '@/components/common/Captcha'
import SliderCaptcha, { type SliderCaptchaRef } from '@/components/common/SliderCaptcha'
import { useIsMobile } from '@/hooks/useIsMobile'
import './Login.css'

// 是否启用验证码（通过构建时常量控制）
// __ENABLE_CAPTCHA__ 由 vite.config.ts 的 define 注入为布尔值
const ENABLE_CAPTCHA = __ENABLE_CAPTCHA__

// 生产模式判断 - 生产模式下使用滑块验证码防止爬虫
const IS_PRODUCTION = import.meta.env.PROD

const { Title, Text } = Typography

// 背景图片列表
const backgrounds = [
  'https://images.unsplash.com/photo-1523050854058-8df90110c9f1?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80',
  'https://images.unsplash.com/photo-1503676260728-1c00da094a0b?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80',
  'https://images.unsplash.com/photo-1522202176988-66273c2fd55f?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80',
]

const Login: React.FC = () => {
  const [form] = Form.useForm()
  const [backgroundIndex, setBackgroundIndex] = useState(0)
  const captchaRef = useRef<CaptchaRef>(null)
  const sliderCaptchaRef = useRef<SliderCaptchaRef>(null)
  const [sliderVerified, setSliderVerified] = useState(false)
  const isMobile = useIsMobile()

  const login = useAuthStore((state) => state.login)
  const loading = useAuthStore((state) => state.loading)
  const isAuthenticated = useAuthStore((state) => state.isAuthenticated)
  const refreshSession = useAuthStore((state) => state.refreshSession)
  const navigate = useNavigate()
  const location = useLocation()

  // 检查是否已登录，如果已登录则自动跳转
  // 根据设备类型自动跳转到对应版本
  useEffect(() => {
    let active = true

    if (isAuthenticated) {
      refreshSession().then((success) => {
        if (active && success) {
          const state = location.state as { from?: Location } | null
          const fromState = state?.from
          const storedRedirect = sessionStorage.getItem('auth.redirect')
          const redirectPath = fromState
            ? `${fromState.pathname}${fromState.search}${fromState.hash}`
            : storedRedirect

          if (redirectPath) {
            sessionStorage.removeItem('auth.redirect')
          }
          // 根据设备类型决定默认跳转路径
          const defaultPath = isMobile ? '/m' : '/'
          navigate(redirectPath || defaultPath, { replace: true })
        }
      })
    }

    return () => {
      active = false
    }
  }, [isAuthenticated, refreshSession, navigate, location.state, isMobile])

  // 每隔 10 秒切换一次背景
  useEffect(() => {
    if (backgrounds.length <= 1) return

    const timer = setInterval(() => {
      setBackgroundIndex((prev) => (prev + 1) % backgrounds.length)
    }, 10000)

    return () => clearInterval(timer)
  }, [])

  // ✅ 用 useMemo 避免每次 render 都新建 style 对象
  const containerStyle = useMemo<React.CSSProperties>(
    () => ({
      backgroundImage: isMobile
        ? 'none'
        : `linear-gradient(rgba(0, 0, 0, 0.4), rgba(0, 0, 0, 0.4)), url(${backgrounds[backgroundIndex]})`,
      backgroundColor: isMobile ? '#f0f2f5' : undefined,
    }),
    [backgroundIndex, isMobile],
  )

  const handleLogin = async (values: {
    username: string
    password: string
    captcha?: string
    remember?: boolean
  }) => {
    try {
      // 生产模式下验证滑块验证码
      if (IS_PRODUCTION && !sliderVerified) {
        message.error('请先完成滑块验证')
        return
      }

      // 验证码校验（如果启用）
      if (ENABLE_CAPTCHA) {
        if (!values.captcha) {
          message.error('请输入验证码')
          return
        }
        if (!captchaRef.current?.validate(values.captcha)) {
          message.error('验证码错误，请重新输入')
          captchaRef.current?.refresh()
          form.setFieldValue('captcha', '')
          return
        }
      }

      await login(values.username, values.password, values.remember)
      message.success('登录成功')

      // Login success: return to previous URL when available.
      const state = location.state as { from?: Location } | null
      const fromState = state?.from
      const storedRedirect = sessionStorage.getItem('auth.redirect')
      const redirectPath = fromState
        ? `${fromState.pathname}${fromState.search}${fromState.hash}`
        : storedRedirect

      if (redirectPath) {
        sessionStorage.removeItem('auth.redirect')
      }

      navigate(redirectPath || (isMobile ? '/m' : '/'), { replace: true })
    } catch (err: any) {
      message.error(err?.message || '登录失败，请稍后重试')
      // 登录失败时刷新验证码
      if (ENABLE_CAPTCHA) {
        captchaRef.current?.refresh()
        form.setFieldValue('captcha', '')
      }
      // 登录失败时重置滑块验证
      if (IS_PRODUCTION) {
        sliderCaptchaRef.current?.reset()
        setSliderVerified(false)
      }
    }
  }

  const handleForgotPassword = () => {
    message.info('请联系管理员重置密码')
  }

  // 表单内容（桌面端和移动端共用）
  const renderForm = () => (
    <Form
      form={form}
      name="login"
      className="login-form"
      onFinish={handleLogin}
      autoComplete="off"
      size="large"
      initialValues={{ remember: true }}
    >
      <Form.Item
        name="username"
        rules={[
          { required: true, message: '请输入用户名' },
          { min: 3, message: '用户名至少3个字符' },
        ]}
      >
        <Input prefix={<UserOutlined />} placeholder="用户名" />
      </Form.Item>

      <Form.Item
        name="password"
        rules={[
          { required: true, message: '请输入密码' },
          { min: 5, message: '密码至少5个字符' },
        ]}
      >
        <Input.Password
          prefix={<LockOutlined />}
          placeholder="密码"
          iconRender={(visible) => (visible ? <EyeTwoTone /> : <EyeInvisibleOutlined />)}
        />
      </Form.Item>

      {/* 验证码输入框 - 仅在启用验证码时显示 */}
      {ENABLE_CAPTCHA && (
        <Form.Item name="captcha" rules={[{ required: true, message: '请输入验证码' }]}>
          <div className="login-captcha-row">
            <Input prefix={<SafetyCertificateOutlined />} placeholder="验证码" maxLength={4} />
            <Captcha ref={captchaRef} width={120} height={40} length={4} />
          </div>
        </Form.Item>
      )}

      {/* 滑块验证码 - 仅在生产模式下显示 */}
      {IS_PRODUCTION && (
        <Form.Item>
          <SliderCaptcha
            ref={sliderCaptchaRef}
            width={isMobile ? 280 : 318}
            onSuccess={() => setSliderVerified(true)}
            onFail={() => setSliderVerified(false)}
          />
        </Form.Item>
      )}

      <Form.Item>
        <div className="login-remember-row">
          <Form.Item name="remember" valuePropName="checked" style={{ margin: 0 }}>
            <Checkbox>记住密码</Checkbox>
          </Form.Item>
          <Button type="link" onClick={handleForgotPassword} style={{ padding: 0 }}>
            忘记密码？
          </Button>
        </div>
      </Form.Item>

      <Form.Item>
        <Button
          type="primary"
          htmlType="submit"
          loading={loading}
          disabled={loading}
          className="login-submit-btn"
        >
          {loading ? <Spin size="small" /> : '登录'}
        </Button>
      </Form.Item>
    </Form>
  )

  return (
    <div className="login-container" style={containerStyle}>
      <Card className="login-card">
        {/* 移动端专属头部（仅在 ≤480px 时通过 CSS 显示） */}
        <div className="login-mobile-header">
          <i className="fas fa-graduation-cap login-logo-icon" />
          <Title level={2} className="login-title">
            清美教育
          </Title>
          <Text className="login-subtitle">教育管理系统</Text>
        </div>

        {/* 桌面端 Logo 区域（移动端通过 CSS 隐藏） */}
        <div className="login-logo-area">
          <div className="login-logo-row">
            <i className="fas fa-graduation-cap login-logo-icon" />
            <Title level={2} className="login-title">
              清美教育
            </Title>
          </div>
          <Text type="secondary" className="login-subtitle">
            教育管理系统
          </Text>
        </div>

        {/* 移动端表单包裹区域 */}
        {isMobile ? <div className="login-mobile-form-area">{renderForm()}</div> : renderForm()}
      </Card>
    </div>
  )
}

export default Login
