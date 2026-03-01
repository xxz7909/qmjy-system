#!/usr/bin/env python3
"""
合并 dev/dev2 的 schema_info.json，并生成与 production 的同步SQL。

规则：
- dev 负责 academic、consult
- dev2 负责 market、teaching_quality
- consult 冲突以 dev 为准，market 冲突以 dev2 为准
- 其他 schema 尽量做并集，冲突记录到报告

输出：
- merged/schema_info.json
- merged/schema_info.md
- merged/schema_ddl_summary.sql
- merged/sync_plan.md
- merged/sync.sql
"""

from __future__ import annotations

import argparse
import json
from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

try:
    from export_schema_info import generate_markdown, generate_ddl_summary
except Exception:  # pragma: no cover - fallback to avoid sqlalchemy dependency
    def generate_markdown(schema_info: Dict[str, Any]) -> str:
        lines = []
        lines.append("# 数据库Schema信息文档\n")
        lines.append(f"**数据库**: {schema_info['database']['database_name']}\n")
        lines.append(f"**导出时间**: {schema_info['database']['export_time']}\n")
        lines.append(f"**数据库版本**: {schema_info['database']['version']}\n")
        lines.append(f"**编码**: {schema_info['database']['encoding']}\n")
        lines.append("\n## 目录\n")
        for schema_name in schema_info["schemas"]:
            lines.append(f"- {schema_name}")
        lines.append("\n")
        return "\n".join(lines)

    def generate_ddl_summary(schema_info: Dict[str, Any]) -> str:
        lines = []
        lines.append("-- 数据库Schema DDL摘要")
        lines.append(f"-- 数据库: {schema_info['database']['database_name']}")
        lines.append(f"-- 导出时间: {schema_info['database']['export_time']}")
        lines.append("")
        for schema_name, schema_data in schema_info["schemas"].items():
            lines.append(f"-- ========== Schema: {schema_name} ==========")
            lines.append(f"-- 表数量: {len(schema_data.get('tables', {}))}")
            lines.append("")
        return "\n".join(lines)


PREFERRED_SCHEMA_SOURCE = {
    "academic": "dev",
    "consult": "dev",
    "market": "dev2",
    "teaching_quality": "dev2",
}


@dataclass
class Conflict:
    schema: str
    object_type: str
    name: str
    detail: str


def load_schema_info(path: Path) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def merge_schema_info(
    dev: Dict[str, Any],
    dev2: Dict[str, Any],
) -> Tuple[Dict[str, Any], List[Conflict]]:
    conflicts: List[Conflict] = []
    merged: Dict[str, Any] = {
        "database": {
            "database_name": dev.get("database", {}).get("database_name")
            or dev2.get("database", {}).get("database_name")
            or "qmjy",
            "version": "merged",
            "encoding": "UTF8",
            "export_time": datetime.now().isoformat(),
        },
        "schemas": {},
    }

    dev_schemas = dev.get("schemas", {})
    dev2_schemas = dev2.get("schemas", {})
    all_schema_names = sorted(set(dev_schemas.keys()) | set(dev2_schemas.keys()))

    for schema_name in all_schema_names:
        dev_schema = dev_schemas.get(schema_name)
        dev2_schema = dev2_schemas.get(schema_name)

        preferred = PREFERRED_SCHEMA_SOURCE.get(schema_name)
        if preferred == "dev" and dev_schema is not None:
            merged["schemas"][schema_name] = deepcopy(dev_schema)
            continue
        if preferred == "dev2" and dev2_schema is not None:
            merged["schemas"][schema_name] = deepcopy(dev2_schema)
            continue

        if dev_schema is None:
            merged["schemas"][schema_name] = deepcopy(dev2_schema)
            continue
        if dev2_schema is None:
            merged["schemas"][schema_name] = deepcopy(dev_schema)
            continue

        merged_schema: Dict[str, Any] = {
            "tables": {},
            "sequences": [],
            "enums": [],
        }

        # 合并枚举
        merged_schema["enums"] = merge_named_list(
            schema_name,
            "enum",
            dev_schema.get("enums", []),
            dev2_schema.get("enums", []),
            key="enum_name",
            conflicts=conflicts,
        )

        # 合并序列
        merged_schema["sequences"] = merge_named_list(
            schema_name,
            "sequence",
            dev_schema.get("sequences", []),
            dev2_schema.get("sequences", []),
            key="sequence_name",
            conflicts=conflicts,
        )

        # 合并表
        dev_tables = dev_schema.get("tables", {})
        dev2_tables = dev2_schema.get("tables", {})
        all_tables = sorted(set(dev_tables.keys()) | set(dev2_tables.keys()))

        for table_name in all_tables:
            dev_table = dev_tables.get(table_name)
            dev2_table = dev2_tables.get(table_name)
            if dev_table is None:
                merged_schema["tables"][table_name] = deepcopy(dev2_table)
                continue
            if dev2_table is None:
                merged_schema["tables"][table_name] = deepcopy(dev_table)
                continue

            if dev_table == dev2_table:
                merged_schema["tables"][table_name] = deepcopy(dev_table)
                continue

            # 进行列级并集合并（冲突优先 dev）
            merged_table = deepcopy(dev_table)
            merged_table["columns"] = merge_columns(
                schema_name,
                table_name,
                dev_table.get("columns", []),
                dev2_table.get("columns", []),
                conflicts=conflicts,
            )
            merged_table["constraints"] = merge_constraints(
                schema_name,
                table_name,
                dev_table.get("constraints", {}),
                dev2_table.get("constraints", {}),
                conflicts=conflicts,
            )
            merged_table["indexes"] = merge_named_list(
                schema_name,
                "index",
                dev_table.get("indexes", []),
                dev2_table.get("indexes", []),
                key="index_name",
                conflicts=conflicts,
                name_override=f"{table_name}",
            )
            merged_schema["tables"][table_name] = merged_table

            conflicts.append(
                Conflict(
                    schema=schema_name,
                    object_type="table",
                    name=table_name,
                    detail="dev/dev2 表结构不一致，已按 dev 优先合并，冲突已记录",
                )
            )

        merged["schemas"][schema_name] = merged_schema

    return merged, conflicts


