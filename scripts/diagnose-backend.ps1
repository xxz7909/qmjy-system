# 后端服务诊断脚本
# 用于诊断 ERR_EMPTY_RESPONSE 错误

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "后端服务诊断工具" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 1. 检查端口 8000
Write-Host "[1/5] 检查端口 8000..." -ForegroundColor Yellow
$port8000 = netstat -ano | findstr :8000
if ($port8000) {
    Write-Host "✓ 端口 8000 正在使用" -ForegroundColor Green
    $port8000 | Select-Object -First 3
} else {
    Write-Host "✗ 端口 8000 未被占用 - 后端服务未运行" -ForegroundColor Red
}
Write-Host ""

# 2. 检查端口 5432 (PostgreSQL)
Write-Host "[2/5] 检查 PostgreSQL 服务..." -ForegroundColor Yellow
$port5432 = netstat -ano | findstr :5432
if ($port5432) {
    Write-Host "✓ PostgreSQL 端口 5432 正在使用" -ForegroundColor Green
} else {
    Write-Host "✗ PostgreSQL 端口 5432 未被占用 - 数据库服务可能未运行" -ForegroundColor Red
}
Write-Host ""

# 3. 测试后端健康检查
Write-Host "[3/5] 测试后端健康检查端点..." -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "http://localhost:8000/health" -Method GET -TimeoutSec 5 -ErrorAction Stop
    Write-Host "✓ 健康检查成功: $($response.StatusCode)" -ForegroundColor Green
    Write-Host "  响应: $($response.Content)" -ForegroundColor Gray
} catch {
    Write-Host "✗ 健康检查失败: $($_.Exception.Message)" -ForegroundColor Red
    if ($_.Exception.Message -like "*无法连接*" -or $_.Exception.Message -like "*refused*") {
        Write-Host "  提示: 后端服务可能未运行" -ForegroundColor Yellow
    }
}
Write-Host ""

# 4. 测试登录端点
Write-Host "[4/5] 测试登录端点..." -ForegroundColor Yellow
try {
    $body = @{
        username = "admin"
        password = "admin123"
        grant_type = "password"
    }
    $response = Invoke-WebRequest -Uri "http://localhost:8000/api/v1/auth/login" `
        -Method POST `
        -ContentType "application/x-www-form-urlencoded" `
        -Body $body `
        -TimeoutSec 10 `
        -ErrorAction Stop
    Write-Host "✓ 登录端点响应: $($response.StatusCode)" -ForegroundColor Green
} catch {
    Write-Host "✗ 登录端点失败: $($_.Exception.Message)" -ForegroundColor Red
    if ($_.Exception.Response) {
        $statusCode = $_.Exception.Response.StatusCode.value__
        Write-Host "  状态码: $statusCode" -ForegroundColor Yellow
        try {
            $reader = New-Object System.IO.StreamReader($_.Exception.Response.GetResponseStream())
            $responseBody = $reader.ReadToEnd()
            Write-Host "  响应内容: $responseBody" -ForegroundColor Gray
        } catch {
            Write-Host "  无法读取响应内容" -ForegroundColor Gray
        }
    }
}
Write-Host ""

# 5. 检查 Python 进程
Write-Host "[5/5] 检查 Python 进程..." -ForegroundColor Yellow
$pythonProcesses = Get-Process | Where-Object { $_.ProcessName -like "*python*" } | Select-Object ProcessName, Id, Path
if ($pythonProcesses) {
    Write-Host "✓ 找到 Python 进程:" -ForegroundColor Green
    $pythonProcesses | Format-Table -AutoSize
} else {
    Write-Host "✗ 未找到 Python 进程" -ForegroundColor Red
}
Write-Host ""

# 总结
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "诊断完成" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "如果发现问题，请:" -ForegroundColor Yellow
Write-Host "1. 检查后端服务终端窗口中的错误日志" -ForegroundColor White
Write-Host "2. 确保 PostgreSQL 服务正在运行" -ForegroundColor White
Write-Host "3. 重启后端服务: .\start-backend.ps1" -ForegroundColor White
Write-Host ""

