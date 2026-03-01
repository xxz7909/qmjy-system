# 数据库Schema同步计划

生成时间: 2026-02-07T21:52:10.322406

## 概览
- 合并后 schema 数量: 6
- production schema 数量: 6
- production 缺失 schema: 无

## 合并冲突（dev/dev2）
- [config] table campuses: dev/dev2 表结构不一致，已按 dev 优先合并，冲突已记录
- [config] table classes: dev/dev2 表结构不一致，已按 dev 优先合并，冲突已记录
- [config] table courses: dev/dev2 表结构不一致，已按 dev 优先合并，冲突已记录
- [config] table homeroom_teachers: dev/dev2 表结构不一致，已按 dev 优先合并，冲突已记录
- [config] table majors: dev/dev2 表结构不一致，已按 dev 优先合并，冲突已记录
- [config] column media_details.created_at: dev/dev2 字段定义不一致，已按 dev 优先
- [config] column media_details.is_important: dev/dev2 字段定义不一致，已按 dev 优先
- [config] column media_details.updated_at: dev/dev2 字段定义不一致，已按 dev 优先
- [config] table media_details: dev/dev2 表结构不一致，已按 dev 优先合并，冲突已记录
- [config] column media_sources.created_at: dev/dev2 字段定义不一致，已按 dev 优先
- [config] column media_sources.is_important: dev/dev2 字段定义不一致，已按 dev 优先
- [config] column media_sources.updated_at: dev/dev2 字段定义不一致，已按 dev 优先
- [config] table media_sources: dev/dev2 表结构不一致，已按 dev 优先合并，冲突已记录
- [config] table teacher_kpi_templates: dev/dev2 表结构不一致，已按 dev 优先合并，冲突已记录
- [config] table teacher_profiles: dev/dev2 表结构不一致，已按 dev 优先合并，冲突已记录
- [public] table log_resources: dev/dev2 表结构不一致，已按 dev 优先合并，冲突已记录
- [public] table logs: dev/dev2 表结构不一致，已按 dev 优先合并，冲突已记录
- [public] table permissions: dev/dev2 表结构不一致，已按 dev 优先合并，冲突已记录
- [public] table role_permissions: dev/dev2 表结构不一致，已按 dev 优先合并，冲突已记录
- [public] table user_roles: dev/dev2 表结构不一致，已按 dev 优先合并，冲突已记录
- [public] table users: dev/dev2 表结构不一致，已按 dev 优先合并，冲突已记录

## 同步冲突（production）
- [config] column media_details.is_important: production 字段与合并结果不一致，未自动修改
- [config] column media_sources.is_important: production 字段与合并结果不一致，未自动修改