def merge_named_list(
    schema: str,
    obj_type: str,
    dev_items: List[Dict[str, Any]],
    dev2_items: List[Dict[str, Any]],
    key: str,
    conflicts: List[Conflict],
    name_override: Optional[str] = None,
) -> List[Dict[str, Any]]:
    dev_map = {i[key]: i for i in dev_items}
    dev2_map = {i[key]: i for i in dev2_items}
    all_names = sorted(set(dev_map.keys()) | set(dev2_map.keys()))
    merged: List[Dict[str, Any]] = []

    for name in all_names:
        d1 = dev_map.get(name)
        d2 = dev2_map.get(name)
        if d1 is None:
            merged.append(deepcopy(d2))
            continue
        if d2 is None:
            merged.append(deepcopy(d1))
            continue
        if d1 == d2:
            merged.append(deepcopy(d1))
            continue

        merged.append(deepcopy(d1))
        conflicts.append(
            Conflict(
                schema=schema,
                object_type=obj_type,
                name=name_override or name,
                detail=f"dev/dev2 {obj_type} 不一致，已按 dev 优先",
            )
        )

    return merged


def merge_columns(
    schema: str,
    table: str,
    dev_cols: List[Dict[str, Any]],
    dev2_cols: List[Dict[str, Any]],
    conflicts: List[Conflict],
) -> List[Dict[str, Any]]:
    dev_map = {c["name"]: c for c in dev_cols}
    dev2_map = {c["name"]: c for c in dev2_cols}
    all_names = sorted(set(dev_map.keys()) | set(dev2_map.keys()))
    merged: List[Dict[str, Any]] = []

    for name in all_names:
        c1 = dev_map.get(name)
        c2 = dev2_map.get(name)
        if c1 is None:
            merged.append(deepcopy(c2))
            continue
        if c2 is None:
            merged.append(deepcopy(c1))
            continue
        if c1 == c2:
            merged.append(deepcopy(c1))
            continue

        merged.append(deepcopy(c1))
        conflicts.append(
            Conflict(
                schema=schema,
                object_type="column",
                name=f"{table}.{name}",
                detail="dev/dev2 字段定义不一致，已按 dev 优先",
            )
        )

    # 按 position 排序（缺失 position 的放最后）
    merged.sort(key=lambda c: (c.get("position") is None, c.get("position", 0)))
    return merged


