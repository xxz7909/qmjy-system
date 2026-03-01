# 生产环境启动脚本 (PowerShell)

Write-Host "============================================" -ForegroundColor Cyan
Write-Host "清美教育管理系统 - 生产环境启动" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# 激活虚拟环境
if (Test-Path "venv\Scripts\Activate.ps1") {
    Write-Host "[1/3] 激活虚拟环境..." -ForegroundColor Green
    & ".\venv\Scripts\Activate.ps1"
} else {
    Write-Host "[错误] 虚拟环境不存在，请先运行: python -m venv venv" -ForegroundColor Red
    Read-Host "按回车键退出"
    exit 1
}

# 检查依赖
Write-Host "[2/3] 检查生产环境依赖..." -ForegroundColor Green
$hypercornInstalled = pip show hypercorn 2>&1 | Select-String "Name: hypercorn"
if (-not $hypercornInstalled) {
    Write-Host "[提示] 正在安装 hypercorn..." -ForegroundColor Yellow
    pip install hypercorn
}

# 启动生产服务器
Write-Host "[3/3] 启动生产服务器..." -ForegroundColor Green
Write-Host ""

# 可选参数
$server = "hypercorn"  # 可选: hypercorn, uvicorn, waitress
$host = "0.0.0.0"
$port = 8000
$workers = 4

python production.py --server $server --host $host --port $port --workers $workers
