# 清美教育管理系统 - Windows Server 2019 部署脚本 (PowerShell)
# 
# 使用方式:
#   .\start-server.ps1              # 单进程，端口 8000
#   .\start-server.ps1 -Port 8080   # 自定义端口
#   .\start-server.ps1 -Port 8000 -Workers 4  # 多进程（不推荐 Windows）

param(
    [int]$Port = 8000,
    [int]$Workers = 1,
    [string]$Host = "0.0.0.0",
    [string]$LogLevel = "info"
)

Write-Host "=========================================================" -ForegroundColor Cyan
Write-Host "清美教育管理系统 - Backend 启动脚本" -ForegroundColor Cyan
Write-Host "=========================================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "监听地址: $Host`:$Port"
Write-Host "工作进程: $Workers"
Write-Host "日志级别: $LogLevel"
Write-Host "部署地址: http://YOUR_SERVER_IP:$Port/"
Write-Host "API文档: http://YOUR_SERVER_IP:$Port/docs"
Write-Host "=========================================================" -ForegroundColor Cyan
Write-Host ""

# 检查 Python 环境
try {
    $pythonVersion = python --version 2>&1
    Write-Host "Python 版本: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "错误: 未找到 Python" -ForegroundColor Red
    Write-Host "请确保 Python 已安装并添加到 PATH" -ForegroundColor Red
    Read-Host "按任意键退出"
    exit 1
}

Write-Host ""
Write-Host "正在启动服务..." -ForegroundColor Yellow
Write-Host ""

# 启动服务
try {
    python test.py --host $Host --port $Port --workers $Workers --log-level $LogLevel
} catch {
    Write-Host ""
    Write-Host "服务启动失败: $_" -ForegroundColor Red
    Read-Host "按任意键退出"
    exit 1
}

Write-Host ""
Write-Host "服务已停止" -ForegroundColor Yellow
Read-Host "按任意键退出"