def merge_constraints(
    schema: str,
    table: str,
    dev_c: Dict[str, Any],
    dev2_c: Dict[str, Any],
    conflicts: List[Conflict],
) -> Dict[str, Any]:
    merged = {}
    for key in ["primary_key", "foreign_keys", "unique", "check"]:
        if key == "primary_key":
            d1 = dev_c.get(key, [])
            d2 = dev2_c.get(key, [])
            if d1 and d2 and d1 != d2:
                conflicts.append(
                    Conflict(
                        schema=schema,
                        object_type="primary_key",
                        name=table,
                        detail="dev/dev2 主键不一致，已按 dev 优先",
                    )
                )
                merged[key] = deepcopy(d1)
            else:
                merged[key] = deepcopy(d1 or d2)
            continue

        merged[key] = merge_named_list(
            schema,
            key,
            dev_c.get(key, []),
            dev2_c.get(key, []),
            key="constraint_name",
            conflicts=conflicts,
            name_override=f"{table}",
        )
    return merged


def normalize_column_type(col: Dict[str, Any], schema_enums: List[str]) -> str:
    dt = (col.get("data_type") or "").lower()
    udt = col.get("udt_name")
    max_len = col.get("max_length")
    precision = col.get("numeric_precision")
    scale = col.get("numeric_scale")

    if dt == "character varying":
        return f"varchar({max_len})" if max_len else "varchar"
    if dt == "character":
        return f"char({max_len})" if max_len else "char"
    if dt in {"numeric", "decimal"}:
        if precision is not None and scale is not None:
            return f"numeric({precision},{scale})"
        if precision is not None:
            return f"numeric({precision})"
        return "numeric"
    if dt == "integer":
        return "integer"
    if dt == "bigint":
        return "bigint"
    if dt == "smallint":
        return "smallint"
    if dt == "timestamp without time zone":
        return "timestamp"
    if dt == "timestamp with time zone":
        return "timestamptz"
    if dt == "time without time zone":
        return "time"
    if dt == "time with time zone":
        return "timetz"
    if dt == "boolean":
        return "boolean"
    if dt == "text":
        return "text"
    if dt == "date":
        return "date"
    if dt == "json":
        return "json"
    if dt == "jsonb":
        return "jsonb"
    if dt == "uuid":
        return "uuid"
    if dt == "bytea":
        return "bytea"
    if dt == "array" and udt:
        base = udt[1:] if udt.startswith("_") else udt
        base_map = {"int2": "smallint", "int4": "integer", "int8": "bigint", "varchar": "varchar", "bpchar": "char"}
        return f"{base_map.get(base, base)}[]"
    if dt == "user-defined" and udt:
        return udt if udt in schema_enums else udt

    return udt or dt or "text"


def escape_comment(comment: str) -> str:
    return comment.replace("'", "''")


def build_create_table_sql(schema: str, table: str, table_info: Dict[str, Any], schema_enums: List[str]) -> List[str]:
    lines = [f"CREATE TABLE {schema}.\"{table}\" ("]
    col_lines = []
    for col in table_info.get("columns", []):
        col_type = normalize_column_type(col, schema_enums)
        nullable = "" if not col.get("is_nullable", True) else ""
        if not col.get("is_nullable", True):
            nullable = " NOT NULL"
        default = f" DEFAULT {col['default']}" if col.get("default") else ""
        col_lines.append(f"    \"{col['name']}\" {col_type}{default}{nullable}")

    pk_cols = table_info.get("constraints", {}).get("primary_key", [])
    if pk_cols:
        pk = ", ".join([f'"{c}"' for c in pk_cols])
        col_lines.append(f"    PRIMARY KEY ({pk})")

    lines.append(",\n".join(col_lines))
    lines.append(");")

    if table_info.get("comment"):
        lines.append(
            f"COMMENT ON TABLE {schema}.\"{table}\" IS '{escape_comment(table_info['comment'])}';"
        )

    for col in table_info.get("columns", []):
        if col.get("comment"):
            lines.append(
                f"COMMENT ON COLUMN {schema}.\"{table}\".\"{col['name']}\" IS '{escape_comment(col['comment'])}';"
            )

    return lines


