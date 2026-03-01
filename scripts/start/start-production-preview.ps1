#!/usr/bin/env pwsh
# 生产环境构建并预览脚本
# 用途：构建前端生产版本并在 http://YOUR_SERVER_IP:5173/ 上预览

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "生产环境构建与预览" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 1. 清理旧的构建产物
Write-Host "[1/3] 清理旧的构建产物..." -ForegroundColor Yellow
if (Test-Path "dist") {
    Remove-Item -Recurse -Force "dist"
    Write-Host "✓ 已清理 dist 目录" -ForegroundColor Green
}

# 2. 构建生产版本
Write-Host ""
Write-Host "[2/3] 构建生产版本（不包含 React Scan 和 Stats.js）..." -ForegroundColor Yellow
npm run build:production
if ($LASTEXITCODE -ne 0) {
    Write-Host "✗ 构建失败" -ForegroundColor Red
    exit 1
}
Write-Host "✓ 构建完成" -ForegroundColor Green

# 3. 启动预览服务器
Write-Host ""
Write-Host "[3/3] 启动预览服务器..." -ForegroundColor Yellow
Write-Host "访问地址: http://YOUR_SERVER_IP:5173/" -ForegroundColor Cyan
Write-Host "后端API: http://YOUR_SERVER_IP:8000/api/v1" -ForegroundColor Cyan
Write-Host "按 Ctrl+C 停止服务器" -ForegroundColor Gray
Write-Host ""
npm run preview:production
