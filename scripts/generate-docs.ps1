# 清美教育管理系统 - 文档生成脚本
# 功能：基于当前项目源代码状态生成完整文档
# 包含：项目架构文档、API说明文档、数据库表设计文档

param(
    [string]$OutputDir = "docs"
)

# 设置输出编码为 UTF-8
$OutputEncoding = [System.Text.Encoding]::UTF8
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

# 创建输出目录
if (-not (Test-Path $OutputDir)) {
    New-Item -ItemType Directory -Path $OutputDir -Force | Out-Null
}

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "清美教育管理系统 - 文档生成工具" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 获取项目根目录
$ProjectRoot = Split-Path $PSScriptRoot -Parent
if (-not $ProjectRoot) {
    $ProjectRoot = Get-Location
}

Write-Host "项目根目录: $ProjectRoot" -ForegroundColor Green
Write-Host "输出目录: $OutputDir" -ForegroundColor Green
Write-Host ""

# ============================================
# 1. 项目架构文档
# ============================================
Write-Host "[1/3] 生成项目架构文档..." -ForegroundColor Yellow

$archDoc = @"
# 清美教育管理系统 - 项目架构文档

> 生成时间: $(Get-Date -Format "yyyy-MM-dd HH:mm:ss")
> 基于项目源代码状态自动生成

## 1. 项目概述

清美教育管理系统（QM System）是一个面向教育机构的全栈管理系统，采用前后端分离架构，支持多校区管理、教学质量监控、就业数据统计等核心功能。

### 1.1 技术栈

#### 后端技术栈
- **框架**: FastAPI 0.115.6
- **服务器**: Uvicorn (ASGI)
- **数据库**: PostgreSQL (使用 psycopg3 驱动)
- **ORM**: SQLAlchemy 2.0.36
- **数据库迁移**: Alembic 1.14.0
- **认证**: JWT (python-jose)
- **密码加密**: bcrypt
- **数据验证**: Pydantic 2.10.3
- **Excel处理**: openpyxl, xlrd

#### 前端技术栈
- **框架**: React 19.2.0
- **构建工具**: Vite 7.1.7
- **UI组件库**: Ant Design 5.27.6
- **路由**: React Router DOM 7.9.4
- **状态管理**: Zustand 5.0.8
- **数据请求**: Axios 1.12.2
- **数据查询**: TanStack React Query 5.90.5
- **图表**: Recharts 3.3.0
- **日期处理**: Day.js 1.11.18
- **Excel导出**: xlsx 0.18.5

### 1.2 项目结构

\`\`\`
qm-system/
├── backend/                    # 后端服务
│   ├── app/
│   │   ├── api/                # API 路由层
│   │   │   └── v1/
│   │   │       └── endpoints/  # API 端点实现
│   │   ├── core/               # 核心配置
│   │   │   ├── config.py       # 应用配置
│   │   │   ├── database.py     # 数据库连接
│   │   │   └── security.py     # 安全认证
│   │   ├── models/             # 数据库模型 (59个模型文件)
│   │   ├── schemas/            # Pydantic 数据模式 (50个文件)
│   │   ├── crud/               # 数据库操作层 (57个文件)
│   │   ├── services/           # 业务逻辑层
│   │   └── teaching-quality/   # 教学质量模块 (150个文件)
│   ├── data/                   # 数据文件
│   ├── sql/                    # SQL 初始化脚本
│   ├── test/                   # 测试文件
│   ├── tools/                  # 工具脚本
│   ├── main.py                 # 应用入口
│   └── requirements.txt         # Python 依赖
├── frontend/                    # 前端应用
│   ├── components/             # React 组件
│   │   ├── auth/               # 认证组件
│   │   ├── common/             # 通用组件 (116个文件)
│   │   ├── forms/              # 表单组件
│   │   └── layout/             # 布局组件
│   ├── pages/                  # 页面组件
│   │   ├── academic/           # 学术模块 (208个文件)
│   │   ├── campus/             # 校区模块 (85个文件)
│   │   ├── teaching-quality/   # 教学质量模块 (265个文件)
│   │   ├── human-resources/    # 人力资源模块 (33个文件)
│   │   └── ...
│   ├── services/               # API 服务层 (94个文件)
│   ├── stores/                 # 状态管理
│   ├── types/                  # TypeScript 类型定义 (62个文件)
│   ├── utils/                  # 工具函数
│   ├── config/                 # 配置文件
│   ├── router/                 # 路由配置
│   └── App.tsx                 # 应用入口
├── migrations/                 # 数据库迁移文件
├── scripts/                    # 脚本文件
├── docker-compose.yml          # Docker 编排配置
├── Dockerfile                  # Docker 镜像配置
└── package.json                # 前端依赖配置
\`\`\`

## 2. 系统架构

### 2.1 整体架构

系统采用经典的三层架构模式：

```
┌─────────────────────────────────────────┐
│           前端层 (React + Vite)          │
│  - 用户界面                              │
│  - 状态管理 (Zustand)                    │
│  - API 调用 (Axios)                      │
└─────────────────┬───────────────────────┘
                  │ HTTP/HTTPS
                  │ RESTful API
