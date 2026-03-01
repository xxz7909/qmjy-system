# 启动后端服务脚本
# 使用方法: .\start-backend.ps1

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "启动清美教育管理系统后端服务" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 检查是否在项目根目录
if (-not (Test-Path "backend\main.py")) {
    Write-Host "错误: 请在项目根目录运行此脚本" -ForegroundColor Red
    exit 1
}

# 进入后端目录
Set-Location backend

# 开发环境：默认免登录，方便 curl/AI 测试任意 API
# 如需在开发环境强制开启认证，可在当前终端执行：$env:REQUIRE_AUTH="true"
$env:APP_ENV = "development"
$env:REQUIRE_AUTH = "false"

# 检查虚拟环境
if (Test-Path "venv\Scripts\Activate.ps1") {
    Write-Host "激活虚拟环境..." -ForegroundColor Yellow
    & .\venv\Scripts\Activate.ps1
}

# 检查端口是否被占用
$port8000 = netstat -ano | findstr :8000
if ($port8000) {
    Write-Host "警告: 端口 8000 已被占用" -ForegroundColor Yellow
    Write-Host "占用信息: $port8000" -ForegroundColor Yellow
    $continue = Read-Host "是否继续? (y/n)"
    if ($continue -ne "y") {
        exit 1
    }
}

# 启动后端服务
Write-Host ""
Write-Host "启动后端服务..." -ForegroundColor Green
Write-Host "服务地址: http://localhost:8000" -ForegroundColor White
Write-Host "API 文档: http://localhost:8000/docs" -ForegroundColor White
Write-Host ""
Write-Host "按 Ctrl+C 停止服务" -ForegroundColor Yellow
Write-Host ""

python main.py --mode dev

