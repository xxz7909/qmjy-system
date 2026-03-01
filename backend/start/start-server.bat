@echo off
REM 清美教育管理系统 - Windows Server 2019 部署脚本
REM 用于启动后端服务
REM 
REM 使用方式:
REM   start-server.bat           # 单进程，端口 8000
REM   start-server.bat 8080      # 单进程，自定义端口

echo =========================================================
echo 清美教育管理系统 - Backend 启动脚本
echo =========================================================
echo.

REM 设置端口（默认 8000）
set PORT=8000
if not "%1"=="" set PORT=%1

echo 监听端口: %PORT%
echo 监听地址: 0.0.0.0
echo 部署地址: http://YOUR_SERVER_IP:%PORT%/
echo API文档: http://YOUR_SERVER_IP:%PORT%/docs
echo =========================================================
echo.

REM 检查 Python 环境
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到 Python
    echo 请确保 Python 已安装并添加到 PATH
    pause
    exit /b 1
)

REM 启动服务
echo 正在启动服务...
echo.

python test.py --host 0.0.0.0 --port %PORT% --workers 1 --log-level info

REM 如果服务异常退出
echo.
echo 服务已停止
pause