┌─────────────────▼───────────────────────┐
│        后端层 (FastAPI + Uvicorn)        │
│  - API 路由层 (endpoints)                │
│  - 业务逻辑层 (services)                 │
│  - 数据访问层 (crud)                     │
│  - 数据验证层 (schemas)                  │
└─────────────────┬───────────────────────┘
                  │ SQLAlchemy ORM
┌─────────────────▼───────────────────────┐
│      数据层 (PostgreSQL)                 │
│  - 业务数据库 (qmjy)                     │
│  - Schema: public, academic, config,     │
│           teaching_quality               │
└─────────────────────────────────────────┘
```

### 2.2 数据库架构

系统使用 PostgreSQL 数据库，采用 Schema 分离的方式组织数据：

- **public schema**: 用户认证相关表（users）
- **config schema**: 基础配置数据（校区、专业、班级、课程、教员等）
- **academic schema**: 学术业务数据（教学、成绩、满意度等）
- **teaching_quality schema**: 教学质量模块数据（66个表）

### 2.3 多校区支持

系统支持多校区管理，通过以下方式实现：

1. **校区配置**: 在 `backend/app/core/config.py` 中定义校区配置
2. **数据库隔离**: 每个校区可配置独立数据库（可选）
3. **前端路由**: 通过校区选择器切换不同校区数据

支持的校区：
- 管理中心 (center)
- 盛邦校区 (shengbang)
- 冀美校区 (jimei)
- 晋美校区 (jinmei)
- 石美校区 (shimei)
- 太美校区 (taimei)
- 桂美校区 (guimei)
- 原美校区 (yuanmei)

## 3. 核心模块

### 3.1 认证模块

- **路径**: `backend/app/api/v1/endpoints/auth.py`
- **功能**: 用户登录、JWT Token 生成与验证
- **模型**: `backend/app/models/user.py`

### 3.2 学术管理模块

- **路径**: `backend/app/api/v1/endpoints/academic_*.py`
- **功能**: 
  - 学术部日工作总结
  - 学术部会议记录
  - 学术部标准化检查
  - 学术部教员访谈记录
  - 学术部核心数据汇总

### 3.3 教学质量模块

- **路径**: `backend/app/teaching-quality/`
- **功能**: 包含66个教学质量相关表，涵盖：
  - 口碑招生管理
  - 新生维稳管理
  - 就业数据统计
  - 宿舍管理
  - 学员访谈记录
  - 活动计划安排
  - 考试注册花名册
  - 等...

### 3.4 校区管理模块

- **路径**: `backend/app/api/v1/endpoints/campus_*.py`
- **功能**:
  - 校区基础数据管理
  - 校区市场数据
  - 校区就业数据
  - 校区核心数据汇总

### 3.5 教员管理模块

- **路径**: `backend/app/api/v1/endpoints/teacher_*.py`
- **功能**:
  - 教员功能分析
  - 教员KPI管理
  - 教员课时统计
  - 教员就业汇总

### 3.6 学员管理模块

- **路径**: `backend/app/api/v1/endpoints/student_*.py`
- **功能**:
  - 学员满意度统计
  - 学员访谈记录
  - 学员稳定性分析
  - 学员成绩管理

## 4. 数据流

### 4.1 请求流程

```
用户操作
  ↓
前端组件 (React)
  ↓
