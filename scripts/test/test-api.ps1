$body = @{
    校区名称 = "测试校区"
    班级 = "Y22411"
    行列表 = @()
} | ConvertTo-Json -Depth 10

Write-Host "发送请求..."
Write-Host "Body: $body"

try {
    $response = Invoke-WebRequest `
        -Uri "http://localhost:8000/api/v1/teaching-quality/campus-class-promotion-detail" `
        -Method POST `
        -Body $body `
        -ContentType "application/json" `
        -Headers @{ Authorization = "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJkdXBlbmd0YW8iLCJ1c2VyX2lkIjo0LCJyb2xlIjoiYWRtaW4iLCJleHAiOjE3Njc0NDgzOTQsInR5cGUiOiJhY2Nlc3MifQ.kDkxW62Wi-TUmLuoBicn-MxW6b1vgPD2hGvmnOkhhg0" }
        
    Write-Host "Status: $($response.StatusCode)"
    Write-Host "Response: $($response.Content)"
} catch {
    Write-Host "Error: $($_.Exception.Message)"
    Write-Host "StatusCode: $($_.Exception.Response.StatusCode.value__)"
    Write-Host "Response: $($_.ErrorDetails.Message)"
}
