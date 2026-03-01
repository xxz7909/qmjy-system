# 数据库导入导出工具

用于导出和导入PostgreSQL数据库所有schema下的所有表数据，替代Navicat等收费工具。

## 功能特性

- ✅ 自动导出所有schema下的所有表数据
- ✅ 导出为JSON格式，便于查看和编辑
- ✅ 支持日期时间、Decimal等特殊类型的序列化
- ✅ 按schema组织目录结构
- ✅ 支持增量导入（跳过已存在记录）
- ✅ 支持清空后导入（可选）
- ✅ 支持空数据库自动创建schema与表（基于JSON推断列类型）

## 使用方法

### 导出数据

```bash
# 使用默认输出目录（scripts/db/export_data）
python scripts/db/export.py

# 指定输出目录
python scripts/db/export.py --output-dir /path/to/export

# 只导出指定的schema
python scripts/db/export.py --schema public config
```

导出后的目录结构：
```
export_data/
└── 20240101_120000/
    ├── _metadata.json          # 导出元信息
    ├── public/
    │   ├── users.json
    │   └── user_sessions.json
    ├── config/
    │   ├── campuses.json
    │   ├── majors.json
    │   └── ...
    ├── academic/
    │   ├── ...
    └── teaching_quality/
        └── ...
```

### 导入数据

```bash
# 基本导入（主键冲突时更新记录）
python scripts/db/import.py scripts/db/export_data/20240101_120000

# 清空现有数据后导入（危险操作，请谨慎使用）
python scripts/db/import.py scripts/db/export_data/20240101_120000 --clear

# 只导入指定的schema
python scripts/db/import.py scripts/db/export_data/20240101_120000 --schema public config

# 主键冲突时跳过（不更新）
python scripts/db/import.py scripts/db/export_data/20240101_120000 --conflict skip
```

## 注意事项

1. **备份数据**：导入前请务必备份数据库，特别是使用 `--clear` 选项时
2. **外键约束**：导入时如果遇到外键约束错误，可能需要按依赖顺序导入，或者先导入基础数据
3. **主键冲突**：默认会执行更新（`upsert`），可用 `--conflict skip` 跳过
4. **自动建表**：当目标数据库为空时，会根据JSON字段推断列类型并创建表（不含主键/索引/外键）
4. **编码问题**：所有文件使用UTF-8编码，确保数据库连接也使用UTF-8

## 环境要求

- Python 3.7+
- SQLAlchemy
- psycopg3 (PostgreSQL驱动)
- 数据库连接配置在 `backend/app/core/config.py` 中

## 故障排除

### 连接数据库失败
检查 `backend/app/core/config.py` 中的数据库配置，或设置环境变量：
- `DB_HOST`
- `DB_PORT`
- `DB_USER`
- `DB_PASSWORD`
- `DB_NAME`

### 导入时外键约束错误
如果遇到外键约束错误，可以：
1. 先导入基础数据（如config schema）
2. 再导入业务数据
3. 使用 `--schema` 参数分步导入

### 日期时间格式错误
确保导出的JSON文件中的日期时间格式为ISO格式（如 `2024-01-01T12:00:00`）

