# 重启后端服务脚本

Write-Host "正在停止后端服务..." -ForegroundColor Yellow

# 停止所有监听8000端口的Python进程
$processes = Get-NetTCPConnection -LocalPort 8000 -ErrorAction SilentlyContinue | Select-Object -ExpandProperty OwningProcess -Unique
if ($processes) {
    foreach ($pid in $processes) {
        Write-Host "停止进程 $pid" -ForegroundColor Yellow
        Stop-Process -Id $pid -Force -ErrorAction SilentlyContinue
    }
    Start-Sleep -Seconds 2
}

Write-Host "启动后端服务..." -ForegroundColor Green
Set-Location "C:\Users\xzw65\Pictures\qm-system\backend"

# 激活虚拟环境并启动
& "C:\Users\xzw65\Pictures\qm-system\.venv\Scripts\Activate.ps1"
python main.py

Write-Host "后端服务已启动在 http://localhost:8000" -ForegroundColor Green
Write-Host "API文档: http://localhost:8000/docs" -ForegroundColor Cyan
