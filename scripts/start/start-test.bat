@echo off
REM 清美教育管理系统 - 测试服务器启动脚本 (Windows)
REM 测试服务器: YOUR_SERVER_IP
REM 前端: http://YOUR_SERVER_IP:5173
REM 后端: http://YOUR_SERVER_IP:8000
REM 
REM 注意: test 模式使用系统默认 GBK 编码，不强制 UTF-8

echo ======================================
echo    清美教育管理系统 - 测试模式启动
echo ======================================
echo 前端地址: http://YOUR_SERVER_IP:5173
echo 后端地址: http://YOUR_SERVER_IP:8000
echo API文档:  http://YOUR_SERVER_IP:8000/docs
echo ======================================

REM 获取脚本所在目录
set SCRIPT_DIR=%~dp0

REM 切换到项目目录
cd /d "%SCRIPT_DIR%"

if "%1"=="backend" goto start_backend
if "%1"=="frontend" goto start_frontend
if "%1"=="build" goto build_frontend
if "%1"=="stop" goto stop_services
goto start_all

:build_frontend
echo.
echo [构建] 前端静态文件 (测试模式)...
call npm run build:test
echo [OK] 构建完成，文件在 dist 目录
goto end

:start_backend
echo.
echo [启动] 后端服务...
cd backend
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
    echo [OK] 已激活虚拟环境
)
python main.py --mode test
goto end

:start_frontend
echo.
echo [启动] 前端静态服务 (端口 5173)...
cd /d "%SCRIPT_DIR%"
if not exist dist (
    echo [警告] dist 目录不存在，先执行构建...
    call npm run build:test
)
echo [OK] 启动 HTTP 服务器: http://0.0.0.0:5173
python -m http.server 5173 --directory dist --bind 0.0.0.0
goto end

:start_all
echo.
echo [步骤1] 构建前端...
call npm run build:test

echo.
echo [步骤2] 启动后端服务 (后台运行)...
cd backend
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
)
start "QM-Backend" cmd /c "python main.py --mode test"
echo [OK] 后端已启动

timeout /t 3 /nobreak >nul

echo.
echo [步骤3] 启动前端静态服务...
cd /d "%SCRIPT_DIR%"
start "QM-Frontend" cmd /c "python -m http.server 5173 --directory dist --bind 0.0.0.0"
echo [OK] 前端已启动

echo.
echo ======================================
echo 全部服务已启动!
echo 前端: http://YOUR_SERVER_IP:5173
echo 后端: http://YOUR_SERVER_IP:8000
echo ======================================
goto end

:stop_services
echo.
echo [停止] 正在停止服务...
taskkill /FI "WINDOWTITLE eq QM-Backend*" /F 2>nul
taskkill /FI "WINDOWTITLE eq QM-Frontend*" /F 2>nul
echo [OK] 服务已停止
goto end

:end
echo.
pause