def build_add_column_sql(schema: str, table: str, col: Dict[str, Any], schema_enums: List[str]) -> List[str]:
    col_type = normalize_column_type(col, schema_enums)
    nullable = "" if not col.get("is_nullable", True) else ""
    if not col.get("is_nullable", True):
        nullable = " NOT NULL"
    default = f" DEFAULT {col['default']}" if col.get("default") else ""
    lines = [f"ALTER TABLE {schema}.\"{table}\" ADD COLUMN IF NOT EXISTS \"{col['name']}\" {col_type}{default}{nullable};"]
    if col.get("comment"):
        lines.append(
            f"COMMENT ON COLUMN {schema}.\"{table}\".\"{col['name']}\" IS '{escape_comment(col['comment'])}';"
        )
    return lines


def build_add_constraint_sql(schema: str, table: str, constraint: Dict[str, Any], constraint_type: str) -> str:
    name = constraint["constraint_name"]
    if constraint_type == "unique":
        cols = ", ".join([f'"{c}"' for c in normalize_constraint_columns(constraint.get("columns"))])
        return (
            "DO $$ BEGIN "
            f"IF NOT EXISTS (SELECT 1 FROM pg_constraint WHERE conname = '{name}') THEN "
            f"ALTER TABLE {schema}.\"{table}\" ADD CONSTRAINT \"{name}\" UNIQUE ({cols}); "
            "END IF; END $$;"
        )
    if constraint_type == "check":
        clause = constraint["check_clause"]
        return (
            "DO $$ BEGIN "
            f"IF NOT EXISTS (SELECT 1 FROM pg_constraint WHERE conname = '{name}') THEN "
            f"ALTER TABLE {schema}.\"{table}\" ADD CONSTRAINT \"{name}\" CHECK ({clause}); "
            "END IF; END $$;"
        )
    if constraint_type == "foreign_keys":
        col = constraint["column"]
        ref_schema = constraint["ref_schema"]
        ref_table = constraint["ref_table"]
        ref_col = constraint["ref_column"]
        return (
            "DO $$ BEGIN "
            f"IF NOT EXISTS (SELECT 1 FROM pg_constraint WHERE conname = '{name}') THEN "
            f"ALTER TABLE {schema}.\"{table}\" ADD CONSTRAINT \"{name}\" FOREIGN KEY (\"{col}\") "
            f"REFERENCES {ref_schema}.\"{ref_table}\"(\"{ref_col}\"); "
            "END IF; END $$;"
        )

    raise ValueError(f"未知约束类型: {constraint_type}")


def build_add_primary_key_sql(schema: str, table: str, pk_cols: List[str]) -> str:
    cols = ", ".join([f'"{c}"' for c in pk_cols])
    return (
        "DO $$ BEGIN "
        f"IF NOT EXISTS (SELECT 1 FROM pg_constraint WHERE conrelid = '{schema}.{table}'::regclass AND contype = 'p') THEN "
        f"ALTER TABLE {schema}.\"{table}\" ADD PRIMARY KEY ({cols}); "
        "END IF; END $$;"
    )


def normalize_constraint_columns(value: Any) -> List[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(v) for v in value]
    if isinstance(value, str):
        text = value.strip()
        if text.startswith("{") and text.endswith("}"):
            text = text[1:-1]
        if not text:
            return []
        return [v.strip() for v in text.split(",") if v.strip()]
    return [str(value)]


def build_create_index_sql(index_def: str) -> str:
    # index_def 类似: CREATE INDEX xxx ON schema.table USING btree (col)
    if "CREATE UNIQUE INDEX" in index_def:
        return index_def.replace("CREATE UNIQUE INDEX", "CREATE UNIQUE INDEX IF NOT EXISTS", 1) + ";"
    return index_def.replace("CREATE INDEX", "CREATE INDEX IF NOT EXISTS", 1) + ";"


