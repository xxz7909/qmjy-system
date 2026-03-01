#!/bin/bash
# 清美教育管理系统 - 测试服务器启动脚本
# 测试服务器: YOUR_SERVER_IP
# 前端: http://YOUR_SERVER_IP:5173
# 后端: http://YOUR_SERVER_IP:8000

set -e

# 强制设置 UTF-8 编码环境
export PYTHONIOENCODING=utf-8
export LC_ALL=C.UTF-8
export LANG=C.UTF-8

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$(dirname "$SCRIPT_DIR")")"

echo "======================================"
echo "🚀 清美教育管理系统 - 测试模式启动"
echo "======================================"
echo "前端地址: http://YOUR_SERVER_IP:5173"
echo "后端地址: http://YOUR_SERVER_IP:8000"
echo "API文档:  http://YOUR_SERVER_IP:8000/docs"
echo "======================================"

# 检查并创建日志目录
mkdir -p "$PROJECT_ROOT/logs"

# 函数: 构建前端
build_frontend() {
    echo ""
    echo "📦 构建前端静态文件 (测试模式)..."
    cd "$PROJECT_ROOT"
    npm run build:test
    echo "✅ 构建完成，文件在 dist 目录"
}

# 函数: 启动后端
start_backend() {
    echo ""
    echo "📦 启动后端服务..."
    cd "$PROJECT_ROOT/backend"
    
    # 激活虚拟环境(如果存在)
    if [ -f "venv/bin/activate" ]; then
        source venv/bin/activate
        echo "✅ 已激活虚拟环境"
    fi
    
    # 使用测试模式启动
    python main.py --mode test &
    BACKEND_PID=$!
    echo "✅ 后端已启动 (PID: $BACKEND_PID)"
    echo $BACKEND_PID > "$PROJECT_ROOT/logs/backend.pid"
}

# 函数: 启动前端 (Python HTTP Server)
start_frontend() {
    echo ""
    echo "🎨 启动前端静态服务 (端口 5173)..."
    cd "$PROJECT_ROOT"
    
    # 检查 dist 目录是否存在
    if [ ! -d "dist" ]; then
        echo "⚠️ dist 目录不存在，先执行构建..."
        npm run build:test
    fi
    
    python -m http.server 5173 --directory dist --bind 0.0.0.0 &
    FRONTEND_PID=$!
    echo "✅ 前端已启动 (PID: $FRONTEND_PID)"
    echo $FRONTEND_PID > "$PROJECT_ROOT/logs/frontend.pid"
}

# 函数: 停止服务
stop_services() {
    echo ""
    echo "🛑 停止服务..."
    
    if [ -f "$PROJECT_ROOT/logs/backend.pid" ]; then
        kill $(cat "$PROJECT_ROOT/logs/backend.pid") 2>/dev/null || true
        rm "$PROJECT_ROOT/logs/backend.pid"
    fi
    
    if [ -f "$PROJECT_ROOT/logs/frontend.pid" ]; then
        kill $(cat "$PROJECT_ROOT/logs/frontend.pid") 2>/dev/null || true
        rm "$PROJECT_ROOT/logs/frontend.pid"
    fi
    
    echo "✅ 服务已停止"
}

# 主逻辑
case "${1:-start}" in
    start)
        build_frontend
        start_backend
        sleep 2
        start_frontend
        echo ""
        echo "======================================"
        echo "✅ 系统启动完成!"
        echo "======================================"
        wait
        ;;
    stop)
        stop_services
        ;;
    restart)
        stop_services
        sleep 1
        build_frontend
        start_backend
        sleep 2
        start_frontend
        wait
        ;;
    build)
        build_frontend
        ;;
    backend)
        start_backend
        wait
        ;;
    frontend)
        start_frontend
        wait
        ;;
    *)
        echo "用法: $0 {start|stop|restart|build|backend|frontend}"
        exit 1
        ;;
esac
