-- 自动生成的同步脚本
-- 生成时间: 2026-02-07T21:52:10.318151

-- ===== Schema: academic =====
CREATE SCHEMA IF NOT EXISTS academic;
SET search_path TO academic, public;

-- ===== Schema: config =====
CREATE SCHEMA IF NOT EXISTS config;
SET search_path TO config, public;

-- ===== Schema: consult =====
CREATE SCHEMA IF NOT EXISTS consult;
SET search_path TO consult, public;
CREATE SEQUENCE IF NOT EXISTS consult."渠道代理数据_id_seq" INCREMENT 1 MINVALUE 1 MAXVALUE 9223372036854775807 START 1;
CREATE INDEX IF NOT EXISTS idx_assignment_consultant ON consult."咨询师月度归属记录" USING btree ("咨询师姓名");
CREATE INDEX IF NOT EXISTS idx_assignment_year_month_campus ON consult."咨询师月度归属记录" USING btree ("年份", "月份", "校区");
ALTER TABLE consult."咨询师月度计划数据" ADD COLUMN IF NOT EXISTS "数据类型" varchar(50) DEFAULT '汇总'::character varying NOT NULL;
ALTER TABLE consult."咨询师月度计划数据" ADD COLUMN IF NOT EXISTS "费用投入" numeric(15,2) DEFAULT 0;
DO $$ BEGIN IF NOT EXISTS (SELECT 1 FROM pg_constraint WHERE conname = 'uq_consultant_plan_year_month_campus_consultant_type') THEN ALTER TABLE consult."咨询师月度计划数据" ADD CONSTRAINT "uq_consultant_plan_year_month_campus_consultant_type" UNIQUE ("年份", "月份", "校区", "咨询师", "数据类型"); END IF; END $$;
CREATE INDEX IF NOT EXISTS "idx_consultant_plan_年份_校区_数据类型" ON consult."咨询师月度计划数据" USING btree ("年份", "校区", "数据类型");
CREATE UNIQUE INDEX IF NOT EXISTS uq_consultant_plan_year_month_campus_consultant_type ON consult."咨询师月度计划数据" USING btree ("年份", "月份", "校区", "咨询师", "数据类型");
ALTER TABLE consult."咨询缴费记录表" ADD COLUMN IF NOT EXISTS "首款凭证号" varchar(100);
ALTER TABLE consult."咨询量明细表_v2" ADD COLUMN IF NOT EXISTS "原咨询师" varchar(100);
ALTER TABLE consult."咨询量明细表_v2" ADD COLUMN IF NOT EXISTS "转自咨询师" varchar(100);
ALTER TABLE consult."咨询量明细表_v2" ADD COLUMN IF NOT EXISTS "咨询师转量次数" integer DEFAULT 0;
ALTER TABLE consult."咨询量明细表_v2" ADD COLUMN IF NOT EXISTS "转量审批状态" varchar(50);
ALTER TABLE consult."咨询量明细表_v2" ADD COLUMN IF NOT EXISTS "转量审批人" varchar(100);
ALTER TABLE consult."咨询量明细表_v2" ADD COLUMN IF NOT EXISTS "转量审批时间" timestamp;
ALTER TABLE consult."咨询量明细表_v2" ADD COLUMN IF NOT EXISTS "转量审批意见" varchar(500);
ALTER TABLE consult."咨询量明细表_v2" ADD COLUMN IF NOT EXISTS "渠道代理" varchar(50);
ALTER TABLE consult."咨询量明细表_v2" ADD COLUMN IF NOT EXISTS "网聊专员" varchar(50);
ALTER TABLE consult."咨询量明细表_v2" ADD COLUMN IF NOT EXISTS "咨询次数" integer DEFAULT 1;
CREATE TABLE consult."渠道代理数据" (
    "id" bigint DEFAULT nextval('consult."渠道代理数据_id_seq"'::regclass) NOT NULL,
    "年度" integer NOT NULL,
    "校区" varchar(50) NOT NULL,
    "月份" integer NOT NULL,
    "渠道代理" varchar(50) NOT NULL,
    "区域数" varchar(50),
    "咨询量" integer,
    "上门量" integer,
    "订座" integer,
    "实际招生" integer,
    "退费人数" integer,
    "渠道总职数" integer,
    "县办" integer,
    "乡办" integer,
    "信息员" integer,
    PRIMARY KEY ("id")
);
COMMENT ON COLUMN consult."渠道代理数据"."id" IS '主键ID';
COMMENT ON COLUMN consult."渠道代理数据"."年度" IS '年度';
COMMENT ON COLUMN consult."渠道代理数据"."校区" IS '校区名称';
COMMENT ON COLUMN consult."渠道代理数据"."月份" IS '月份';
COMMENT ON COLUMN consult."渠道代理数据"."渠道代理" IS '渠道代理姓名';
COMMENT ON COLUMN consult."渠道代理数据"."区域数" IS '区域数';
COMMENT ON COLUMN consult."渠道代理数据"."咨询量" IS '咨询量';
COMMENT ON COLUMN consult."渠道代理数据"."上门量" IS '上门量';
COMMENT ON COLUMN consult."渠道代理数据"."订座" IS '订座';
COMMENT ON COLUMN consult."渠道代理数据"."实际招生" IS '实际招生';
COMMENT ON COLUMN consult."渠道代理数据"."退费人数" IS '退费人数';
COMMENT ON COLUMN consult."渠道代理数据"."渠道总职数" IS '渠道总职数';
COMMENT ON COLUMN consult."渠道代理数据"."县办" IS '县办';
COMMENT ON COLUMN consult."渠道代理数据"."乡办" IS '乡办';
COMMENT ON COLUMN consult."渠道代理数据"."信息员" IS '信息员';



-- ===== Schema: market =====
CREATE SCHEMA IF NOT EXISTS market;
SET search_path TO market, public;

-- ===== Schema: public =====
CREATE SCHEMA IF NOT EXISTS public;
SET search_path TO public, public;

-- ===== Schema: teaching_quality =====
CREATE SCHEMA IF NOT EXISTS teaching_quality;
SET search_path TO teaching_quality, public;
