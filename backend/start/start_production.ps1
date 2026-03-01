# 清美教育管理系统 - Windows Server 2019 生产环境启动脚本
# 使用 Hypercorn ASGI 服务器（适合 Windows，支持 ASGI，性能优秀）

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "清美教育管理系统 - 生产环境启动" -ForegroundColor Cyan
Write-Host "使用 Hypercorn ASGI 服务器" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

# 检查是否在虚拟环境中
if (-not $env:VIRTUAL_ENV) {
    Write-Host "⚠️  警告: 未检测到虚拟环境，建议在虚拟环境中运行" -ForegroundColor Yellow
}

# 检查 Hypercorn 是否已安装
try {
    $hypercornVersion = python -c "import hypercorn; print(hypercorn.__version__)" 2>$null
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ Hypercorn 未安装，正在安装..." -ForegroundColor Red
        pip install hypercorn
    } else {
        Write-Host "✅ Hypercorn 已安装 (版本: $hypercornVersion)" -ForegroundColor Green
    }
} catch {
    Write-Host "❌ 检查 Hypercorn 失败，正在安装..." -ForegroundColor Red
    pip install hypercorn
}

# 设置环境变量
$env:PYTHONIOENCODING = "utf-8"
$env:PYTHONUTF8 = "1"

# 切换到 backend 目录
$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
$backendPath = Join-Path $scriptPath "backend"
Set-Location $backendPath

# 获取 CPU 核心数（用于 worker 数量）
$cpuCount = (Get-WmiObject Win32_ComputerSystem).NumberOfLogicalProcessors
if (-not $cpuCount -or $cpuCount -lt 1) {
    $cpuCount = 4  # 默认值
}

Write-Host ""
Write-Host "💻 检测到 CPU 核心数: $cpuCount" -ForegroundColor Cyan
Write-Host "🚀 启动 Hypercorn 服务器..." -ForegroundColor Green
Write-Host "   监听地址: 0.0.0.0:8000" -ForegroundColor Gray
Write-Host "   Workers: $cpuCount (根据CPU核心数自动设置)" -ForegroundColor Gray
Write-Host "   按 Ctrl+C 停止服务器" -ForegroundColor Gray
Write-Host ""

# 启动 Hypercorn
# 参数说明:
# --bind: 监听地址和端口
# --workers: worker 进程数（Windows 上会使用线程模式）
# --worker-class: Windows 上使用 "asyncio" 线程模式
try {
    # Hypercorn 原生支持 ASGI，无需适配器
    hypercorn main:app `
        --bind 0.0.0.0:8000 `
        --workers $cpuCount `
        --worker-class asyncio `
        --log-level info `
        --access-logfile - `
        --error-logfile -
} catch {
    Write-Host "❌ 启动失败: $_" -ForegroundColor Red
    Write-Host ""
    Write-Host "💡 提示: 如果遇到命令不存在，请使用:" -ForegroundColor Yellow
    Write-Host "   python -m hypercorn main:app --bind 0.0.0.0:8000 --workers $cpuCount" -ForegroundColor Yellow
    exit 1
}

