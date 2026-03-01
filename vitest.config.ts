import { defineConfig } from 'vitest/config'
import react from '@vitejs/plugin-react'
import path from 'path'

export default defineConfig({
  plugins: [react()],
  test: {
    // 使用 jsdom 环境，提供 DOM API（如 document, window 等）
    environment: 'jsdom',
    globals: true,
    setupFiles: ['./frontend/test/setup.ts'],
    // 设置环境变量
    env: {
      VITE_API_BASE_URL: process.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1',
    },
  },
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './frontend'),
    },
  },
  define: {
    // 在测试环境中设置 API 地址
    'import.meta.env.VITE_API_BASE_URL': JSON.stringify(
      process.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1'
    ),
  },
})

