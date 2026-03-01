
-- 设置 postgres 用户密码
ALTER USER postgres WITH PASSWORD '1234';

-- ==================== 1. 创建应用用户 ====================
DO $$
BEGIN
  IF NOT EXISTS (SELECT FROM pg_catalog.pg_roles WHERE rolname = 'qm_app_user') THEN
    CREATE USER qm_app_user WITH PASSWORD 'secure_app_password_2026';
    GRANT CONNECT ON DATABASE qmjy TO qm_app_user;
    GRANT ALL ON SCHEMA public TO qm_app_user;
    GRANT ALL ON SCHEMA academic TO qm_app_user;
    GRANT ALL ON SCHEMA teaching_quality TO qm_app_user;
    GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO qm_app_user;
    GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA academic TO qm_app_user;
    GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA teaching_quality TO qm_app_user;
    GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO qm_app_user;
    GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA academic TO qm_app_user;
    GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA teaching_quality TO qm_app_user;
    ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO qm_app_user;
    ALTER DEFAULT PRIVILEGES IN SCHEMA academic GRANT ALL ON TABLES TO qm_app_user;
    ALTER DEFAULT PRIVILEGES IN SCHEMA teaching_quality GRANT ALL ON TABLES TO qm_app_user;
    RAISE NOTICE 'Created qm_app_user';
  ELSE
    RAISE NOTICE 'qm_app_user already exists';
  END IF;
END
$$;

-- ==================== 2. 创建只读用户 ====================
DO $$
BEGIN
  IF NOT EXISTS (SELECT FROM pg_catalog.pg_roles WHERE rolname = 'qm_readonly_user') THEN
    CREATE USER qm_readonly_user WITH PASSWORD 'readonly_password_2026';
    GRANT CONNECT ON DATABASE qmjy TO qm_readonly_user;
    GRANT USAGE ON SCHEMA public TO qm_readonly_user;
    GRANT USAGE ON SCHEMA academic TO qm_readonly_user;
    GRANT USAGE ON SCHEMA teaching_quality TO qm_readonly_user;
    GRANT SELECT ON ALL TABLES IN SCHEMA public TO qm_readonly_user;
    GRANT SELECT ON ALL TABLES IN SCHEMA academic TO qm_readonly_user;
    GRANT SELECT ON ALL TABLES IN SCHEMA teaching_quality TO qm_readonly_user;
    ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO qm_readonly_user;
    ALTER DEFAULT PRIVILEGES IN SCHEMA academic GRANT SELECT ON TABLES TO qm_readonly_user;
    ALTER DEFAULT PRIVILEGES IN SCHEMA teaching_quality GRANT SELECT ON TABLES TO qm_readonly_user;
    RAISE NOTICE 'Created qm_readonly_user';
  ELSE
    RAISE NOTICE 'qm_readonly_user already exists';
  END IF;
END
$$;

-- ==================== 3. 创建备份用户 ====================
DO $$
BEGIN
  IF NOT EXISTS (SELECT FROM pg_catalog.pg_roles WHERE rolname = 'qm_backup_user') THEN
    CREATE USER qm_backup_user WITH PASSWORD 'backup_password_2026';
    GRANT CONNECT ON DATABASE qmjy TO qm_backup_user;
    ALTER USER qm_backup_user WITH REPLICATION;
    GRANT USAGE ON SCHEMA public TO qm_backup_user;
    GRANT USAGE ON SCHEMA academic TO qm_backup_user;
    GRANT USAGE ON SCHEMA teaching_quality TO qm_backup_user;
    GRANT SELECT ON ALL TABLES IN SCHEMA public TO qm_backup_user;
    GRANT SELECT ON ALL TABLES IN SCHEMA academic TO qm_backup_user;
    GRANT SELECT ON ALL TABLES IN SCHEMA teaching_quality TO qm_backup_user;
    RAISE NOTICE 'Created qm_backup_user';
  ELSE
    RAISE NOTICE 'qm_backup_user already exists';
  END IF;
END
$$;
