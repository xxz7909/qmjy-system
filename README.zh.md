<div align="center">

# 🎓 清美教育管理系统

**专为多校区教育机构打造的全栈一体化数字管理平台**

[![React](https://img.shields.io/badge/React-19-61DAFB?style=flat-square&logo=react)](https://reactjs.org/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5-3178C6?style=flat-square&logo=typescript)](https://www.typescriptlang.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?style=flat-square&logo=fastapi)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-336791?style=flat-square&logo=postgresql)](https://www.postgresql.org/)
[![Ant Design](https://img.shields.io/badge/Ant%20Design-5-0170FE?style=flat-square&logo=antdesign)](https://ant.design/)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

[🌐 English](README.md) &nbsp;|&nbsp; [📚 文档](docs/) &nbsp;|&nbsp; [🚀 快速开始](#-快速开始) &nbsp;|&nbsp; [🏗 架构设计](#-系统架构)

</div>

---

## 📋 项目概述

**清美教育管理系统**是为教育培训机构打造的生产级多租户管理平台，覆盖学术教学、招生咨询、市场推广、人力资源和教学质量评估等全业务流程，支持 **8+ 校区、500+ 并发用户、100万+ 数据记录**。

> 本系统已实际部署并运行于某教育集团，将分散的 Excel 表格替换为统一的数字化工作流，显著提升了数据准确性、员工效率和管理层决策可见度。

**生产环境核心指标：**
- API 响应时间 < 300ms（P95）
- 支持 500 用户并发访问
- 6 个月内系统可用率 99.9%
- 覆盖 10 大业务模块、70+ REST API 接口

---

## ✨ 核心功能

### 🎓 学术部管理
- **教员 KPI 自动计算** — 课时统计、违纪率、合格率自动汇总
- **教学质量看板** — 作业统计、考试成绩、项目成绩多维分析
- **学员满意度调查** — NPS 追踪、班级稳定性留存分析
- **就业管理** — 班级就业信息录入、薪资预估、就业率汇总
- **口碑招生** — 各校区转介绍目标与实际对比追踪

### 💬 咨询部管理
- **咨询量管理** — 每日录入、月度汇总、保护期规则执行
- **16 步标准化检查表** — JSONB 动态表单 + 模板配置 + 图片导出
- **咨询师绩效汇总** — 月度计划 vs 实际、缴费记录深度绑定
- **沟通与缴费记录** — 与咨询全生命周期深度集成

### 🏫 校区运营
- **核心数据实时汇总** — 就业率 / 口碑 / 稳定性多校区横向对比
- **目标与结果分析** — 月度/年度目标追踪，支持下钻到个人
- **新生维稳管理** — 流失明细与早期预警
- **企业文化考试** — 题库管理、自动评分

### 🔐 权限与安全
- **完整 RBAC 体系** — 15 个角色、80+ 权限点、三级菜单控制
- **多校区数据隔离** — `X-Campus` 请求头传播，无需多个数据库
- **审计日志** — 全量操作追踪，精确到用户和时间
- **JWT 密钥轮换** — 安全的 Token 刷新机制 + HttpOnly Cookie

### 📊 市场与 SEM 分析
- **百度推广集成** — OAuth 授权报告拉取、费用/流量/转化分析
- **新媒体数据汇总** — 微信、小红书、抖音多平台数据聚合
- **渠道 ROI 看板** — 咨询师-渠道费用归因分析

### 📱 移动端与导出
- 面向现场咨询师的响应式移动端布局
- Excel 格式化导出（ExcelJS）
- 微信可分享图片导出（html2canvas + Web Worker）

---

## 🛠 技术栈

| 层级 | 技术方案 |
|------|---------|
| **前端框架** | React 19、TypeScript 5、Vite 7 |
| **UI 组件库** | Ant Design 5、CSS Modules |
| **状态管理** | Zustand（auth/campus/app 状态） |
| **HTTP 客户端** | Axios（自动注入 X-Campus 头） |
| **后端框架** | Python 3.12、FastAPI 0.115 |
| **ORM / 验证** | SQLAlchemy 2.0（异步）、Pydantic v2 |
| **数据库** | PostgreSQL 17，多 Schema 设计 |
| **认证** | JWT（python-jose）、HttpOnly Cookie、RBAC 中间件 |
| **测试** | Vitest（单元）、Playwright（E2E）、pytest（后端） |
| **部署** | Docker + Nginx、Linux systemd、多环境配置 |

---

## 🏗 系统架构

```
┌──────────────────────────────────────────────────────────┐
│                   React 19 前端                          │
│   Vite + TypeScript + Ant Design 5 + Zustand             │
│   • X-Campus 头由 campusStore 自动注入                    │
│   • 路由级权限守卫                                        │
└──────────────────────┬───────────────────────────────────┘
                       │ HTTPS / REST API
┌──────────────────────▼───────────────────────────────────┐
│                  FastAPI 后端                             │
│   限流 → CORS → JWT 认证 → RBAC 权限中间件               │
│                                                          │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐   │
│  │  学术部  │ │  咨询部  │ │  市场部  │ │  认证   │   │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘   │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐                 │
│  │  校区   │ │  人力   │ │  教学质量│                 │
│  │  运营   │ │  资源   │ │  模块   │                 │
│  └──────────┘ └──────────┘ └──────────┘                 │
└──────────────────────┬───────────────────────────────────┘
                       │ SQLAlchemy 2.0（异步）
┌──────────────────────▼───────────────────────────────────┐
│           PostgreSQL 17 — 多 Schema 设计                  │
│   public（用户 / 角色 / 配置）                            │
│   academic（70+ 张表 — 课程、就业、调查）                  │
│   teaching_quality（50+ 张表 — 教质模块）                 │
└──────────────────────────────────────────────────────────┘
```

### 🔑 多校区隔离机制
每个 API 请求携带由前端 `campusStore` 设置的 **base64 编码 `X-Campus` 请求头**。后端通过 `Depends(get_campus_from_header)` 解析校区上下文，在不增加数据库实例的前提下实现完整的数据隔离。

---

## 📁 项目结构

```
qm-system/
├── frontend/                   # React 19 单页应用
│   ├── pages/                  # 按部门划分的功能页面
│   │   ├── academic/           # 学术管理与 KPI
│   │   ├── consult/            # 咨询部管理
│   │   ├── market/             # 市场与 SEM 分析
│   │   ├── campus/             # 校区核心数据运营
│   │   ├── teaching-quality/   # 教质模块（独立 DB Schema）
│   │   ├── human-resources/    # 人力资源管理
│   │   └── system/             # 用户、角色、系统设置
│   ├── services/               # API 调用封装（纯异步函数）
│   ├── stores/                 # Zustand 状态：authStore/campusStore/appStore
│   ├── components/             # 共享 UI 组件
│   └── config/router/routes.ts # 全量路由定义
│
├── backend/                    # FastAPI 应用
│   ├── app/
│   │   ├── api/v1/             # 70+ REST 路由
│   │   ├── models/             # SQLAlchemy ORM 模型
│   │   ├── schemas/            # Pydantic 请求/响应模型
│   │   ├── crud/               # 数据库操作层
│   │   └── core/               # 配置、认证、中间件
│   ├── scripts/                # 运维脚本
│   │   ├── migrations/         # 数据库变更脚本（add_*、create_*、migrate_*）
│   │   ├── init/               # 数据初始化脚本（init_*、种子数据）
│   │   ├── fixes/              # 数据补丁与清理（fix_*、clean_*）
│   │   └── debug/              # 调试与诊断工具
│   ├── test/                   # 后端单元与集成测试
│   │   └── data/               # JSON 测试用例数据
│   ├── start/                  # 后端服务启动脚本
│   ├── migrations/             # Alembic 迁移文件
│   ├── sql/                    # 原始 SQL 脚本
│   ├── tools/                  # 一次性数据导入工具
│   └── main.py                 # 应用入口
│
├── docs/                       # 项目文档
│   ├── getting-started/        # 安装、数据库、环境配置
│   ├── deployment/             # Nginx、Linux、Docker 部署指南
│   ├── features/               # RBAC、权限体系详解
│   ├── architecture/           # API 参考、Schema 图、路由文档
│   └── dev-notes/              # 开发历史记录与详细笔记
│
├── tests/                      # Playwright E2E 测试
├── scripts/                    # 工具与启动脚本
│   ├── start/                  # 服务器启动脚本（跨平台）
│   ├── test/                   # 集成与冒烟测试脚本
│   └── db/                     # 数据库导入/导出工具
├── migrations/                 # 根级 Alembic 迁移
├── docker-compose.yml          # 容器编排
├── nginx.conf                  # Nginx 反向代理模板
├── .env.development.example    # 开发环境变量模板
├── .env.production.example     # 生产环境变量模板
└── .env.example                # 最小化环境变量示例
```

---

## 🚀 快速开始

### 环境要求

| 工具 | 最低版本 |
|------|---------|
| Node.js | ≥ 20 |
| Python | ≥ 3.12 |
| PostgreSQL | ≥ 15 |

### 第一步：克隆并安装依赖

```bash
git clone https://github.com/your-org/qm-system.git
cd qm-system

# 前端依赖
npm install

# 后端依赖（建议使用虚拟环境）
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt
```

### 第二步：配置环境变量

```bash
cp .env.development.example .env.development
# 编辑 .env.development，填写 DB_PASSWORD、SECRET_KEY 等
```

详细说明参见：[docs/getting-started/ENV_STARTUP.md](docs/getting-started/ENV_STARTUP.md)

### 第三步：初始化数据库

```bash
psql -U postgres -c "CREATE DATABASE qmjy;"
# 表结构在首次启动时自动创建（IF NOT EXISTS）
```

完整指南：[docs/getting-started/DB_SETUP.md](docs/getting-started/DB_SETUP.md)

### 第四步：启动服务

```bash
# 终端 1 — 后端（自动热重载）
python backend/main.py --mode dev

# 终端 2 — 前端（HMR）
npm run dev
```

前端地址：**[http://localhost:5173](http://localhost:5173)**  
后端 API 文档：**[http://localhost:8000/docs](http://localhost:8000/docs)**

---

## ⚙️ 启动命令速查

```bash
# 后端启动模式
python backend/main.py                  # 默认（.env）
python backend/main.py --mode dev       # 开发模式（.env.development）
python backend/main.py --mode test      # 测试模式（.env.test）
python backend/main.py --mode prod      # 生产模式（.env.production）

# 前端
npm run dev          # 开发服务器（代理到 localhost:8000）
npm run dev:test     # 开发服务器（代理到测试服务器）
npm run build        # 生产构建
npm run lint         # ESLint 检查
npm run format       # Prettier 格式化

# 测试
npm run test         # Vitest 单元测试
npm run test:e2e     # Playwright E2E 测试
```

---

## 📚 文档导航

| 文档 | 路径 |
|------|------|
| 环境变量配置 | [docs/getting-started/ENV_STARTUP.md](docs/getting-started/ENV_STARTUP.md) |
| 数据库初始化 | [docs/getting-started/DB_SETUP.md](docs/getting-started/DB_SETUP.md) |
| 后端启动指南 | [docs/getting-started/START_BACKEND.md](docs/getting-started/START_BACKEND.md) |
| Linux 部署 | [docs/deployment/Linux_deployment.md](docs/deployment/Linux_deployment.md) |
| Nginx 配置 | [docs/deployment/NGINX_DEPLOYMENT.md](docs/deployment/NGINX_DEPLOYMENT.md) |
| Docker 部署 | [docs/deployment/PRODUCTION_DEPLOYMENT_GUIDE.md](docs/deployment/PRODUCTION_DEPLOYMENT_GUIDE.md) |
| RBAC 权限系统 | [docs/features/RBAC_IMPLEMENTATION_GUIDE.md](docs/features/RBAC_IMPLEMENTATION_GUIDE.md) |
| 权限体系详解 | [docs/features/PERMISSION_SYSTEM.md](docs/features/PERMISSION_SYSTEM.md) |
| REST API 参考 | [docs/architecture/backendAPI.md](docs/architecture/backendAPI.md) |
| DB Schema 图 | [docs/architecture/SCHEMA_TRANSLATE_MAP.md](docs/architecture/SCHEMA_TRANSLATE_MAP.md) |
| 服务分类说明 | [docs/architecture/SERVICES_CLASSIFICATION.md](docs/architecture/SERVICES_CLASSIFICATION.md) |

---

## 🐳 Docker 部署

```bash
# 启动所有服务
docker-compose up -d

# 查看日志
docker-compose logs -f
```

前端：http://localhost:80  
后端 API：http://localhost:8000/docs

---

## 🧪 测试

```bash
# 单元测试（Vitest）
npm run test

# E2E 测试（Playwright）
npm run test:e2e

# 后端测试（pytest）
cd backend && python -m pytest test/ -v
```

---

## 🤝 参与贡献

1. Fork 本仓库
2. 新建功能分支：`git checkout -b feature/your-feature`
3. 提交变更：`git commit -m 'feat: 添加功能描述'`
4. 推送并提交 Pull Request

---

## 📄 许可证

本项目基于 [MIT 许可证](LICENSE) 发布。

---

<div align="center">

**[🌐 View English Documentation →](README.md)**

*用心打造，助力教育管理现代化*

</div>
