#!/bin/bash
echo "=== 检查配置问题 ==="
echo ""
echo "1. 检查 index.html:"
grep "main.ts" index.html
echo ""
echo "2. 检查 vite.config.ts 的别名配置:"
grep -A 5 "alias" vite.config.ts 2>/dev/null || echo "未找到别名配置"
echo ""
echo "3. 检查前端入口文件:"
ls -lh frontend/main.tsx frontend/App.tsx 2>/dev/null
echo ""
echo "4. 检查路由文件:"
ls -lh frontend/router/index.tsx 2>/dev/null
echo ""
echo "5. 检查关键组件是否存在:"
test -f frontend/components/auth/AuthGuard.tsx && echo "✓ AuthGuard 存在" || echo "✗ AuthGuard 不存在"
test -f frontend/components/layout/MainLayout.tsx && echo "✓ MainLayout 存在" || echo "✗ MainLayout 不存在"
echo ""
echo "6. 检查 package.json 中的脚本:"
grep -E "dev|start|build" package.json 2>/dev/null | head -5
