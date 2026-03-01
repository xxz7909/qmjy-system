# PowerShell 脚本：清理教质经理/副经理功能分析表中的混乱数据

Write-Host "=" * 80 -ForegroundColor Cyan
Write-Host "开始清理教质经理/副经理功能分析表数据" -ForegroundColor Cyan
Write-Host "=" * 80 -ForegroundColor Cyan

# 设置数据库连接信息（从 .env 文件读取）
$envFile = ".env.development"
if (Test-Path $envFile) {
    Get-Content $envFile | ForEach-Object {
        if ($_ -match '^([^=]+)=(.*)$') {
            $key = $matches[1].Trim()
            $value = $matches[2].Trim()
            Set-Variable -Name $key -Value $value -Scope Script
        }
    }
}

# 构建数据库连接字符串
$dbHost = if ($DB_HOST) { $DB_HOST } else { "localhost" }
$dbPort = if ($DB_PORT) { $DB_PORT } else { "5432" }
$dbName = if ($DB_NAME) { $DB_NAME } else { "qm_system" }
$dbUser = if ($DB_USER) { $DB_USER } else { "postgres" }
$dbPassword = if ($DB_PASSWORD) { $DB_PASSWORD } else { "" }

Write-Host "`n数据库连接信息:" -ForegroundColor Yellow
Write-Host "  主机: $dbHost" -ForegroundColor Gray
Write-Host "  端口: $dbPort" -ForegroundColor Gray
Write-Host "  数据库: $dbName" -ForegroundColor Gray
Write-Host "  用户: $dbUser" -ForegroundColor Gray

# 设置 PGPASSWORD 环境变量
$env:PGPASSWORD = $dbPassword

# SQL 脚本
$sqlScript = @"
-- 1. 删除经理表中的占位符记录
DELETE FROM teaching_quality."教质经理功能分析月表"
WHERE "姓名" IN ('经理', '副经理');

-- 2. 将副经理"姜楠"的数据从经理表移动到副经理表
INSERT INTO teaching_quality."教质副经理功能分析月表"
("校区名称", "年份", "月份", "姓名", "价值观", "责任感", "执行力",
 "计划", "组织", "领导", "控制", "学员就业", "口碑招生", "学员流失",
 "升学", "教务管理能力", "宿舍管理能力", "合计分数", "备注")
SELECT "校区名称", "年份", "月份", "姓名", "价值观", "责任感", "执行力",
       "计划", "组织", "领导", "控制", "学员就业", "口碑招生", "学员流失",
       "升学", "教务管理能力", "宿舍管理能力", "合计分数", "备注"
FROM teaching_quality."教质经理功能分析月表"
WHERE "姓名" = '姜楠'
ON CONFLICT ("校区名称", "年份", "月份", "姓名") DO UPDATE SET
    "价值观" = EXCLUDED."价值观",
    "责任感" = EXCLUDED."责任感",
    "执行力" = EXCLUDED."执行力",
    "计划" = EXCLUDED."计划",
    "组织" = EXCLUDED."组织",
    "领导" = EXCLUDED."领导",
    "控制" = EXCLUDED."控制",
    "学员就业" = EXCLUDED."学员就业",
    "口碑招生" = EXCLUDED."口碑招生",
    "学员流失" = EXCLUDED."学员流失",
    "升学" = EXCLUDED."升学",
    "教务管理能力" = EXCLUDED."教务管理能力",
    "宿舍管理能力" = EXCLUDED."宿舍管理能力",
    "合计分数" = EXCLUDED."合计分数",
    "备注" = EXCLUDED."备注",
    "更新时间" = CURRENT_TIMESTAMP;

-- 3. 从经理表中删除姜楠的数据
DELETE FROM teaching_quality."教质经理功能分析月表"
WHERE "姓名" = '姜楠';

-- 4. 验证清理结果
SELECT '经理表' as 表名, COUNT(*) as 记录数,
       STRING_AGG(DISTINCT "姓名", ', ') as 姓名列表
FROM teaching_quality."教质经理功能分析月表"
GROUP BY 1
UNION ALL
SELECT '副经理表', COUNT(*),
       STRING_AGG(DISTINCT "姓名", ', ')
FROM teaching_quality."教质副经理功能分析月表"
GROUP BY 1;
"@

# 保存 SQL 到临时文件
$tempSqlFile = [System.IO.Path]::GetTempFileName() + ".sql"
[System.IO.File]::WriteAllText($tempSqlFile, $sqlScript, [System.Text.Encoding]::UTF8)

Write-Host "`n执行清理操作..." -ForegroundColor Yellow

try {
    # 执行 SQL 脚本
    $result = & psql -h $dbHost -p $dbPort -U $dbUser -d $dbName -f $tempSqlFile 2>&1

    if ($LASTEXITCODE -eq 0) {
        Write-Host "`n✓ 清理成功！" -ForegroundColor Green
        Write-Host "`n清理结果:" -ForegroundColor Yellow
        $result | ForEach-Object { Write-Host "  $_" -ForegroundColor Gray }
    } else {
        Write-Host "`n✗ 清理失败！" -ForegroundColor Red
        Write-Host "错误信息:" -ForegroundColor Red
        $result | ForEach-Object { Write-Host "  $_" -ForegroundColor Red }
    }
} catch {
    Write-Host "`n✗ 执行失败: $_" -ForegroundColor Red
} finally {
    # 清理临时文件
    if (Test-Path $tempSqlFile) {
        Remove-Item $tempSqlFile -Force
    }
    # 清除密码环境变量
    Remove-Item Env:\PGPASSWORD -ErrorAction SilentlyContinue
}

Write-Host "`n" + ("=" * 80) -ForegroundColor Cyan
Write-Host "清理完成" -ForegroundColor Cyan
Write-Host "=" * 80 -ForegroundColor Cyan
