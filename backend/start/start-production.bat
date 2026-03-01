# 生产环境启动脚本

@echo off
chcp 65001 >nul
echo ============================================
echo 清美教育管理系统 - 生产环境启动
echo ============================================
echo.

REM 激活虚拟环境
if exist "venv\Scripts\activate.bat" (
    echo [1/3] 激活虚拟环境...
    call venv\Scripts\activate.bat
) else (
    echo [错误] 虚拟环境不存在，请先运行: python -m venv venv
    pause
    exit /b 1
)

REM 检查依赖
echo [2/3] 检查生产环境依赖...
pip show hypercorn >nul 2>&1
if errorlevel 1 (
    echo [提示] 正在安装 hypercorn...
    pip install hypercorn
)

REM 启动生产服务器
echo [3/3] 启动生产服务器...
echo.
python production.py --server hypercorn --host 0.0.0.0 --port 8000 --workers 4

pause
