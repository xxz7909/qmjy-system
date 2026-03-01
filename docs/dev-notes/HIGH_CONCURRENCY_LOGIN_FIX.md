# 清美教育管理系统 - 高并发登录问题解决方案

## 问题描述

当用户数量增多时，部分用户无法登录，出现以下症状：
- 登录请求超时
- 数据库连接失败
- 502 Bad Gateway 错误
- 系统响应缓慢

## 根本原因分析

### 1. 数据库连接池耗尽
**问题**：默认连接池配置过小，无法支撑高并发场景。

**当前配置**：
```python
# 开发环境
DB_POOL_SIZE=10          # 连接池大小
DB_MAX_OVERFLOW=20       # 最大溢出连接数
# 实际最大连接数 = 10 + 20 = 30

# 生产环境
DB_POOL_SIZE=20          # 连接池大小
DB_MAX_OVERFLOW=40       # 最大溢出连接数
# 实际最大连接数 = 20 + 40 = 60
```

**问题分析**：
- 每个 API 请求需要一个数据库连接
- 如果请求处理时间长（如复杂查询），连接会被长时间占用
- 当并发请求数超过连接池大小时，新请求会等待或失败
- PostgreSQL 默认最大连接数为 100，容易达到上限

### 2. 连接泄漏
**问题**：部分代码未正确关闭数据库连接，导致连接泄漏。

**常见场景**：
```python
# 错误示例：未使用 try-finally
def bad_example():
    db = SessionLocal()
    result = db.query(User).all()
    return result  # 如果这里抛出异常，db.close() 不会执行

# 正确示例：使用 try-finally
def good_example():
    db = SessionLocal()
    try:
        result = db.query(User).all()
        return result
    finally:
        db.close()
```

### 3. 长时间持有连接
**问题**：某些 API 执行时间过长，长时间占用数据库连接。

**常见场景**：
- 复杂的多表关联查询
- 大量数据的批量导入/导出
- 未优化的 N+1 查询问题

### 4. PostgreSQL 连接数限制
**问题**：PostgreSQL 默认最大连接数为 100，多个应用实例会快速耗尽。

**计算示例**：
- 3 个后端实例 × 60 连接 = 180 连接（超过默认限制）
- 加上管理工具、备份任务等，连接数更多

---

## 解决方案

### 方案 1：优化数据库连接池配置（立即生效）

#### 1.1 调整连接池大小
根据实际并发量和服务器资源调整连接池配置。

**计算公式**：
```
连接池大小 = (核心数 × 2) + 有效磁盘数
最大连接数 = 连接池大小 × 应用实例数 × 1.5
```

**推荐配置**：

**开发环境** (`.env`):
```bash
# 开发环境：单实例，较小连接池
DB_POOL_SIZE=10
DB_MAX_OVERFLOW=20
DB_POOL_RECYCLE=3600
```

**测试环境** (`.env.test`):
```bash
# 测试环境：模拟生产，中等连接池
DB_POOL_SIZE=15
DB_MAX_OVERFLOW=30
DB_POOL_RECYCLE=3600
```

**生产环境** (`.env.production`):
```bash
# 生产环境：多实例，大连接池
DB_POOL_SIZE=30
DB_MAX_OVERFLOW=60
DB_POOL_RECYCLE=1800  # 30分钟回收连接
```

#### 1.2 启用连接池预检查
确保连接池配置中启用了 `pool_pre_ping`，自动检测并移除失效连接。

**backend/app/core/database.py**:
```python
engine = create_engine(
    settings.DATABASE_URL,
    pool_size=settings.DB_POOL_SIZE,
    max_overflow=settings.DB_MAX_OVERFLOW,
    pool_recycle=settings.DB_POOL_RECYCLE,
    pool_pre_ping=True,  # ✅ 已启用
    echo=settings.DEBUG,
)
```

#### 1.3 增加 PostgreSQL 最大连接数
修改 PostgreSQL 配置，增加最大连接数。

```bash
# 编辑 PostgreSQL 配置文件
sudo nano /etc/postgresql/14/main/postgresql.conf

# 修改以下配置
max_connections = 200  # 默认 100，增加到 200

# 重启 PostgreSQL
sudo temctl restart postgresql
```

**注意**：增加连接数会增加内存消耗，确保服务器有足够内存。

---

### 方案 2：优化代码，防止连接泄漏（长期优化）

#### 2.1 使用依赖注入（推荐）
FastAPI 的依赖注入会自动管理连接生命周期。

**正确示例**：
```python
from fastapi import Depends
from app.core.database import get_db

@router.get("/users")
async def get_users(db: Session = Depends(get_db)):
    # db 会在请求结束后自动关闭
    users = db.query(User).all()
    return users
```

#### 2.2 手动管理连接（必须使用 try-finally）
如果必须手动创建连接，务必使用 `try-finally` 确保连接关闭。