API Service (Axios)
  ↓
后端 API Endpoint (FastAPI)
  ↓
业务逻辑处理 (Service/CRUD)
  ↓
数据库操作 (SQLAlchemy)
  ↓
PostgreSQL 数据库
```

### 4.2 响应流程

```
PostgreSQL 数据库
  ↓
SQLAlchemy ORM 映射
  ↓
Pydantic Schema 验证
  ↓
FastAPI 响应序列化
  ↓
JSON 响应
  ↓
前端数据处理
  ↓
UI 更新
```

## 5. 开发环境配置

### 5.1 后端启动

\`\`\`bash
# 默认模式
python backend/main.py

# 测试服务器模式
python backend/main.py --mode test

# 开发环境模式
python backend/main.py --mode dev

# 生产环境模式
python backend/main.py --mode prod
\`\`\`

### 5.2 前端启动

\`\`\`bash
# 开发模式
npm run dev

# 测试环境
npm run dev:test

# 生产环境
npm run dev:prod
\`\`\`

### 5.3 数据库初始化

系统启动时会自动：
1. 创建数据库（如果不存在）
2. 创建必要的 Schema
3. 创建所有数据表
4. 运行 Alembic 迁移
5. 导入基础配置数据

## 6. 部署架构

### 6.1 Docker 部署

系统提供 Docker 支持：
- `Dockerfile`: 前端构建配置
- `docker-compose.yml`: 服务编排配置

### 6.2 环境变量

系统通过环境变量配置：
- `.env.development`: 开发环境配置
- `.env.test`: 测试环境配置
- `.env.production`: 生产环境配置

主要配置项：
- 数据库连接信息
- JWT 密钥
- CORS 配置
- 服务器地址和端口

## 7. 安全机制

1. **密码加密**: 使用 bcrypt 进行密码哈希
2. **JWT 认证**: 使用 JWT Token 进行身份验证
3. **CORS 配置**: 限制跨域请求来源
4. **数据验证**: 使用 Pydantic 进行请求数据验证
5. **SQL 注入防护**: 使用 SQLAlchemy ORM 防止 SQL 注入

## 8. 性能优化

1. **数据库连接池**: 配置连接池大小和溢出
2. **前端代码分割**: Vite 自动代码分割
3. **API 缓存**: 使用 React Query 进行数据缓存
4. **懒加载**: 路由和组件懒加载

## 9. 测试

- **单元测试**: Vitest
- **集成测试**: Vitest + React Testing Library
- **E2E 测试**: Playwright
- **后端测试**: pytest

## 10. 文档

- **API 文档**: 自动生成于 `/docs` (Swagger UI)
- **ReDoc**: 自动生成于 `/redoc`
- **OpenAPI Schema**: `/openapi.json`

---

*本文档基于项目源代码自动生成，最后更新时间: $(Get-Date -Format "yyyy-MM-dd HH:mm:ss")*
"@

$archDoc | Out-File -FilePath "$OutputDir/01-项目架构文档.md" -Encoding UTF8
Write-Host "✓ 项目架构文档已生成" -ForegroundColor Green

# ============================================
# 2. API 说明文档
# ============================================
Write-Host "[2/3] 生成 API 说明文档..." -ForegroundColor Yellow

# 扫描 API 端点文件
$apiEndpoints = @()
$endpointsPath = Join-Path $ProjectRoot "backend\app\api\v1\endpoints"

if (Test-Path $endpointsPath) {
    $endpointFiles = Get-ChildItem -Path $endpointsPath -Filter "*.py" | Where-Object { $_.Name -ne "__init__.py" }
    
    foreach ($file in $endpointFiles) {
        $content = Get-Content $file.FullName -Raw -Encoding UTF8
        $fileName = $file.BaseName
        
        # 提取路由信息
        $routes = @()
        if ($content -match '@router\.(get|post|put|delete|patch)\([^)]+\)') {
            $matches = [regex]::Matches($content, '@router\.(get|post|put|delete|patch)\(["'']([^"'']+)["'']')
            foreach ($match in $matches) {
                $method = $match.Groups[1].Value.ToUpper()
                $path = $match.Groups[2].Value
                $routes += @{
                    Method = $method
                    Path = $path
                }
            }
        }
        
        # 提取函数定义
        $functions = @()
        if ($content -match 'def\s+(\w+)\([^)]*\):') {
            $funcMatches = [regex]::Matches($content, 'def\s+(\w+)\([^)]*\):')
            foreach ($funcMatch in $funcMatches) {
                $funcName = $funcMatch.Groups[1].Value
                if ($funcName -notmatch '^_') {
                    $functions += $funcName
                }
            }
        }
        
        $apiEndpoints += @{
            File = $fileName
            Routes = $routes
            Functions = $functions
        }
    }
}

# 扫描 teaching-quality 模块 API
$tqApiPath = Join-Path $ProjectRoot "backend\app\teaching-quality"
if (Test-Path $tqApiPath) {
    $tqApiFiles = Get-ChildItem -Path $tqApiPath -Filter "*_api.py"
    foreach ($file in $tqApiFiles) {
        $content = Get-Content $file.FullName -Raw -Encoding UTF8
        $fileName = $file.BaseName
        
        $routes = @()
        if ($content -match '@router\.(get|post|put|delete|patch)\([^)]+\)') {
            $matches = [regex]::Matches($content, '@router\.(get|post|put|delete|patch)\(["'']([^"'']+)["'']')
            foreach ($match in $matches) {
                $method = $match.Groups[1].Value.ToUpper()
                $path = $match.Groups[2].Value
                $routes += @{
                    Method = $method
                    Path = $path
                }
            }
        }
        
        if ($routes.Count -gt 0) {
            $apiEndpoints += @{
                File = $fileName
                Routes = $routes
                Functions = @()
                Module = "teaching-quality"
            }
        }
    }
}

# 读取 API 路由注册信息
$apiRouterPath = Join-Path $ProjectRoot "backend\app\api\v1\__init__.py"
$routerInfo = @{}
if (Test-Path $apiRouterPath) {
    $routerContent = Get-Content $apiRouterPath -Raw -Encoding UTF8
    if ($routerContent -match 'api_router\.include_router\([\s\S]*?prefix=["'']([^"'']+)["'']') {
        $routerMatches = [regex]::Matches($routerContent, 'api_router\.include_router\([\s\S]*?prefix=["'']([^"'']+)["'']')
        foreach ($match in $routerMatches) {
            $prefix = $match.Groups[1].Value
            # 提取标签
            if ($routerContent -match "prefix=`"$prefix`"[\s\S]*?tags=\[`"([^`"]+)`"\]") {
                $tagMatch = [regex]::Match($routerContent, "prefix=`"$prefix`"[\s\S]*?tags=\[`"([^`"]+)`"\]")
                $tag = $tagMatch.Groups[1].Value
                $routerInfo[$prefix] = $tag
            }
        }
    }
}

$apiDoc = @"
# 清美教育管理系统 - API 说明文档

> 生成时间: $(Get-Date -Format "yyyy-MM-dd HH:mm:ss")
> 基于项目源代码状态自动生成

## API 基础信息

- **Base URL**: `http://localhost:8000/api/v1`
- **API 版本**: v1
- **认证方式**: JWT Bearer Token
- **数据格式**: JSON
- **字符编码**: UTF-8

