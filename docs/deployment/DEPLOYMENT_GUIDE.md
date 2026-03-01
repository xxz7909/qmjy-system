# 清美教育管理系统 - 部署指南

## 目录
- [环境要求](#环境要求)
- [环境配置](#环境配置)
- [数据库设置](#数据库设置)
- [后端部署](#后端部署)
- [前端部署](#前端部署)
- [生产环境部署](#生产环境部署)
- [常见问题](#常见问题)

---

## 环境要求

### 系统要求
- **操作系统**: Ubuntu 20.04+ / CentOS 7+ / Windows 10+
- **Python**: 3.12+
- **Node.js**: 18+
- **PostgreSQL**: 14+
- **内存**: 最低 4GB，推荐 8GB+
- **磁盘**: 最低 20GB 可用空间

### 软件依赖
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install -y python3.12 python3.12-venv python3-pip postgresql postgresql-contrib nodejs npm

# CentOS/RHEL
sudo yum install -y python3.12 python3-pip postgresql-server postgresql-contrib nodejs npm
```

---

## 环境配置

### 1. 开发环境 (.env)
用于本地开发和测试，**关闭强制认证**，方便调试。

```bash
# 应用配置
APP_ENV=development
DEBUG=True

# 数据库配置
DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASSWORD=1234
DB_NAME=qmjy

# 数据库连接池（开发环境较小）
DB_POOL_SIZE=10
DB_MAX_OVERFLOW=20

# JWT配置（开发环境使用简单密钥）
SECRET_KEY=dev-secret-key-change-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=480

# 认证配置（开发环境关闭强制认证）
REQUIRE_AUTH=False

# 日志配置
LOG_LEVEL=DEBUG
```

### 2. 测试环境 (.env.test)
用于测试服务器，**启用认证**，模拟生产环境。

```bash
# 应用配置
APP_ENV=test
DEBUG=True

# 数据库配置（使用独立测试数据库）
DB_NAME=qmjy_test

# 数据库连接池（测试环境适中）
DB_POOL_SIZE=15
DB_MAX_OVERFLOW=30

# 认证配置（测试环境启用认证）
REQUIRE_AUTH=True

# 日志配置
LOG_LEVEL=INFO
```

### 3. 生产环境 (.env.production)
用于生产服务器，**强制认证**，最高安全性。

```bash
# 应用配置
APP_ENV=production
DEBUG=False

# 数据库配置（使用专用数据库用户）
DB_USER=qm_app_user
DB_PASSWORD=CHANGE_THIS_PASSWORD_IN_PRODUCTION

# 数据库连接池（生产环境增大连接池）
DB_POOL_SIZE=20
DB_MAX_OVERFLOW=40

# JWT配置（生产环境必须使用强密钥）
SECRET_KEY=XG6U5mt0-9rK5f5mabP7_GfP8tPd1LoB0hmkTj0NyvI

# 认证配置（生产环境强制认证）
REQUIRE_AUTH=True

# 限流配置（生产环境更严格）
RATE_LIMIT_REQUESTS=500

# 日志配置
LOG_LEVEL=WARNING
LOG_RETENTION=30 days

# 安全配置
DISABLE_API_DOCS=1
```

---

## 数据库设置

### 1. 创建数据库用户

#### 开发环境（使用 postgres 超级用户）
```sql
-- 开发环境直接使用 postgres 用户，无需额外配置
-- 设置 postgres 用户密码
ALTER USER postgres WITH PASSWORD '1234';
```

#### 生产环境（创建专用应用用户）
```sql
-- 连接到 PostgreSQL
sudo -u postgres psql

-- 创建应用用户（只读写权限，无超级用户权限）
CREATE USER qm_app_user WITH PASSWORD 'your_secure_password_here';

-- 创建数据库
CREATE DATABASE qmjy OWNER qm_app_user ENCODING 'UTF8';

-- 授予权限
GRANT ALL PRIVILEGES ON DATABASE qmjy TO qm_app_user;

-- 连接到 qmjy 数据库
\c qmjy

-- 授予 schema 权限
GRANT ALL ON SCHEMA public TO qm_app_user;
GRANT ALL ON SCHEMA academic TO qm_app_user;
GRANT ALL ON SCHEMA teaching_quality TO qm_app_user;

-- 授予所有表的权限
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO qp_user;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA academic TO qm_app_user;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA teaching_quality TO qm_app_user;

-- 授予序列权限
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO qm_app_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA academic TO qm_app_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA teaching_quality TO qm_app_user;

-- 设置默认权限（未来创建的表自动授权）
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO qm_app_user;
ALTER DEFAULT PRIVILEGES IN SCHEMA academic GRANT ALL ON TABLES TO qm_app_user;
ALTER DEFAULT PRIVILEGES IN SCHEMA teaching_quality GRANT ALL ON TABLES TO qm_app_user;
```

### 2. 创建只读用户（用于报表和分析）
```sql
-- 创建只读用户
CREATE USER qm_readonly_user WITH PASSWORD 'readonly_password_here';

-- 授予连接权限
GRANT CONNECT ON DATABASE qmjy TO qm_readonly_user;

-- 授予 schema 使用权限
GRANT USAGE ON SCHEMA public TO qm_readonly_user;
GRANT USAGE ON SCHEMA academic TO qm_readonly_user;
GRANT USAGE ON SCHEMA teaching_quality TO qm_readonly_user;

-- 授予只读权限
GRANT SELECT ON ALL TABLES IN SCHEMA public TO qm_readonly_user;
GRANT SELECT ON ALL TABLES IN SCHEMA academic TO qm_readonly_user;
GRANT SELECT ON ALL TABLES IN SCHEMA teaching_quality TO qm_readonly_user;

-- 设置默认只读权限
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO qm_readonly_user;
ALTER DEFAULT PRIVILEGES IN SCHEMA academic GRANT SELECT ON TABLES TO qm_readonly_user;
ALTER DEFAULT PRIVILEGES IN SCHEMA teaching_quality GRANT SELECT ON TABLES TO qm_readonly_user;
```

### 3. 创建备份用户（用于数据库备份）
```sql
-- 创建备份用户
CREATE USER qm_backup_user WITH PASSWORD 'backup_password_here';

-- 授予备份权限
GRANT CONNECT ON DATABASE qmjy TO qm_backup_user;
ALTER USER qm_backup_user WITH REPLICATION;

-- 授予只读权限（备份需要读取所有数据）
GRANT USAGE ON SCHEMA public TO qm_backup_user;
GRANT USAGE ON SCHEMA academic TO qm_backup_user;
GRANT USAGE ON SCHEMA teaching_quality TO qm_backup_user;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO qm_backup_user;
GRANT SELECT ON ALL TABLES IN SCHEMA academic TO qm_backup_user;
GRANT SELECT ON ALL TABLES IN SCHEMA teaching_quality TO qm_backup_user;
```

### 4. 数据库迁移
```bash
# 应用所有迁移
alembic upgrade head

# 回滚一个迁移
alembic downgrade -1

# 创建新迁移
alembic revision --autogenerate -m "描述信息"
```

---

## 后端部署

### 1. 安装依赖
```bash
# 创建虚拟环境
python3.12 -m venv venv

# 激活虚拟环境
source venv/bin/activate  # Linux/macOS
# 或
.\venv\Scripts\activate  # Windows

# 安装依赖
pip install -r backend/requirements.txt
```

### 2. 启动后端服务

#### 开发模式
```bash
# 使用 .env 配置（开发环境，无需认证）
python backend/main.py

# 或指定开发模式
python backend/main.py --mode dev
```

#### 测试模式
```bash
# 使用 .env.test 配置（测试环境，启用认证）
python backend/main.py --mode test
```

#### 生产模式
```bash
# 使用 .env.production 配置（生产环境，强制认证）
python backend/main.py --mode production
```

### 3. 使用 Systemd 管理服务（生产环境推荐）
```bash
# 创建 systemd 服务文件
sudo nano /etc/systemd/system/qm-backend.service
```

```ini
[Unit]
Description=QM Education System Backend
After=network.target postgresql.service

[Service]
Type=simple
User=www-data
WorkingDirectory=/path/to/qm-system
Environment="PATH=/path/to/qm-system/venv/bin"
ExecStart=/path/to/qm-system/venv/bin/python /path/to/qm-system/backend/main.py --mode production
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
# 启动服务
sudo sctl daemon-reload
sudo systemm-backend
sudo systemctl enable qm-backend

# 查看状态
sudo systemctl status qm-backend

# 查看日志
sudo journalctl -u qm-backend -f
```

---

## 前端部署

### 1. 安装依赖
```bash
npm install
```

### 2. 开发模式
```bash
# 本地开发（连接本地后端）
npm run dev

# 连接测试服务器
npm run dev:test

# 本地生产模式
npm run dev:prod
```

### 3. 生产构建
```bash
# 构建生产环境代码
npm run build:production

# 构建输出在 dist/ 目录
```

### 4. 使用 Nginx 部署前端
```bash
# 安装 Nginx
sudo apt install nginx

# 配置 Nginx
sudo nano /etc/nginx/sites-available/qm-system
```

```nginx
server {
    listen 80;
    server_name qingmeisj.com www.qingmeisj.com;

    # 前端静态文件
    root /path/to/qm-system/dist;
    index index.html;

    # 前端路由支持
    location / {
        try_files $uri $uri/ /index.html;
    }

    # 后端 API 代理
    location /api/v1 {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # 静态资源缓存
    location ~* \.(js|s|png|jpg|jpeg|gif|ico|svg|woff|woff2|ttf|eot)$ {
        expires 1y;
        add_header Cache-Control "public, immutable";
    }
}
```

```bash
# 启用站点
sudo ln -s /etc/nginx/sites-available/qm-system /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

---

## 生产环境部署

### 1. 安全检查清单
- [ ] 修改 `.env.production` 中的 `SECRET_KEY`
- [ ] 修改数据库密码 `DB_PASSWORD`
- [ ] 设置 `REQUIRE_AUTH=True`
- [ ] 设置 `DEBUG=False`
- [ ] 设置 `DISABLE_API_DOCS=1`
- [ ] 配置防火墙规则
- [ ] 启用 HTTPS（使用 Let's Encrypt）
- [ ] 配置数据库备份

### 2. 防火墙配置
```bash
# 允许 HTTP/HTTPS
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp

# 允许 SSH
sudo ufw allow 22/tcp

# 启用防火墙
sudo ufw enable
```

### 3. HTTPS 配置（使用 Let's Encrypt）
```bash
# 安装 Certbot
sudo apt install certbot python3-certbot-nginx

# 获取证书
sudo certbot --nginx -d qingmeisj.com -d www.qingmeisj.com

# 自动续期
sudo certbot renew --dry-run
```

### 4. 数据库备份
```bash
# 创建备份脚本
sudo nano /usr/local/bin/backup-qm-db.sh
```

```bash
#!/bin/bash
BACKUP_DIR="/var/backups/qm-system"
DATE=$(date +%Y%m%d_%H%M%S)
mkdir -p $BACKUP_DIR

# 备份数据库
pg_dump -U qm_backup_user -h localhost qmjy | gzip > $BACKUP_DIR/qmjy_$DATE.sql.gz

# 删除 30 天前的备份
find $BACKUP_DIR -name "*.sql.gz" -mtime +30 -delete
```

```bash
# 设置执行权限
sudo chmod +x /usr/local/bin/backup-qm-db.sh

# 添加到 crontab（每天凌晨 2 点备份）
sudo crontab -e
# 添加以下行：
0 2 * * * /usr/local/bin/backup-qm-db.sh
```

---

## 常见问题

### 1. 数据库连接失败
**问题**: `FATAL: password authentication failed for user "postgres"`

**解决方案**:
```bash
# 修改 PostgreSQL 认证配置
sudo nano /etc/postgresql/14/main/pg_hba.conf

# 将以下行：
# local   all             postgres                                peer
# 改为：
local   all             postgres                                md5

# 重启 PostgreSQL
sudo systemctl restart postgresql
```

### 2. 连接池耗尽导致登录失败
**问题**: 用户数量增多后，部分用户无法登录

**解决方案**:
- 增大数据库连接池配置：
  ```bash
  # .env.production
  DB_POOL_SIZE=20
  DB_MAX_OVERFLOW=40
  ```
- 优化 PostgreSQL 配置：
  ```bash
  sudo nano /etc/postgresql/14/main/postgresql.conf

  # 增大最大连接数
  max_connections = 200

  # 重启 PostgreSQL
  sudo systemctl restart postgresql
  ```

### 3. 前端无法连接后端
**问题**: CORS 错误或 API 请求失败

**解决方案**:
- 检查后端 CORS 配置是否包含前端域名
- 检查 Nginx 代理配置是否正确
- 检查防火墙是否开放 8000 端口

### 4. JWT Token 过期
**问题**: 用户频繁需要重新登录

**解决方案**:
```bash
# 增加 Token 有效期
# .env.production
ACCESS_TOKEN_EXPIRE_MINUTES=480  8 小时
REFRESH_TOKEN_EXPIRE_DAYS=7      # 7 天
```

### 5. 日志文件过大
**问题**: 日志文件占用大量磁盘空间

**解决方案**:
```bash
# 配置日志轮转
# .env.production
LOG_ROTATION=500 MB
LOG_RETENTION=30 days
```

---

## 性能优化建议

### 1. 数据库优化
- 定期执行 `VACUUM ANALYZE` 清理数据库
- 为常用查询字段添加索引
- 使用连接池避免频繁创建连接

### 2. 后端优化
- 启用 Gzip 压缩
- 使用 Redis 缓存热点数据
- 使用 Gunicorn 多进程部署

### 3. 前端优化
- 启用 CDN 加速静态资源
- 使用 Nginx 缓存静态文件
- 启用 HTTP/2

---

## 联系支持

如有问题，请联系技术支持团队。
