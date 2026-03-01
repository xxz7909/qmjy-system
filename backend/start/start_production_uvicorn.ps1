# 清美教育管理系统 - Windows Server 2019 多进程启动脚本
# 使用 Uvicorn 多进程模式（手动管理，支持 WebSocket）

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "清美教育管理系统 - 生产环境启动" -ForegroundColor Cyan
Write-Host "使用 Uvicorn 多进程模式" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

# 检查是否在虚拟环境中
if (-not $env:VIRTUAL_ENV) {
    Write-Host "⚠️  警告: 未检测到虚拟环境，建议在虚拟环境中运行" -ForegroundColor Yellow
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
if (-not $cpuCount) {
    $cpuCount = 4  # 默认值
}

Write-Host ""
Write-Host "💻 检测到 CPU 核心数: $cpuCount" -ForegroundColor Cyan
Write-Host "🚀 启动 $cpuCount 个 Uvicorn 进程..." -ForegroundColor Green
Write-Host "   监听地址: 0.0.0.0:8000" -ForegroundColor Gray
Write-Host "   按 Ctrl+C 停止所有进程" -ForegroundColor Gray
Write-Host ""

# 创建启动脚本内容
$startScript = @"
import multiprocessing
import uvicorn
import sys
import os

# 设置编码
os.environ['PYTHONIOENCODING'] = 'utf-8'
os.environ['PYTHONUTF8'] = '1'

def start_worker(worker_id, port_offset=0):
    \"\"\"启动单个 Uvicorn worker\"\"\"
    port = 8000 + port_offset
    print(f'[Worker {worker_id}] 启动在端口 {port}')
    try:
        uvicorn.run(
            'main:app',
            host='0.0.0.0',
            port=port,
            workers=1,  # Windows 必须设为 1
            log_level='info',
            access_log=True,
        )
    except Exception as e:
        print(f'[Worker {worker_id}] 启动失败: {e}')

if __name__ == '__main__':
    # Windows 多进程需要这个
    multiprocessing.freeze_support()
    
    # 获取 CPU 核心数
    cpu_count = $cpuCount
    processes = []
    
    print(f'启动 {cpu_count} 个 worker 进程...')
    
    # 启动多个进程（每个进程监听不同端口）
    for i in range(cpu_count):
        p = multiprocessing.Process(target=start_worker, args=(i+1, i))
        p.daemon = True
        p.start()
        processes.append(p)
        print(f'[主进程] Worker {i+1} 已启动 (PID: {p.pid})')
    
    print(f'\n✅ 所有 {cpu_count} 个 worker 已启动')
    print('💡 提示: 如需负载均衡，请配置 Nginx 反向代理到 8000-{0} 端口' -f (8000 + cpu_count - 1))
    print('   按 Ctrl+C 停止所有进程\n')
    
    # 等待所有进程
    try:
        for p in processes:
            p.join()
    except KeyboardInterrupt:
        print('\n🛑 收到停止信号，正在关闭所有进程...')
        for p in processes:
            p.terminate()
            p.join(timeout=5)
            if p.is_alive():
                p.kill()
        print('✅ 所有进程已停止')
"@

# 将脚本写入临时文件
$tempScript = Join-Path $backendPath "start_workers_temp.py"
$startScript | Out-File -FilePath $tempScript -Encoding UTF8

try {
    # 运行启动脚本
    python $tempScript
} catch {
    Write-Host "❌ 启动失败: $_" -ForegroundColor Red
} finally {
    # 清理临时文件
    if (Test-Path $tempScript) {
        Remove-Item $tempScript -Force
    }
}

