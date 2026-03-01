# 测试清美教育各校区升学计划汇总表的保存和读取功能

$baseUrl = "http://localhost:8000/api/v1/teaching-quality"

# 测试数据
$testData = @{
    班级ID = "Y22411"
    升学月份 = "2025年01月"
    数据 = @{
        serialNumber = 1
        promotionMonth = "2025年01月"
        classId = "Y22411"
        studentsOnFile = @{
            total = 30
            "朝阳校区" = 15
            "海淀校区" = 15
        }
        targetStudents = @{
            total = 25
            "朝阳校区" = 12
            "海淀校区" = 13
        }
        projectedPromotionRateByCount = 83.33
        unitPrice = 3000
        receivable = @{
            total = 90000
            "朝阳校区" = 45000
            "海淀校区" = 45000
        }
        projectedPromotionAmount = @{
            total = 75000
            "朝阳校区" = 36000
            "海淀校区" = 39000
        }
        projectedPromotionRateByAmount = 83.33
        actualPromotionCount = 20
        actualPromotionAmount = 60000
        actualPromotionRateByAmount = 66.67
        headTeacher = "张老师"
        instructor = ""
    }
} | ConvertTo-Json -Depth 10

Write-Host "====== 测试保存汇总数据 ======" -ForegroundColor Green
Write-Host "POST $baseUrl/campus-promotion-plan-summary"
Write-Host "Body: $testData"

try {
    $saveResponse = Invoke-WebRequest `
        -Uri "$baseUrl/campus-promotion-plan-summary" `
        -Method POST `
        -Body $testData `
        -ContentType "application/json"
        
    Write-Host "✓ 保存成功!" -ForegroundColor Green
    Write-Host "Status: $($saveResponse.StatusCode)"
    Write-Host "Response: $($saveResponse.Content)"
} catch {
    Write-Host "✗ 保存失败!" -ForegroundColor Red
    Write-Host "Error: $($_.Exception.Message)"
    if ($_.ErrorDetails) {
        Write-Host "Details: $($_.ErrorDetails.Message)"
    }
    exit 1
}

Write-Host "`n====== 测试读取汇总数据 ======" -ForegroundColor Green
Write-Host "GET $baseUrl/campus-promotion-plan-summary?classId=Y22411&promotionMonth=2025年01月"

try {
    $getResponse = Invoke-WebRequest `
        -Uri "$baseUrl/campus-promotion-plan-summary?classId=Y22411&promotionMonth=2025%E5%B9%B401%E6%9C%88" `
        -Method GET
        
    Write-Host "✓ 读取成功!" -ForegroundColor Green
    Write-Host "Status: $($getResponse.StatusCode)"
    Write-Host "Response:" 
    $getResponse.Content | ConvertFrom-Json | ConvertTo-Json -Depth 10
} catch {
    Write-Host "✗ 读取失败!" -ForegroundColor Red
    Write-Host "Error: $($_.Exception.Message)"
    if ($_.ErrorDetails) {
        Write-Host "Details: $($_.ErrorDetails.Message)"
    }
}

Write-Host "`n====== 测试完成 ======" -ForegroundColor Green
