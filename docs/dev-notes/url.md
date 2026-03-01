# 常用页面 URL 索引

> 完整 300+ 页面映射请查看仓库根目录的 `ROUTES.md`（由 `npm run generate:routes` 自动生成）。  
> 本文仅列出经常需要访问的入口，默认基准域名为 `http://localhost:5173`，部署到内网后替换为真实域名/IP 即可。

## 1. 管理中心（Academic / Mgnt）

| 模块 | 说明 | URL |
| ---- | ---- | --- |
| 核心业务整页 | 懒加载学术部所有分块 | `/academic/mgnt/AcademicCoreBusinessSummaryAll` |
| 1. 核心数据汇总 | 读取校区层级的 `campus_core_summary_data` | `/academic/mgnt/1-core-summary` |
| 2. 就业汇总 | 聚合“校区层级 · 就业目标与结果” | `/academic/mgnt/2-employment-summary` |
| 校区层级整合 | Tab 形式展示 1~13 个子模块 | `/academic/mgnt/campus-level/AllCampusLevelPages` |

## 2. 校区 · 学术部核心数据

| 模块 | 说明 | URL |
| ---- | ---- | --- |
| 1. 校区核心数据汇总 | 维护在校生/班级等基础信息 | `/academic/campus/01-core-data/1-core-data-summary/AllCampusCoreBusiness` |
| 2. 校区就业目标与结果 | 班级就业信息录入、测试数据生成 | `/academic/campus/01-core-data/2-campus-employment-goals-results/campusClassEmploymentInfo` |
| 班级就业总结（校区） | 读取 `class_employment_summary_data` | `/academic/campus/02-stu-employment/5-camps-class-employment-detail/class-employment-summary` |

## 3. 教质部（A-teaching-quality）

| 模块 | 说明 | URL |
| ---- | ---- | --- |
| 校区索引页 | 盛邦校区主要报表集合 | `/A-teaching-quality/A-campus/02-dormitory-summary` |
| 班级就业档案 | 后端学员就业班级汇总表 | `/A-teaching-quality/A-campus/03-01class-employment-summary` |
| 管理中心索引 | 旧版教质部管理中心 | `/A-teaching-quality/management-center` |

## 4. 其他高频页面

| 模块 | 说明 | URL |
| ---- | ---- | --- |
| 班级就业信息表（总入口） | `/campus/class-employment-info` |
| 班主任就业汇总（教质部） | `/campus/teacher-employment-summary` |
| 市场日投放 | `/market/MarketDaily` |
| 咨询登记 | `/consulting/ConsultingRegister` |

## 5. 快速检索更多路由

1. 打开 `ROUTES.md`，通过浏览器搜索页面标题、目录或关键字；
2. 需要最新列表时运行：
   ```bash
   npm run generate:routes
   cat ROUTES.md
   ```
3. 若页面路径与实际 URL 不符，可直接查找对应的 `frontend/pages/**/index.tsx` 或非 `index.tsx` 文件，URL 一般与目录层级一致。

> 访问 404 的页面通常意味着组件仍是占位符或尚未接入数据，请在 `docs/TODO.md` 或 issue 中登记后再开发。***

