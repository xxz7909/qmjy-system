# 文档目录说明

`docs/` 用于记录清美教育管理系统（QM System）的使用指引、数据口径与页面索引。  
本目录的内容以 **当前仓库** 为准：前端位于 `frontend/`（React + Vite + Ant Design + Zustand），后端示例位于 `backend/`（FastAPI + SQLModel 草稿），实际生产数据多数仍通过浏览器 `localStorage` 或 mock 服务模拟。以下信息帮助你快速定位资料。

## 1. 仓库概览

```
qm-system/
├── frontend/            # 主要的 React + TS 前端工程
│   ├── pages/           # 业务页面（academic、campus、teaching-quality...）
│   ├── services/        # mock 服务 + 本地适配器
│   ├── stores/          # Zustand 全局状态
│   └── types/           # 领域模型定义
├── backend/             # FastAPI 草稿，尚未接入
├── docs/                # 当前目录
├── scripts/             # 工具脚本（例如 ROUTES 生成器）
└── ...                  # 其它配置文件
```

## 2. 常用开发命令

在仓库根目录执行：

```bash
# 安装依赖
npm install

# 启动前端（默认 http://localhost:5173）
npm run dev

# 生产构建
npm run build
npm run preview
```

如果需要运行 FastAPI 草稿：

```bash
cd backend
pip install -r requirements.txt  # 如需
uvicorn app.main:app --reload
```

> 目前主要数据仍来自前端 mock/localStorage，后端仅作占位。

## 3. 文档矩阵

| 文件 | 用途 |
| ---- | ---- |
| `url.md` | 整理项目内可访问的核心页面以及如何通过 `ROUTES.md` 查询完整列表 |
| `数据关系.md` | 说明各数据表之间的读取/写入关系（例如“校区层级”与“管理中心”之间如何同步） |
| `数据计算方式与关系.md` | 汇总关键指标的计算口径与依赖字段 |
| `TODO.md` | 历史遗留任务/需求池 |

其余文档若不存在，表示已被合并或废弃。

## 4. 当前状态与约定

- **数据来源**  
  - 管理中心多数页面读取“校区层级”页面写入的 localStorage 数据；文档中会注明对应 key。  
  - 后端 API TODO，所有新增需求优先实现前端/本地逻辑。

- **路由索引**  
  - 运行 `npm run generate:routes`（或参考根目录 `ROUTES.md`）即可获取最新的 300+ 页面映射。

- **命名规范**  
  - 组件/页面使用 `PascalCase.tsx`。  
  - 服务/工具使用 `camelCase.ts`。  
  - localStorage key 统一在 `services` 或 `shared/*Bridge.ts` 里集中声明。

- **协作建议**  
  1. 修改校区数据 -> 优先更新对应“校区·xxx”页面。  
  2. 管理中心只读页（如核心数据汇总、就业汇总）通过适配器自动同步。  
  3. 提 PR/提交前务必 `npm run lint` 确保无 eslint 报错。

## 5. 后续补充

如果需要新增文档，请保持以下格式：

1. 说明数据源、localStorage key、依赖关系；
2. 标注页面路径、路由；
3. 若仍为草稿，注明 TODO，避免再次产生“过时文档”。

欢迎随时补充或在 `TODO.md` 中记录新的文档需求。***
