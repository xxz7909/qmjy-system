import { defineConfig, loadEnv } from 'vite'
import react from '@vitejs/plugin-react'
import path from 'path'

// https://vite.dev/config/
export default defineConfig(({ mode }) => {
  // 加载环境变量
  const env = loadEnv(mode, process.cwd(), '')
  
  console.log('Building with mode:', mode)
  console.log('VITE_ENABLE_CAPTCHA:', env.VITE_ENABLE_CAPTCHA)
  
  // 计算布尔值用于 define
  const enableCaptcha = env.VITE_ENABLE_CAPTCHA === 'true'
  const enableReactScan = env.VITE_ENABLE_REACT_SCAN === 'true'
  const enableStats = env.VITE_ENABLE_STATS === 'true'
  
  console.log('enableCaptcha (boolean):', enableCaptcha)
  
  return {
  plugins: [react()],
  // 显式定义环境变量替换 - 直接替换为布尔值
  define: {
    '__ENABLE_CAPTCHA__': enableCaptcha,
    '__ENABLE_REACT_SCAN__': enableReactScan,
    '__ENABLE_STATS__': enableStats,
  },
  root: './', // 设置项目根目录
  resolve: {
    // 使用数组形式，确保更具体的别名优先匹配，避免被通用的 '@' 抢先解析
    alias: [
      { find: '@/pages/A-teaching-quality/A-campus', replacement: path.resolve(__dirname, './frontend/pages/teaching-quality/campus') },
      { find: '@/pages/A-teaching-quality', replacement: path.resolve(__dirname, './frontend/pages/teaching-quality') },
      { find: '@', replacement: path.resolve(__dirname, './frontend') },
    ],
  },
  optimizeDeps: {
    include: ['@ant-design/fast-color'],
    exclude: [],
  },
  build: {
    outDir: 'dist',
    rollupOptions: {
      input: {
        main: path.resolve(__dirname, 'index.html')
      }
    }
  },
  server: {
    host: '0.0.0.0', // 允许外部访问
    port: 5173, // 指定端口
    proxy: {
      '/api/v1': {
        // 优先使用环境变量，否则默认使用 localhost（前后端同机运行）
        target: process.env.VITE_PROXY_TARGET || 
                process.env.VITE_API_BASE_URL?.replace('/api/v1', '') || 
                'http://localhost:8000',
        changeOrigin: true,
        secure: false, // 如果是https，设置为false
        // 不需要 rewrite，因为路径已经是 /api/v1
        // rewrite: path => path.replace(/^\/api\/v1/, '/api/v1'),
        configure: (proxy, _options) => {
          proxy.on('error', (err, req, res) => {
            console.error('❌ 代理错误:', err.message);
            console.error('   请求 URL:', req.url);
            if (err.code === 'ECONNREFUSED' || err.code === 'ECONNRESET') {
              console.error('   提示: 后端服务可能未运行，请启动后端服务:');
              console.error('   cd backend && python main.py --mode dev');
            }
            if (!res.headersSent) {
              res.writeHead(502, {
                'Content-Type': 'application/json',
              });
              res.end(JSON.stringify({
                success: false,
                message: '无法连接到后端服务，请确保后端服务正在运行',
                error: 'Backend service unavailable'
              }));
            }
          });
          proxy.on('proxyReq', (proxyReq, req, _res) => {
            const target = process.env.VITE_PROXY_TARGET || 
                          process.env.VITE_API_BASE_URL?.replace('/api/v1', '') || 
                          'http://localhost:8000';
            console.log(`📤 转发请求: ${req.method} ${req.url} -> ${target}${req.url}`);
          });
          proxy.on('proxyRes', (proxyRes, req, _res) => {
            console.log(`📥 收到响应: ${proxyRes.statusCode} ${req.url}`);
          });
        },
      },
    },
    watch: {
      // 排除不需要监听的文件和目录
      ignored: [
        '**/node_modules/**',
        '**/dist/**',
        '**/build/**',
        '**/venv/**',
        '**/*.py',
        '**/*.pyc',
        '**/__pycache__/**',
        '**/mypy/**',
        '**/typeshed/**'
      ]
    }
  },
  // 根据环境变量设置 base URL
  base: mode === 'production' ? '/' : '/',
}
})
