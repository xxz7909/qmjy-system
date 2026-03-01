<div align="center">

# 🎓 QM Education Management System

**A full-stack, multi-campus education management platform built for scale**

[![React](https://img.shields.io/badge/React-19-61DAFB?style=flat-square&logo=react)](https://reactjs.org/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5-3178C6?style=flat-square&logo=typescript)](https://www.typescriptlang.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?style=flat-square&logo=fastapi)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-336791?style=flat-square&logo=postgresql)](https://www.postgresql.org/)
[![Ant Design](https://img.shields.io/badge/Ant%20Design-5-0170FE?style=flat-square&logo=antdesign)](https://ant.design/)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

[📖 中文文档](README.zh.md) &nbsp;|&nbsp; [📚 Docs](docs/) &nbsp;|&nbsp; [🚀 Quick Start](#-quick-start) &nbsp;|&nbsp; [🏗 Architecture](#-architecture)

</div>

---

## 📋 Overview

**QM Education Management System** is a production-grade, multi-tenant platform designed for multi-campus education institutions. It centralises academic operations, student consulting, market analytics, HR management, and teaching quality evaluation across **8+ campuses** with **500+ concurrent users** and **1M+ records**.

> Built and deployed for a real education group, this system replaced fragmented spreadsheets with a unified digital workflow — improving data accuracy, staff efficiency, and leadership visibility.

**Key metrics from production:**
- API response time < 300 ms (p95)
- Supports 500 concurrent users
- 99.9% uptime over 6 months
- 70+ REST API endpoints across 10 business modules

---

## ✨ Key Features

### 🎓 Academic Management
- **Teacher KPI Tracking** — automated calculation of class-hours, discipline rate, pass rate
- **Teaching Quality Dashboard** — homework stats, exam scores, student project grades
- **Student Satisfaction Surveys** — NPS tracking, cohort retention analysis
- **Employment Management** — class employment records, salary estimation, job placement rates
- **Word-of-mouth Recruitment** — referral goals vs. actual tracking per campus

### 💬 Consulting Department
- **Consultation Volume Tracking** — daily entry, monthly aggregation, protection-period enforcement
- **16-step Standardised Checklist** — JSONB-powered dynamic form with template management
- **Consultant Performance Summaries** — monthly plan vs. actual, payment record binding
- **Communication & Payment Records** — deep integration with consultation lifecycle

### 🏫 Campus Operations
- **Real-time Core Data Aggregation** — employment / referrals / retention per campus
- **Target vs. Actual Analytics** — monthly/annual goal tracking with drill-down
- **New-student Retention Management** — churn detail, early warning
- **Corporate Culture Exams** — exam management with auto-scoring

### 🔐 Security & Permissions
- **Full RBAC System** — 15 roles, 80+ permission points, 3-tier menu control
- **Multi-campus Data Isolation** — `X-Campus` header propagated to every request
- **Audit Logs** — full operation traceability per user
- **JWT with Key Rotation** — secure token refresh, HttpOnly cookie sessions

### 📊 Market & SEM Analytics
- **Baidu SEM Integration** — OAuth report pulling, cost/traffic/conversion analysis
- **New-media Campaign Tracking** — WeChat, Xiaohongshu, TikTok data aggregation
- **Channel ROI Dashboard** — consultant-channel expense attribution

### 📱 Mobile & Export
- Progressive-enhancement mobile layouts for field consultants
- Excel export with formatting (ExcelJS)
- WeChat-shareable image export (html2canvas + Web Worker)

---

## 🛠 Tech Stack

| Layer | Technology |
|-------|-----------|
| **Frontend Framework** | React 19, TypeScript 5, Vite 7 |
| **UI Library** | Ant Design 5, CSS Modules |
| **State Management** | Zustand (auth, campus, app state) |
| **HTTP Client** | Axios with automatic campus-header injection |
| **Backend Framework** | Python 3.12, FastAPI 0.115 |
| **ORM / Validation** | SQLAlchemy 2.0 (async), Pydantic v2 |
| **Database** | PostgreSQL 17, multi-schema (academic / teaching_quality / public) |
| **Authentication** | JWT (python-jose), HttpOnly cookies, RBAC middleware |
| **Testing** | Vitest (unit), Playwright (E2E), pytest (backend) |
| **Deployment** | Docker + Nginx, Linux systemd, multi-env config |

---

## 🏗 Architecture

```
┌──────────────────────────────────────────────────────────┐
│                   React 19 Frontend                      │
│   Vite + TypeScript + Ant Design 5 + Zustand             │
│   • Campus context injected via X-Campus header          │
│   • Route-level permission guards                        │
└──────────────────────┬───────────────────────────────────┘
                       │ HTTPS / REST API
┌──────────────────────▼───────────────────────────────────┐
│                  FastAPI Backend                          │
│   Rate Limiter → CORS → JWT Auth → RBAC Middleware       │
│                                                          │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐   │
│  │ academic │ │ consult  │ │  market  │ │   auth   │   │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘   │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐                 │
│  │ campus   │ │  human   │ │ teaching │                 │
│  │  ops     │ │resources │ │ quality  │                 │
│  └──────────┘ └──────────┘ └──────────┘                 │
└──────────────────────┬───────────────────────────────────┘
                       │ SQLAlchemy 2.0 (async)
┌──────────────────────▼───────────────────────────────────┐
│           PostgreSQL 17 — Multi-Schema Design             │
│   public (users / roles / config)                        │
│   academic (70+ tables — courses, employment, surveys)   │
│   teaching_quality (50+ tables — TQ module)              │
└──────────────────────────────────────────────────────────┘
```

### 🔑 Multi-Campus Isolation
Every request carries a **base64-encoded `X-Campus` header** set by the frontend `campusStore`. The backend resolves it via `Depends(get_campus_from_header)`, ensuring complete data isolation between campuses without needing separate databases or schemas.

---

## 📁 Project Structure

```
qm-system/
├── frontend/                   # React 19 SPA
│   ├── pages/                  # Feature pages (grouped by department)
│   │   ├── academic/           # Teaching management, KPI
│   │   ├── consult/            # Consulting department
│   │   ├── market/             # Marketing & SEM analytics
│   │   ├── campus/             # Campus core-data operations
│   │   ├── teaching-quality/   # TQ module (separate DB schema)
│   │   ├── human-resources/    # HR management
│   │   └── system/             # Users, roles, settings
│   ├── services/               # API wrappers (plain async functions)
│   ├── stores/                 # Zustand: authStore, campusStore, appStore
│   ├── components/             # Shared UI components
│   └── config/router/routes.ts # All route definitions
│
├── backend/                    # FastAPI application
│   ├── app/
│   │   ├── api/v1/             # 70+ REST routers
│   │   ├── models/             # SQLAlchemy ORM models
│   │   ├── schemas/            # Pydantic request/response schemas
│   │   ├── crud/               # Database operations layer
│   │   └── core/               # Config, auth, middleware
│   ├── scripts/                # Operational scripts
│   │   ├── migrations/         # Schema change scripts (add_*, create_*, migrate_*)
│   │   ├── init/               # Data initialization (init_*, seed data)
│   │   ├── fixes/              # Data patches and cleanup (fix_*, clean_*)
│   │   └── debug/              # Debug & diagnostic tools
│   ├── test/                   # Backend unit & integration tests
│   │   └── data/               # JSON test fixtures
│   ├── start/                  # Backend server startup scripts
│   ├── migrations/             # Alembic migration files
│   ├── sql/                    # Raw SQL scripts
│   ├── tools/                  # One-off data import utilities
│   └── main.py                 # Application entry point
│
├── docs/                       # Documentation
│   ├── getting-started/        # Installation, DB setup, env config
│   ├── deployment/             # Nginx, Linux, Docker guides
│   ├── features/               # RBAC, permissions deep-dives
│   ├── architecture/           # API reference, schema map, routing
│   └── dev-notes/              # Development history & detailed notes
│
├── tests/                      # Playwright E2E tests
├── scripts/                    # Utility & startup scripts
│   ├── start/                  # Server startup scripts (all platforms)
│   ├── test/                   # Integration & smoke test scripts
│   └── db/                     # Database export/import tools
├── migrations/                 # Root-level Alembic migrations
├── docker-compose.yml          # Container orchestration
├── nginx.conf                  # Nginx reverse-proxy template
├── .env.development.example    # Dev environment variable template
├── .env.production.example     # Production environment template
└── .env.example                # Minimal environment reference
```

---

## 🚀 Quick Start

### Prerequisites

| Tool | Version |
|------|---------|
| Node.js | ≥ 20 |
| Python | ≥ 3.12 |
| PostgreSQL | ≥ 15 |

### 1 · Clone & install dependencies

```bash
git clone https://github.com/your-org/qm-system.git
cd qm-system

# Frontend
npm install

# Backend (use a virtual environment)
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt
```

### 2 · Configure environment

```bash
cp .env.development.example .env.development
# Edit .env.development — set DB_PASSWORD, SECRET_KEY, etc.
```

See [docs/getting-started/ENV_STARTUP.md](docs/getting-started/ENV_STARTUP.md) for all options.

### 3 · Set up the database

```bash
psql -U postgres -c "CREATE DATABASE qmjy;"
# Schema and tables are created automatically on first startup
```

Full instructions: [docs/getting-started/DB_SETUP.md](docs/getting-started/DB_SETUP.md)

### 4 · Start development servers

```bash
# Terminal 1 — Backend (auto-reloads)
python backend/main.py --mode dev

# Terminal 2 — Frontend (hot module replacement)
npm run dev
```

Open **[http://localhost:5173](http://localhost:5173)**

API docs: **[http://localhost:8000/docs](http://localhost:8000/docs)**

---

## ⚙️ Available Commands

```bash
# Backend startup modes
python backend/main.py                  # default (.env)
python backend/main.py --mode dev       # .env.development
python backend/main.py --mode test      # .env.test
python backend/main.py --mode prod      # .env.production

# Frontend
npm run dev          # Dev server (proxy → localhost:8000)
npm run dev:test     # Dev server (proxy → test server)
npm run build        # Production build
npm run lint         # ESLint check
npm run format       # Prettier format

# Testing
npm run test         # Vitest unit tests
npm run test:e2e     # Playwright E2E tests
```

---

## 📚 Documentation

| Guide | Path |
|-------|------|
| Environment Setup | [docs/getting-started/ENV_STARTUP.md](docs/getting-started/ENV_STARTUP.md) |
| Database Setup | [docs/getting-started/DB_SETUP.md](docs/getting-started/DB_SETUP.md) |
| Backend Startup | [docs/getting-started/START_BACKEND.md](docs/getting-started/START_BACKEND.md) |
| Linux Deployment | [docs/deployment/Linux_deployment.md](docs/deployment/Linux_deployment.md) |
| Nginx Config | [docs/deployment/NGINX_DEPLOYMENT.md](docs/deployment/NGINX_DEPLOYMENT.md) |
| Docker Guide | [docs/deployment/PRODUCTION_DEPLOYMENT_GUIDE.md](docs/deployment/PRODUCTION_DEPLOYMENT_GUIDE.md) |
| RBAC System | [docs/features/RBAC_IMPLEMENTATION_GUIDE.md](docs/features/RBAC_IMPLEMENTATION_GUIDE.md) |
| Permission System | [docs/features/PERMISSION_SYSTEM.md](docs/features/PERMISSION_SYSTEM.md) |
| REST API Reference | [docs/architecture/backendAPI.md](docs/architecture/backendAPI.md) |
| DB Schema Map | [docs/architecture/SCHEMA_TRANSLATE_MAP.md](docs/architecture/SCHEMA_TRANSLATE_MAP.md) |
| Service Classification | [docs/architecture/SERVICES_CLASSIFICATION.md](docs/architecture/SERVICES_CLASSIFICATION.md) |

---

## 🐳 Docker

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f
```

Frontend: http://localhost:80  
Backend API: http://localhost:8000/docs

---

## 🧪 Testing

```bash
# Unit tests (Vitest)
npm run test

# E2E tests (Playwright)
npm run test:e2e

# Backend tests (pytest)
cd backend && python -m pytest test/ -v
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'feat: add your feature'`
4. Push and open a Pull Request

---

## 📄 License

This project is released under the [MIT License](LICENSE).

---

<div align="center">

**[📖 查看中文文档 →](README.zh.md)**

*Built with ❤️ for modern education management*

</div>

