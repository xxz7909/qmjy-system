#!/bin/bash
# 生产环境检查脚本

echo "========================================="
echo "  QM-System 生产环境检查"
echo "========================================="

echo ""
echo "1. 检查后端服务状态..."
if pgrep -f "hypercorn\|uvicorn\|production.py" > /dev/null; then
    echo "   ✅ 后端服务正在运行"
    ps aux | grep -E "hypercorn|uvicorn|production.py" | grep -v grep
else
    echo "   ❌ 后端服务未运行"
    echo "   请运行: cd /opt/qm-system/backend && python production.py"
fi

echo ""
echo "2. 检查端口监听..."
if ss -tlnp | grep -q ":8000"; then
    echo "   ✅ 端口 8000 正在监听"
else
    echo "   ❌ 端口 8000 未监听"
fi

echo ""
echo "3. 检查 Nginx 状态..."
if systemctl is-active --quiet nginx; then
    echo "   ✅ Nginx 正在运行"
else
    echo "   ❌ Nginx 未运行"
    echo "   请运行: sudo systemctl start nginx"
fi

echo ""
echo "4. 测试后端 API..."
RESPONSE=$(curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1:8000/api/v1/auth/refresh -X POST -H "Content-Type: application/json" -d '{}')
if [ "$RESPONSE" == "401" ]; then
    echo "   ✅ 后端 API 正常响应 (401 未授权是预期的)"
elif [ "$RESPONSE" == "000" ]; then
    echo "   ❌ 后端 API 无法连接"
else
    echo "   ⚠️  后端 API 响应码: $RESPONSE"
fi

echo ""
echo "5. 检查前端静态文件..."
if [ -f "/opt/qm-system/dist/index.html" ]; then
    echo "   ✅ 前端文件存在"
    ls -la /opt/qm-system/dist/index.html
else
    echo "   ❌ 前端文件不存在"
    echo "   请确保已执行 npm run build:production 并复制到 /opt/qm-system/dist/"
fi

echo ""
echo "6. 检查环境配置..."
if [ -f "/opt/qm-system/.env.production" ]; then
    echo "   ✅ .env.production 存在"
    echo "   Cookie 配置:"
    grep -E "COOKIE_SECURE|COOKIE_SAMESITE" /opt/qm-system/.env.production
else
    echo "   ❌ .env.production 不存在"
fi

echo ""
echo "========================================="
echo "  检查完成"
echo "========================================="