def generate_sync_sql(merged: Dict[str, Any], production: Dict[str, Any]) -> Tuple[List[str], List[Conflict]]:
    sql_lines: List[str] = [
        "-- 自动生成的同步脚本",
        f"-- 生成时间: {datetime.now().isoformat()}",
        "",
    ]
    conflicts: List[Conflict] = []

    prod_schemas = production.get("schemas", {})

    for schema_name, schema_data in merged.get("schemas", {}).items():
        prod_schema = prod_schemas.get(schema_name)
        schema_enums = [e["enum_name"] for e in schema_data.get("enums", [])]

        sql_lines.append(f"-- ===== Schema: {schema_name} =====")
        sql_lines.append(f"CREATE SCHEMA IF NOT EXISTS {schema_name};")
        sql_lines.append(f"SET search_path TO {schema_name}, public;")

        # enums
        prod_enums = {e["enum_name"]: e for e in (prod_schema or {}).get("enums", [])}
        for enum in schema_data.get("enums", []):
            enum_name = enum["enum_name"]
            values = enum["values"]
            if enum_name not in prod_enums:
                values_sql = ", ".join([f"'{v}'" for v in values])
                sql_lines.append(f"CREATE TYPE {schema_name}.{enum_name} AS ENUM ({values_sql});")
            else:
                prod_values = prod_enums[enum_name].get("values", [])
                for v in values:
                    if v not in prod_values:
                        sql_lines.append(
                            f"ALTER TYPE {schema_name}.{enum_name} ADD VALUE IF NOT EXISTS '{v}';"
                        )
                for v in prod_values:
                    if v not in values:
                        conflicts.append(
                            Conflict(
                                schema=schema_name,
                                object_type="enum",
                                name=enum_name,
                                detail=f"production enum 多出值: {v}",
                            )
                        )

        # sequences
        prod_sequences = {s["sequence_name"]: s for s in (prod_schema or {}).get("sequences", [])}
        for seq in schema_data.get("sequences", []):
            seq_name = seq["sequence_name"]
            if seq_name in prod_sequences:
                continue
            sql_lines.append(
                "CREATE SEQUENCE IF NOT EXISTS "
                f"{schema_name}.\"{seq_name}\" "
                f"INCREMENT {seq['increment']} "
                f"MINVALUE {seq['min_value']} "
                f"MAXVALUE {seq['max_value']} "
                f"START {seq['start_value']};"
            )

        # tables
        prod_tables = (prod_schema or {}).get("tables", {})
        for table_name, table_info in schema_data.get("tables", {}).items():
            prod_table = prod_tables.get(table_name)
            if prod_table is None:
                sql_lines.extend(build_create_table_sql(schema_name, table_name, table_info, schema_enums))
                sql_lines.append("")

                # constraints (unique/check/fk)
                constraints = table_info.get("constraints", {})
                for uc in constraints.get("unique", []):
                    sql_lines.append(build_add_constraint_sql(schema_name, table_name, uc, "unique"))
                for cc in constraints.get("check", []):
                    sql_lines.append(build_add_constraint_sql(schema_name, table_name, cc, "check"))
                for fk in constraints.get("foreign_keys", []):
                    sql_lines.append(build_add_constraint_sql(schema_name, table_name, fk, "foreign_keys"))

                # indexes
                for idx in table_info.get("indexes", []):
                    if idx.get("is_primary"):
                        continue
                    sql_lines.append(build_create_index_sql(idx["definition"]))
                sql_lines.append("")
                continue

            # existing table: add missing columns
            prod_cols = {c["name"]: c for c in prod_table.get("columns", [])}
            for col in table_info.get("columns", []):
                if col["name"] not in prod_cols:
                    sql_lines.extend(build_add_column_sql(schema_name, table_name, col, schema_enums))
                    continue

                prod_col = prod_cols[col["name"]]
                merged_type = normalize_column_type(col, schema_enums)
                prod_type = normalize_column_type(prod_col, schema_enums)
                if (
                    merged_type != prod_type
                    or (col.get("default") or "") != (prod_col.get("default") or "")
                    or bool(col.get("is_nullable", True)) != bool(prod_col.get("is_nullable", True))
                ):
                    conflicts.append(
                        Conflict(
                            schema=schema_name,
                            object_type="column",
                            name=f"{table_name}.{col['name']}",
                            detail="production 字段与合并结果不一致，未自动修改",
                        )
                    )

            # primary key
            merged_pk = table_info.get("constraints", {}).get("primary_key", [])
            prod_pk = prod_table.get("constraints", {}).get("primary_key", [])
            if merged_pk and not prod_pk:
                sql_lines.append(build_add_primary_key_sql(schema_name, table_name, merged_pk))
            elif merged_pk and prod_pk and merged_pk != prod_pk:
                conflicts.append(
                    Conflict(
                        schema=schema_name,
                        object_type="primary_key",
                        name=table_name,
                        detail="production 主键与合并结果不一致",
                    )
                )

            # constraints (unique/check/fk)
            merged_constraints = table_info.get("constraints", {})
            prod_constraints = prod_table.get("constraints", {})

            for constraint_type in ["unique", "check", "foreign_keys"]:
                prod_names = {c["constraint_name"] for c in prod_constraints.get(constraint_type, [])}
                for con in merged_constraints.get(constraint_type, []):
                    if con["constraint_name"] not in prod_names:
                        sql_lines.append(build_add_constraint_sql(schema_name, table_name, con, constraint_type))

            # indexes
            prod_indexes = {i["index_name"] for i in prod_table.get("indexes", [])}
            for idx in table_info.get("indexes", []):
                if idx.get("is_primary"):
                    continue
                if idx["index_name"] not in prod_indexes:
                    sql_lines.append(build_create_index_sql(idx["definition"]))

        sql_lines.append("")

    return sql_lines, conflicts