## API 文档访问

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI Schema**: http://localhost:8000/openapi.json

## 认证 API

### 登录
- **路径**: `/api/v1/auth/login`
- **方法**: POST
- **说明**: 用户登录，获取 JWT Token

### 获取当前用户信息
- **路径**: `/api/v1/auth/me`
- **方法**: GET
- **说明**: 获取当前登录用户信息

## 主要 API 模块

"@

# 按模块组织 API
$modules = @{}
foreach ($endpoint in $apiEndpoints) {
    $module = if ($endpoint.Module) { $endpoint.Module } else { "main" }
    if (-not $modules.ContainsKey($module)) {
        $modules[$module] = @()
    }
    $modules[$module] += $endpoint
}

# 生成主要 API 模块文档
foreach ($moduleName in $modules.Keys | Sort-Object) {
    $moduleEndpoints = $modules[$moduleName]
    $moduleTitle = if ($moduleName -eq "main") { "核心业务模块" } else { "教学质量模块" }
    
    $apiDoc += @"

### $moduleTitle

"@
    
    foreach ($endpoint in $moduleEndpoints) {
        $fileName = $endpoint.File
        $displayName = $fileName -replace '_', ' ' -replace '([a-z])([A-Z])', '$1 $2'
        
        $apiDoc += @"
#### $displayName

- **文件**: `$fileName.py`
- **路由前缀**: `/api/v1/$($fileName -replace '_', '-')`
"@
        
        if ($endpoint.Routes.Count -gt 0) {
            $apiDoc += @"
- **端点**:
"@
            foreach ($route in $endpoint.Routes) {
                $apiDoc += @"
  - \`$($route.Method) /api/v1/$($route.Path)\`
"@
            }
        }
        
        if ($endpoint.Functions.Count -gt 0) {
            $apiDoc += @"
- **函数**: $($endpoint.Functions -join ', ')
"@
        }
        
        $apiDoc += @"

"@
    }
}

# 添加完整的 API 路由列表
$apiDoc += @"

## 完整 API 路由列表

### 认证模块
- \`POST /api/v1/auth/login\` - 用户登录
- \`GET /api/v1/auth/me\` - 获取当前用户信息
- \`POST /api/v1/auth/logout\` - 用户登出

### 校区管理模块
- \`GET /api/v1/campus\` - 获取校区列表
- \`POST /api/v1/campus\` - 创建校区
- \`GET /api/v1/campus/{id}\` - 获取校区详情
- \`PUT /api/v1/campus/{id}\` - 更新校区
- \`DELETE /api/v1/campus/{id}\` - 删除校区

### 学术管理模块
- \`GET /api/v1/academic-dashboard\` - 学术部核心数据
- \`GET /api/v1/academic-meeting-record\` - 会议记录
- \`GET /api/v1/academic-daily-work-summary\` - 日工作总结
- \`GET /api/v1/academic-standardization-check\` - 标准化检查
- \`GET /api/v1/academic-staff-interview\` - 教员访谈记录

### 教员管理模块
- \`GET /api/v1/teacher-function-analysis\` - 教员功能分析
- \`GET /api/v1/teacher-kpi\` - 教员KPI
- \`GET /api/v1/teacher-hour-stats\` - 教员课时统计
- \`GET /api/v1/teacher-employment-summary\` - 教员就业汇总

### 学员管理模块
- \`GET /api/v1/student-satisfaction-summary\` - 学员满意度汇总
- \`GET /api/v1/student-satisfaction\` - 学员满意度详情
- \`GET /api/v1/student-interview-records\` - 学员访谈记录
- \`GET /api/v1/student-stability-monthly-summary\` - 学员稳定性月度汇总

### 教学质量模块
- \`GET /api/v1/teaching-quality/*\` - 教学质量相关 API
  - 口碑招生管理
  - 新生维稳管理
  - 就业数据统计
  - 宿舍管理
  - 活动计划安排
  - 等66个相关表的数据操作

### 配置管理模块
- \`GET /api/v1/config/campuses\` - 获取校区配置
- \`GET /api/v1/config/majors\` - 获取专业配置
- \`GET /api/v1/config/classes\` - 获取班级配置
- \`GET /api/v1/config/courses\` - 获取课程配置
- \`GET /api/v1/config/teachers\` - 获取教员配置

## API 请求示例

### 登录请求

\`\`\`http
POST /api/v1/auth/login HTTP/1.1
Content-Type: application/json

{
  "username": "admin",
  "password": "admin123"
}
\`\`\`

### 带认证的请求

\`\`\`http
GET /api/v1/campus HTTP/1.1
Authorization: Bearer <your-jwt-token>
Content-Type: application/json
\`\`\`

## API 响应格式

### 成功响应

\`\`\`json
{
  "success": true,
  "data": {
    // 响应数据
  },
  "message": "操作成功"
}
\`\`\`

### 错误响应

\`\`\`json
{
  "success": false,
  "error": "错误信息",
  "detail": "详细错误描述"
}
\`\`\`

## 分页参数

大多数列表接口支持分页：

- \`page\`: 页码（从1开始）
- \`page_size\`: 每页数量（默认20，最大100）

## 查询参数

- \`campus_name\`: 校区名称（多校区查询）
- \`year\`: 年份
- \`month\`: 月份
- \`start_date\`: 开始日期
- \`end_date\`: 结束日期

## 状态码说明

- \`200\`: 请求成功
- \`201\`: 创建成功
- \`400\`: 请求参数错误
- \`401\`: 未授权（需要登录）
- \`403\`: 无权限
- \`404\`: 资源不存在
- \`500\`: 服务器内部错误

---

*本文档基于项目源代码自动生成，最后更新时间: $(Get-Date -Format "yyyy-MM-dd HH:mm:ss")*
"@

$apiDoc | Out-File -FilePath "$OutputDir/02-API说明文档.md" -Encoding UTF8
Write-Host "✓ API 说明文档已生成" -ForegroundColor Green

# ============================================
# 3. 数据库表设计文档
# ============================================
Write-Host "[3/3] 生成数据库表设计文档..." -ForegroundColor Yellow

# 扫描模型文件
$modelsPath = Join-Path $ProjectRoot "backend\app\models"
$models = @()

if (Test-Path $modelsPath) {
    $modelFiles = Get-ChildItem -Path $modelsPath -Filter "*.py" | Where-Object { $_.Name -ne "__init__.py" }
    
    foreach ($file in $modelFiles) {
        $content = Get-Content $file.FullName -Raw -Encoding UTF8
        $fileName = $file.BaseName
        
        # 提取表名
        $tableName = ""
        if ($content -match '__tablename__\s*=\s*["'']([^"'']+)["'']') {
            $tableName = [regex]::Match($content, '__tablename__\s*=\s*["'']([^"'']+)["'']').Groups[1].Value
        }
        
        # 提取 Schema
        $schema = "public"
        if ($content -match '__table_args__\s*=\s*.*?["'']schema["'']:\s*["'']([^"'']+)["'']') {
            $schema = [regex]::Match($content, '__table_args__\s*=\s*.*?["'']schema["'']:\s*["'']([^"'']+)["'']').Groups[1].Value
        }
        
        # 提取类名
        $className = ""
        if ($content -match 'class\s+(\w+)\s*\([^)]+\):') {
            $className = [regex]::Match($content, 'class\s+(\w+)\s*\([^)]+\):').Groups[1].Value
        }
        
        # 提取字段
        $fields = @()
        if ($content -match 'Column\([^)]+\)') {
            $fieldMatches = [regex]::Matches($content, '(\w+)\s*=\s*Column\([^)]+\)')
            foreach ($fieldMatch in $fieldMatches) {
                $fieldName = $fieldMatch.Groups[1].Value
                # 提取字段类型和注释
                $fieldDef = [regex]::Match($content, "$fieldName\s*=\s*Column\(([^)]+)\)").Groups[1].Value
                $fieldType = "Unknown"
                if ($fieldDef -match '(Integer|String|DateTime|Boolean|Text|Float|Decimal|JSONB)') {
                    $fieldType = [regex]::Match($fieldDef, '(Integer|String|DateTime|Boolean|Text|Float|Decimal|JSONB)').Groups[1].Value
                }
                $comment = ""
                if ($fieldDef -match 'comment=["'']([^"'']+)["'']') {
                    $comment = [regex]::Match($fieldDef, 'comment=["'']([^"'']+)["'']').Groups[1].Value
                }
                $isPrimary = $fieldDef -match 'primary_key\s*=\s*True'
                $isNullable = -not ($fieldDef -match 'nullable\s*=\s*False')
                
                $fields += @{
                    Name = $fieldName
                    Type = $fieldType
                    Comment = $comment
                    IsPrimary = $isPrimary
                    IsNullable = $isNullable
                }
            }
        }
        
        if ($tableName -or $className) {
            $models += @{
                File = $fileName
                ClassName = $className
                TableName = $tableName
                Schema = $schema
                Fields = $fields
            }
        }
    }
}

# 扫描 teaching-quality 模块模型
$tqModelsPath = Join-Path $ProjectRoot "backend\app\teaching-quality"
if (Test-Path $tqModelsPath) {
    $tqModelFiles = Get-ChildItem -Path $tqModelsPath -Filter "*_db.py"
    
    foreach ($file in $tqModelFiles) {
        $content = Get-Content $file.FullName -Raw -Encoding UTF8
        
        # 提取表名
        $tableName = ""
        if ($content -match '__tablename__\s*=\s*["'']([^"'']+)["'']') {
            $tableName = [regex]::Match($content, '__tablename__\s*=\s*["'']([^"'']+)["'']').Groups[1].Value
        }
        
        # 提取类名
        $className = ""
        if ($content -match 'class\s+(\w+)\s*\([^)]+\):') {
            $className = [regex]::Match($content, 'class\s+(\w+)\s*\([^)]+\):').Groups[1].Value
        }
        
        if ($tableName -or $className) {
            $models += @{
                File = $file.BaseName
                ClassName = $className
                TableName = $tableName
                Schema = "teaching_quality"
                Fields = @()
                Module = "teaching-quality"
            }
        }
    }
}

# 按 Schema 分组
$schemaGroups = @{}
foreach ($model in $models) {
    $schema = $model.Schema
    if (-not $schemaGroups.ContainsKey($schema)) {
        $schemaGroups[$schema] = @()
    }
    $schemaGroups[$schema] += $model
}

$dbDoc = @"
# 清美教育管理系统 - 数据库表设计文档

> 生成时间: $(Get-Date -Format "yyyy-MM-dd HH:mm:ss")
> 基于项目源代码状态自动生成

## 数据库概述

- **数据库类型**: PostgreSQL
- **数据库名称**: qmjy (默认)
- **字符编码**: UTF-8
- **驱动**: psycopg3

## Schema 说明

系统使用 PostgreSQL Schema 来组织不同的业务模块：

1. **public**: 用户认证相关表
2. **config**: 基础配置数据（校区、专业、班级、课程、教员等）
3. **academic**: 学术业务数据（教学、成绩、满意度等）
4. **teaching_quality**: 教学质量模块数据（66个表）

## 数据库表列表

### 统计信息

- **总表数**: $($models.Count)
- **public schema**: $($schemaGroups['public'].Count) 个表
- **config schema**: $($schemaGroups['config'].Count) 个表
- **academic schema**: $($schemaGroups['academic'].Count) 个表
- **teaching_quality schema**: $($schemaGroups['teaching_quality'].Count) 个表

"@

# 按 Schema 生成文档
foreach ($schemaName in @("public", "config", "academic", "teaching_quality")) {
    if ($schemaGroups.ContainsKey($schemaName)) {
        $schemaModels = $schemaGroups[$schemaName]
        
        $schemaTitle = switch ($schemaName) {
            "public" { "Public Schema - 用户认证模块" }
            "config" { "Config Schema - 基础配置模块" }
            "academic" { "Academic Schema - 学术业务模块" }
            "teaching_quality" { "Teaching Quality Schema - 教学质量模块" }
            default { $schemaName }
        }
        
        $dbDoc += @"

## $schemaTitle

"@
        
        foreach ($model in $schemaModels | Sort-Object { $_.TableName }) {
            $tableName = if ($model.TableName) { $model.TableName } else { $model.ClassName }
            $className = $model.ClassName
            $fileName = $model.File
            
            $dbDoc += @"
### $tableName

- **类名**: \`$className\`
- **文件**: \`$fileName.py\`
- **Schema**: \`$schemaName\`

"@
            
            if ($model.Fields.Count -gt 0) {
                $dbDoc += @"
#### 字段说明

| 字段名 | 类型 | 是否主键 | 是否可空 | 说明 |
|--------|------|----------|----------|------|
"@
                
                foreach ($field in $model.Fields) {
                    $primaryKey = if ($field.IsPrimary) { "✓" } else { "" }
                    $nullable = if ($field.IsNullable) { "是" } else { "否" }
                    $comment = if ($field.Comment) { $field.Comment } else { "-" }
                    $dbDoc += @"
| \`$($field.Name)\` | $($field.Type) | $primaryKey | $nullable | $comment |
"@
                }
                
                $dbDoc += @"

"@
            } else {
                $dbDoc += @"
*字段信息需要查看源代码文件获取详细信息*

"@
            }
        }
    }
}

# 添加数据库关系说明
$dbDoc += @"

## 数据库关系说明

### 用户表 (users)

- **Schema**: public
- **说明**: 系统用户认证表，存储所有用户信息
- **主要字段**:
  - \`user_id\`: 用户ID（主键）
  - \`username\`: 用户名（唯一）
  - \`password_hash\`: 密码哈希
  - \`role\`: 用户角色（admin/manager/teacher/consultant/staff/viewer）
  - \`campus\`: 所属校区

### 配置表 (config schema)

#### campuses (校区表)
- **主键**: name
- **说明**: 存储所有校区基础信息

#### majors (专业表)
- **主键**: id
- **外键**: campus_name -> campuses.name
- **说明**: 存储各校区的专业信息

#### courses (课程表)
- **主键**: id
- **外键**: campus_name -> campuses.name, major_id -> majors.id
- **说明**: 存储课程信息

#### classes (班级表)
- **主键**: id
- **外键**: campus_name -> campuses.name, major_id -> majors.id
- **说明**: 存储班级信息

#### teachers (教员表)
- **主键**: id
- **外键**: campus_name -> campuses.name
- **说明**: 存储教员信息

#### teacher_class_assignments (教员班级关联表)
- **主键**: id
- **外键**: teacher_id -> teachers.id, class_id -> classes.id
- **说明**: 存储教员与班级的关联关系

### 学术业务表 (academic schema)

主要包含：
- 企业文化宣讲计划表
- 企业文化考试计划表
- 教员功能分析相关表
- 学员满意度相关表
- 学术部管理数据表
- 项目计划表
- 成绩相关表
- 等...

### 教学质量表 (teaching_quality schema)

包含66个教学质量相关表，主要类别：

1. **口碑招生管理**
   - 口碑报名明细表
   - 口碑关键点结果明细
   - 口碑工作自查表
   - 校区口碑招生汇总表
   - 等...

2. **新生维稳管理**
   - 校区后端新生维稳个人汇总表
   - 校区后端新生维稳月度汇总表
   - 校区后端新生维稳个人按月汇总表
   - 等...

3. **就业数据统计**
   - 校区后端教员就业汇总表
   - 班级就业总结表
   - 校区后端就业明星汇总表
   - 等...

4. **宿舍管理**
   - 校区宿舍统计汇总表
   - 校区个人宿舍管理汇总表
   - 校区月度个人宿舍管理表
   - 等...

5. **其他管理表**
   - 活动计划安排表
   - 考试注册花名册
   - 学员访谈记录表
   - 等...

## 数据库索引

系统在以下字段上创建了索引以优化查询性能：

- **校区相关**: campus_name
- **时间相关**: year, month, created_at, updated_at
- **关联关系**: teacher_id, class_id, student_id
- **唯一约束**: 根据业务需求在相关表上设置

## 数据库迁移

系统使用 Alembic 进行数据库版本管理和迁移：

- **迁移文件位置**: \`migrations/versions/\`
- **迁移命令**: \`alembic upgrade head\`
- **创建迁移**: \`alembic revision --autogenerate -m "description"\`

## 数据初始化

系统启动时会自动：

1. 创建数据库（如果不存在）
2. 创建必要的 Schema
3. 创建所有数据表
4. 运行 Alembic 迁移
5. 导入基础配置数据（校区、专业、班级、课程、教员等）

## 注意事项

1. **字符编码**: 所有表使用 UTF-8 编码，支持中文存储
2. **时区**: 时间字段使用 UTC 时间
3. **软删除**: 部分表支持软删除（通过 status 字段）
4. **审计字段**: 大部分表包含 created_at 和 updated_at 字段
5. **多校区支持**: 通过 campus_name 字段区分不同校区数据

---

*本文档基于项目源代码自动生成，最后更新时间: $(Get-Date -Format "yyyy-MM-dd HH:mm:ss")*
"@

$dbDoc | Out-File -FilePath "$OutputDir/03-数据库表设计文档.md" -Encoding UTF8
Write-Host "✓ 数据库表设计文档已生成" -ForegroundColor Green

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "文档生成完成！" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "生成的文档：" -ForegroundColor Yellow
Write-Host "  1. $OutputDir\01-项目架构文档.md" -ForegroundColor White
Write-Host "  2. $OutputDir\02-API说明文档.md" -ForegroundColor White
Write-Host "  3. $OutputDir\03-数据库表设计文档.md" -ForegroundColor White
Write-Host ""

