-- ============================================
-- qm-system 数据库初始化（免 alembic 迁移的最小可用起点）
-- 目标：创建角色/用户、创建数据库、赋权
--
-- 使用方式（以 postgres 超级用户连接执行）：
--   psql -h 127.0.0.1 -U postgres -f scripts/db/bootstrap.sql
--
-- 注意：表/视图/索引等“最新结构”目前主要由后端启动时自动 create_all / DDL 生成。
--       本脚本只负责：用户/库/权限。
-- ============================================

-- 1) 角色与用户
DO $$
BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'qm_app') THEN
    CREATE ROLE qm_app LOGIN PASSWORD 'CHANGE_ME' NOSUPERUSER NOCREATEDB NOCREATEROLE INHERIT;
  END IF;

  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'qm_readonly') THEN
    CREATE ROLE qm_readonly LOGIN PASSWORD 'CHANGE_ME' NOSUPERUSER NOCREATEDB NOCREATEROLE INHERIT;
  END IF;
END $$;

-- 2) 数据库（按需增减）
DO $$
BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_database WHERE datname = 'qmjy') THEN
    CREATE DATABASE qmjy OWNER qm_app ENCODING 'UTF8' TEMPLATE template0;
  END IF;
  -- 如你启用多校区独立库，可在这里追加：
  -- IF NOT EXISTS (SELECT 1 FROM pg_database WHERE datname = 'shengbang_db') THEN
  --   CREATE DATABASE shengbang_db OWNER qm_app ENCODING 'UTF8' TEMPLATE template0;
  -- END IF;
END $$;

-- 3) 赋权（需要切换到目标库执行 schema 级授权）
\connect qmjy

-- schema 基础
CREATE SCHEMA IF NOT EXISTS public;

-- 应用用户：可读写
GRANT CONNECT ON DATABASE qmjy TO qm_app;
GRANT USAGE ON SCHEMA public TO qm_app;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO qm_app;
GRANT USAGE, SELECT, UPDATE ON ALL SEQUENCES IN SCHEMA public TO qm_app;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO qm_app;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT USAGE, SELECT, UPDATE ON SEQUENCES TO qm_app;

-- 只读用户：只读
GRANT CONNECT ON DATABASE qmjy TO qm_readonly;
GRANT USAGE ON SCHEMA public TO qm_readonly;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO qm_readonly;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO qm_readonly;

-- teaching_quality schema（教质模块）
CREATE SCHEMA IF NOT EXISTS teaching_quality;
GRANT USAGE ON SCHEMA teaching_quality TO qm_app;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA teaching_quality TO qm_app;
GRANT USAGE, SELECT, UPDATE ON ALL SEQUENCES IN SCHEMA teaching_quality TO qm_app;
ALTER DEFAULT PRIVILEGES IN SCHEMA teaching_quality GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO qm_app;
ALTER DEFAULT PRIVILEGES IN SCHEMA teaching_quality GRANT USAGE, SELECT, UPDATE ON SEQUENCES TO qm_app;

GRANT USAGE ON SCHEMA teaching_quality TO qm_readonly;
GRANT SELECT ON ALL TABLES IN SCHEMA teaching_quality TO qm_readonly;
ALTER DEFAULT PRIVILEGES IN SCHEMA teaching_quality GRANT SELECT ON TABLES TO qm_readonly;