def build_sync_plan(
    merged: Dict[str, Any],
    production: Dict[str, Any],
    merge_conflicts: List[Conflict],
    sync_conflicts: List[Conflict],
) -> str:
    lines = [
        "# 数据库Schema同步计划",
        "",
        f"生成时间: {datetime.now().isoformat()}",
        "",
    ]

    def add_conflicts(title: str, items: List[Conflict]) -> None:
        if not items:
            return
        lines.append(f"## {title}")
        for c in items:
            lines.append(f"- [{c.schema}] {c.object_type} {c.name}: {c.detail}")
        lines.append("")

    # 简要差异统计
    prod_schemas = production.get("schemas", {})
    merged_schemas = merged.get("schemas", {})
    missing_schemas = sorted(set(merged_schemas.keys()) - set(prod_schemas.keys()))

    lines.append("## 概览")
    lines.append(f"- 合并后 schema 数量: {len(merged_schemas)}")
    lines.append(f"- production schema 数量: {len(prod_schemas)}")
    lines.append(f"- production 缺失 schema: {', '.join(missing_schemas) if missing_schemas else '无'}")
    lines.append("")

    add_conflicts("合并冲突（dev/dev2）", merge_conflicts)
    add_conflicts("同步冲突（production）", sync_conflicts)

    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="合并 dev/dev2 schema_info 并生成同步SQL")
    parser.add_argument("--dev", type=str, default="scripts/db/output/dev/schema_info.json")
    parser.add_argument("--dev2", type=str, default="scripts/db/output/dev2/schema_info.json")
    parser.add_argument("--production", type=str, default="scripts/db/output/production/schema_info.json")
    parser.add_argument("--output-dir", type=str, default="scripts/db/output/merged")
    args = parser.parse_args()

    dev_path = Path(args.dev)
    dev2_path = Path(args.dev2)
    prod_path = Path(args.production)
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    dev = load_schema_info(dev_path)
    dev2 = load_schema_info(dev2_path)
    production = load_schema_info(prod_path)

    merged, merge_conflicts = merge_schema_info(dev, dev2)

    # 生成 merged 文件
    merged_json = out_dir / "schema_info.json"
    with open(merged_json, "w", encoding="utf-8") as f:
        json.dump(merged, f, ensure_ascii=False, indent=2)

    merged_md = out_dir / "schema_info.md"
    with open(merged_md, "w", encoding="utf-8") as f:
        f.write(generate_markdown(merged))

    merged_ddl = out_dir / "schema_ddl_summary.sql"
    with open(merged_ddl, "w", encoding="utf-8") as f:
        f.write(generate_ddl_summary(merged))

    # 同步 SQL
    sql_lines, sync_conflicts = generate_sync_sql(merged, production)
    sync_sql = out_dir / "sync.sql"
    with open(sync_sql, "w", encoding="utf-8") as f:
        f.write("\n".join(sql_lines))

    # 同步计划
    plan_md = out_dir / "sync_plan.md"
    with open(plan_md, "w", encoding="utf-8") as f:
        f.write(build_sync_plan(merged, production, merge_conflicts, sync_conflicts))

    print("合并完成: ")
    print(f"- {merged_json}")
    print(f"- {merged_md}")
    print(f"- {merged_ddl}")
    print(f"- {sync_sql}")
    print(f"- {plan_md}")


if __name__ == "__main__":
    main()
