# 清美教育管理系统 - Windows Server 2019 生产环境启动脚本（备选方案）
# 使用 Waitress WSGI 服务器（适合 Windows，不支持 WebSocket）
# 注意: 需要 asgiref 适配器将 ASGI 转换为 WSGI

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "清美教育管理系统 - 生产环境启动" -ForegroundColor Cyan
Write-Host "使用 Waitress WSGI 服务器" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

# 检查是否在虚拟环境中
if (-not $env:VIRTUAL_ENV) {
    Write-Host "⚠️  警告: 未检测到虚拟环境，建议在虚拟环境中运行" -ForegroundColor Yellow
}

# 检查依赖是否已安装
$dependencies = @("waitress", "asgiref")
foreach ($dep in $dependencies) {
    try {
        $version = python -c "import $dep; print($dep.__version__)" 2>$null
        if ($LASTEXITCODE -ne 0) {
            Write-Host "❌ $dep 未安装，正在安装..." -ForegroundColor Red
            pip install $dep
        } else {
            Write-Host "✅ $dep 已安装 (版本: $version)" -ForegroundColor Green
        }
    } catch {
        Write-Host "❌ 检查 $dep 失败，正在安装..." -ForegroundColor Red
        pip install $dep
    }
}

# 设置环境变量
$env:PYTHONIOENCODING = "utf-8"
$env:PYTHONUTF8 = "1"

# 切换到 backend 目录
$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
$backendPath = Join-Path $scriptPath "backend"
Set-Location $backendPath

# 获取 CPU 核心数
$cpuCount = (Get-WmiObject Win32_ComputerSystem).NumberOfLogicalProcessors
if (-not $cpuCount -or $cpuCount -lt 1) {
    $cpuCount = 4  # 默认值
}

Write-Host ""
Write-Host "💻 检测到 CPU 核心数: $cpuCount" -ForegroundColor Cyan
Write-Host "🚀 启动 Waitress 服务器..." -ForegroundColor Green
Write-Host "   监听地址: 0.0.0.0:8000" -ForegroundColor Gray
Write-Host "   线程数: $cpuCount (根据CPU核心数自动设置)" -ForegroundColor Gray
Write-Host "   按 Ctrl+C 停止服务器" -ForegroundColor Gray
Write-Host ""

# 启动 Waitress
# 注意: Waitress 是 WSGI 服务器，需要使用 asgiref 适配器
try {
    python -c "
import sys
sys.path.insert(0, '.')
from waitress import serve
from asgiref.wsgi import WsgiToAsgi
from main import app

# 将 ASGI 应用转换为 WSGI
wsgi_app = WsgiToAsgi(app)

# 启动 Waitress
serve(
    wsgi_app,
    host='0.0.0.0',
    port=8000,
    threads=$cpuCount,
    channel_timeout=120,
    cleanup_interval=30,
    asyncore_use_poll=True
)
"
} catch {
    Write-Host "❌ 启动失败: $_" -ForegroundColor Red
    Write-Host ""
    Write-Host "💡 提示: 请确保已安装依赖:" -ForegroundColor Yellow
    Write-Host "   pip install waitress asgiref" -ForegroundColor Yellow
    exit 1
}