**正确示例**：
```python
def manual_db_operation():
    db = SessionLocal()
    try:
        result = db.query(User).all()
        db.commit()
        return result
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()  # 确保连接关闭
```

#### 2.3 使用上下文管理器
创建上下文管理器，自动管理连接。

```python
from contextlib import contextmanager

@contextmanager
def get_db_context():
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()

# 使用示例
def some_operation():
    with get_db_context() as db:
        users = db.query(User).all()
        return users
```

#### 2.4 检查现有代码中的连接泄漏
使用以下命令查找可能的连接泄漏：

```bash
# 查找未使用 Depends(get_db) 的数据库操作
grep -r "SessionLocal()" backend/app --include="*.py"

# 查找未使用 try-finally 的数据库操作
grep -r "SessionLocal()" backend/app --include="*.py" -A 10 | grep -v "finally"
```

---

### 方案 3：优化慢查询（性能优化）

#### 3.1 添加数据库索引
为常用查询字段添加索引，减少查询时间。

```sql
-- 用户表索引
CREATE INDEX IF NOT EXISTS idx_users_username ON public.users(username);
CREATE INDEX IF NOT EXISTS idx_users_email ON public.users(email);
CREATE INDEX IF NOT EXISTS idx_users_campus ON public.users(campus);
CREATE INDEX IF NOT EXISTS idx_users_role ON public.users(role);

-- 学生表索引
CREATE INDEX IF NOT EXISTS idx_students_class_name ON academic.s(class_name);
CREATE INDEX IF NOT EXISTS idx_students_campus ON academic.students(campus_name);

-- 教师表索引
CREATE INDEX IF NOT EXISTS idx_teachers_campus ON config.teachers(campus_name);
CREATE INDEX IF NOT EXISTS idx_teachers_name ON config.teachers(name);
```

#### 3.2 优化 N+1 查询问题
使用 `joinedload` 或 `selectinload` 预加载关联数据。

**错误示例（N+1 查询）**：
```python
# 查询所有班级
classes = db.query(Class).all()
# 对每个班级查询学生（N+1 查询）
for cls in classes:
    students = db.query(Student).filter(Student.class_id == cls.id).all()
```

**正确示例（使用 joinedload）**：
```python
from sqlalchemy.orm import joinedload

# 一次查询获取班级和学生
classes = db.query(Class).options(joinedload(Class.students)).all()
for cls in classes:
    students = cls.students  # 不会触发额外查询
```

#### 3.3 使用分页查询
避免一次性加载大量数据。

```python
from fastapi import Query

@router.get("/users")
async def get_users(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    offset = (page - 1) * page_size
    users = db.query(User).offset(offset).limit(page_size).all()
    total = db.query(User).count()
    return {
        "data": users,
        "total": total,
        "page": page,
        "page_size": page_size
    }
```

---

### 方案 4：使用连接池监控（运维监控）

#### 4.1 添加连接I 端点监控连接池状态。

**backend/app/api/v1/endpoints/health.py**:
```python
from fastapi import APIRouter
from app.core.database import engine

router = APIRouter()

@router.get("/pool-status")
async def get_pool_status():
    """获取数据库连接池状态"""
    pool = engine.pool
    return {
        "pool_size": pool.size(),
        "checked_in": pool.checkedin(),
        "checked_out": pool.checkedout(),
        "overflow": pool.overflow(),
        "total_connections": pool.size() + pool.overflow(),
        "max_overine.pool._max_overflow,
    }
```

#### 4.2 使用 PostgreSQL 监控连接
查看当前数据库连接状态。

```sql
-- 查看当前所有连接
SELECT
    pid,
    usename,
    application_name,
    client_addr,
    state,
    query,
    state_change
FROM pg_stat_activity
WHERE datname = 'qmjy'
ORDER BY state_change DESC;

-- 查看连接数统计
SELECT
    state,
    COUNT(*) as count
FROM pg_stat_activity
WHERE datname = 'qmjy'
GROUP BY state;

-- 查看长时间运行的查询
SELECT
    pid,
    now() - query_start AS duration,
    query
FROM pg_stat_activity
WHERE state = 'active'
AND now() - query_start > interval '5 seconds'
ORDER BY duration DESC;
```

#### 4.3 设置连接超时告警
使用监控工具（如 Prometheus + Grafana）监控连接池状态。

```python
# 示例：使用 prometheus_client
from prometheus_client import Gauge

db_pool_size = Gauge('db_pool_size', 'Database connection pool size')
db_pool_checked_out = Gauge('db_pool_checked_out', 'Database connections checked out')

def update_pool_metrics():
    pool = engine.pool
    db_pool_size.set(pool.size())
    db_pool_checked_out.set(pool.checkedout())
```

---

### 方案 5：使用连接池中间件（高级方案）

#### 5.1 使用 PgBouncer 连接池
PgBouncer 是一个轻量级的 PostgreSQL 连接池中间件。

