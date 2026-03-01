@echo off
REM 生产环境构建并预览脚本
REM 用途：构建前端生产版本并在 http://YOUR_SERVER_IP:5173/ 上预览

echo ========================================
echo 生产环境构建与预览
echo ========================================
echo.

REM 1. 清理旧的构建产物
echo [1/3] 清理旧的构建产物...
if exist dist (
    rmdir /s /q dist
    echo ✓ 已清理 dist 目录
)

REM 2. 构建生产版本
echo.
echo [2/3] 构建生产版本（不包含 React Scan 和 Stats.js）...
call npm run build:production
if errorlevel 1 (
    echo ✗ 构建失败
    exit /b 1
)
echo ✓ 构建完成

REM 3. 启动预览服务器
echo.
echo [3/3] 启动预览服务器...
echo 访问地址: http://YOUR_SERVER_IP:5173/
echo 后端API: http://YOUR_SERVER_IP:8000/api/v1
echo 按 Ctrl+C 停止服务器
echo.
call npm run preview:production
