# PowerShell脚本：比较temp目录下两个文件的不同
# 作者：清美教育管理系统
# 日期：2025-10-18

Write-Host "===============================================" -ForegroundColor Cyan
Write-Host "比较temp目录下两个文件的不同" -ForegroundColor Cyan
Write-Host "===============================================" -ForegroundColor Cyan

# 设置文件路径
$tempDir = "backend\temp"
$file1 = "$tempDir\excel_account.txt"
$file2 = "$tempDir\数据库account.txt"

# 检查文件是否存在
if (-not (Test-Path $file1)) {
    Write-Host "错误：文件 $file1 不存在！" -ForegroundColor Red
    exit 1
}

if (-not (Test-Path $file2)) {
    Write-Host "错误：文件 $file2 不存在！" -ForegroundColor Red
    exit 1
}

Write-Host "文件1: $file1" -ForegroundColor Yellow
Write-Host "文件2: $file2" -ForegroundColor Yellow
Write-Host ""

# 获取文件信息
$file1Info = Get-Item $file1
$file2Info = Get-Item $file2

Write-Host "文件信息对比：" -ForegroundColor Green
Write-Host "文件1大小: $($file1Info.Length) 字节" -ForegroundColor White
Write-Host "文件2大小: $($file2Info.Length) 字节" -ForegroundColor White
Write-Host "文件1行数: $((Get-Content $file1).Count)" -ForegroundColor White
Write-Host "文件2行数: $((Get-Content $file2).Count)" -ForegroundColor White
Write-Host ""

# 使用Compare-Object比较文件内容
Write-Host "开始比较文件内容..." -ForegroundColor Green
$content1 = Get-Content $file1
$content2 = Get-Content $file2

$differences = Compare-Object -ReferenceObject $content1 -DifferenceObject $content2 -IncludeEqual

# 统计差异
$onlyInFile1 = ($differences | Where-Object { $_.SideIndicator -eq '<=' }).Count
$onlyInFile2 = ($differences | Where-Object { $_.SideIndicator -eq '=>' }).Count
$common = ($differences | Where-Object { $_.SideIndicator -eq '==' }).Count

Write-Host "比较结果统计：" -ForegroundColor Green
Write-Host "仅在文件1中存在: $onlyInFile1 行" -ForegroundColor Red
Write-Host "仅在文件2中存在: $onlyInFile2 行" -ForegroundColor Red
Write-Host "两文件共有: $common 行" -ForegroundColor Green
Write-Host ""

# 显示详细差异
if ($onlyInFile1 -gt 0 -or $onlyInFile2 -gt 0) {
    Write-Host "详细差异内容：" -ForegroundColor Yellow
    Write-Host "===============================================" -ForegroundColor Yellow
    
    # 显示仅在文件1中的内容
    if ($onlyInFile1 -gt 0) {
        Write-Host "仅在 $file1 中存在的内容：" -ForegroundColor Red
        $differences | Where-Object { $_.SideIndicator -eq '<=' } | ForEach-Object {
            Write-Host "  - $($_.InputObject)" -ForegroundColor Red
        }
        Write-Host ""
    }
    
    # 显示仅在文件2中的内容
    if ($onlyInFile2 -gt 0) {
        Write-Host "仅在 $file2 中存在的内容：" -ForegroundColor Red
        $differences | Where-Object { $_.SideIndicator -eq '=>' } | ForEach-Object {
            Write-Host "  + $($_.InputObject)" -ForegroundColor Red
        }
        Write-Host ""
    }
} else {
    Write-Host "两个文件内容完全相同！" -ForegroundColor Green
}

# 生成差异报告文件
$reportFile = "$tempDir\file_comparison_report_$(Get-Date -Format 'yyyyMMdd_HHmmss').txt"
Write-Host "生成详细报告文件: $reportFile" -ForegroundColor Cyan

$report = "文件比较报告`n"
$report += "生成时间: $(Get-Date)`n"
$report += "===============================================`n`n"
$report += "文件1: $file1`n"
$report += "文件2: $file2`n`n"
$report += "文件信息：`n"
$report += "- 文件1大小: $($file1Info.Length) 字节`n"
$report += "- 文件2大小: $($file2Info.Length) 字节`n"
$report += "- 文件1行数: $((Get-Content $file1).Count)`n"
$report += "- 文件2行数: $((Get-Content $file2).Count)`n`n"
$report += "比较结果：`n"
$report += "- 仅在文件1中存在: $onlyInFile1 行`n"
$report += "- 仅在文件2中存在: $onlyInFile2 行`n"
$report += "- 两文件共有: $common 行`n`n"
$report += "详细差异：`n"

if ($onlyInFile1 -gt 0) {
    $report += "`n仅在文件1中存在的内容：`n"
    $differences | Where-Object { $_.SideIndicator -eq '<=' } | ForEach-Object {
        $report += "  - $($_.InputObject)`n"
    }
}

if ($onlyInFile2 -gt 0) {
    $report += "`n仅在文件2中存在的内容：`n"
    $differences | Where-Object { $_.SideIndicator -eq '=>' } | ForEach-Object {
        $report += "  + $($_.InputObject)`n"
    }
}

$report | Out-File -FilePath $reportFile -Encoding UTF8

Write-Host "===============================================" -ForegroundColor Cyan
Write-Host "比较完成！报告已保存到: $reportFile" -ForegroundColor Cyan
Write-Host "===============================================" -ForegroundColor Cyan