**安装 PgBouncer**:nsudo apt install pgbouncer
```

**配置 PgBouncer** (`/etc/pgbouncer/pgbouncer.ini`):
```ini
[databases]
qmjy = host=localhost port=5432 dbname=qmjy

[pgbouncer]
listen_addr = 127.0.0.1
listen_port = 6432
auth_type = md5
auth_file = /etc/pgbouncer/userlist.txt
pool_mode = transaction
max_client_conn = 1000
default_pool_size = 50
```

**修改应用配置**:
```bash
# .env.production
DB_HOST=localhost
DB_PORT=6432  # 连接到 PgBouncer 而不是直接连接 PostgreSQL
```

**优点**：
- 支持更多并发连接（1000+）
- 连接复用，减少 PostgreSQL 负载
- 透明代理，应用无需修改代码

---

## 实施步骤

### 第一阶段：立即生效（1小时内）

1. **调整环境变量配置**
   ```bash
   # 编辑 .env.productino .env.production

   # 修改以下配置
   DB_POOL_SIZE=30
   DB_MAX_OVERFLOW=60
   DB_POOL_RECYCLE=1800
   ```

2. **增加 PostgreSQL 最大连接数**
   ```bash
   sudo nano /etc/postgresql/14/main/postgresql.conf
   # max_connections = 200

   sudo systemctl restart postgresql
   ```

3. **重启后端服务**
   ```bash
   sudo systemctl restart qm-backend
   ```

### 第二阶段：代码优化（1-2天）

1. **检查并修复连接泄漏**
   - 使用 grep 查找 `SessionLocal()` 使用
   - 确保所有手动创建的连接都使用 `try-finally`
   - 优先使用 `Depends(get_db)` 依赖注入

2. **添加数据库索引**
   - 分析慢查询日志
   - 为常用查询字段添加索引

3. **优化 N+1 查询**
   - 使用 `joinedload` 预加载关联数据
   - 使用分页查询避免大量数据加载

### 第三阶段：监控和告警（1周）

1. **添加连接池监控端点**
   - 实现 `/api/v1/health/pool-status` 端点
   - 集成到监控系统

2. **设置告警规则**
   - 连接池使用率 > 80% 时告警
   - 长时间运行的查询告警

3. **定期审查**
   - 每周查看连接池使用情况
   - 分析慢查询日志

---

## 验证方法

### 1. 压力测试
使用 Apache Bench 或 Locust 进行压力测试。

```bash
# 使用 Apache Bench 测试登录接口
ab -n 1000 -c 100 -p login.json -T application/json http://localhost:8000/api/v1/auth/login

# login.json 内容
# {"username": "admin", "password": "admin123"}
```

### 2. 监控连接池状态
```bash
# 实时监控连接池
watch -n 1 'curl -s http://localhost:8000/api/v1/health/pool-status | jq'
```

### 3. 监控 PostgreSQL 连接
```sql
-- 实时监控连接数
SELECT COUNT(*) FROM pg_stat_activity WHERE datname = 'qmjy';
```

---

## 预期效果

### 优化前
- 最大并发用户数：30-50
- 登录成功率：70-80%
- 平均响应时间：2-5秒
- 连接池耗尽频率：每小时 5-10 次

### 优化后
- 最大并发用户数：200-300
- 登录成功率：99%+
- 平均响应时间：< 500ms
- 连接池耗尽频率：几乎不发生

---

## 常见问题

### Q1: 增加连接池大小会增加内存消耗吗？
**A**: 是的。每个连接大约占用 5-10MB 内存。增加 100 个连接大约需要 500MB-1GB 内存。确保服务器有足够内存。

### Q2: 为什么不直接设置无限大的连接池？
**A**:
- PostgreSQL 有最大连接数限制
- 过多连接会增加上下文切换开销
- 内存消耗增加
- 应该根据实际并发量合理配置

### Q3: 如何判断连接池大小是否合适？
**A**: 监控以下指标：
- 连接池使用率 < 80%
- 很少出现连接等待
- 响应时间稳定

### Q4: PgBouncer 和应用连接池有什么区别？
**A**:
- **应用连接池**：每个应用实例独立管理连接
- **PgBouncer**：所有应用实例共享连接池，更高效

### Q5: 如何快速定位连接泄漏？
**A**:
1. 查看连接池监控，观察 `checked_out` 是否持续增长
2. 查看 PostgreSQL 连接，找到长时间 idle 的连接
3. 检查对应的代码，确认是否正确关闭连接

---

## 总结

高并发登录问题的根本原因是**数据库连接池配置不足**和**连接泄漏**。通过以下措施可以彻底解决：

1. **立即生效**：调整连接池配置，增加 PostgreSQL 最大连接数
2. **长期优化**：修复连接泄漏，优化慢查询
3. **持续监控**：添加连接池监控，设置告警

建议按照实施步骤逐步优化，先解决燃眉之急，再进行长期优化。

---

**文档版本**: 1.0
**更新日期**: 2026-01-15
**维护人员**: 系统管理员
