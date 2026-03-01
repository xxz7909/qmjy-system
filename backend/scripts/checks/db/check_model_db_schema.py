#!/usr/bin/env python3
# 用途: 检查模型与数据库表/字段是否一致。
"""
Check model definitions against database tables/columns.
Reports missing tables and missing columns to prevent schema drift.
"""

import argparse
import sys
from pathlib import Path
from typing import Dict, Iterable, List, Set, Tuple

from sqlalchemy import inspect

BACKEND_DIR = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BACKEND_DIR))

from app.core.database import engine, ensure_required_schemas
from app.models import AccountBase
from app.models.market import MarketBase  # noqa: F401
from app.models.consult.face_to_face_check import ConsultBase


def collect_tables() -> Dict[Tuple[str, str], Set[str]]:
    tables: Dict[Tuple[str, str], Set[str]] = {}

    def add_metadata(metadata) -> None:
        for table in metadata.tables.values():
            schema = table.schema or "public"
            key = (schema, table.name)
            columns = {col.name for col in table.columns}
            tables[key] = columns

    add_metadata(AccountBase.metadata)
    add_metadata(MarketBase.metadata)
    add_metadata(ConsultBase.metadata)

    return tables
def get_table_obj(schema: str, table_name: str):
    for table in AccountBase.metadata.tables.values():
        if (table.schema or "public") == schema and table.name == table_name:
            return table
    for table in MarketBase.metadata.tables.values():
        if (table.schema or "public") == schema and table.name == table_name:
            return table
    for table in ConsultBase.metadata.tables.values():
        if (table.schema or "public") == schema and table.name == table_name:
            return table
    return None


def create_missing_tables(missing: Iterable[Tuple[str, str]]) -> None:
    ensure_required_schemas()
    tables = []
    for schema, table_name in missing:
        table = get_table_obj(schema, table_name)
        if table is not None:
            tables.append(table)
    if tables:
        AccountBase.metadata.create_all(bind=engine, tables=tables, checkfirst=True)


def get_db_columns(schema: str, table_name: str) -> Set[str]:
    inspector = inspect(engine)
    columns = inspector.get_columns(table_name, schema=schema)
    return {col["name"] for col in columns}


def table_exists(schema: str, table_name: str) -> bool:
    inspector = inspect(engine)
    return inspector.has_table(table_name, schema=schema)


def main() -> int:
    parser = argparse.ArgumentParser(description="Check model vs DB schema")
    parser.add_argument("--include-extra", action="store_true", help="Report extra DB columns")
    parser.add_argument("--create-missing", action="store_true", help="Create missing tables")
    args = parser.parse_args()

    model_tables = collect_tables()

    missing_tables: List[Tuple[str, str]] = []
    missing_columns: List[Tuple[str, str, List[str]]] = []
    extra_columns: List[Tuple[str, str, List[str]]] = []

    for (schema, table_name), model_cols in sorted(model_tables.items()):
        if not table_exists(schema, table_name):
            missing_tables.append((schema, table_name))
            continue

        db_cols = get_db_columns(schema, table_name)
        missing = sorted(model_cols - db_cols)
        if missing:
            missing_columns.append((schema, table_name, missing))

        if args.include_extra:
            extra = sorted(db_cols - model_cols)
            if extra:
                extra_columns.append((schema, table_name, extra))

    if missing_tables:
        print("\nMissing tables:")
        for schema, table_name in missing_tables:
            print(f"  {schema}.{table_name}")

    if args.create_missing and missing_tables:
        create_missing_tables(missing_tables)
        print("\nCreated missing tables (if model metadata available).")

    if missing_columns:
        print("\nMissing columns:")
        for schema, table_name, cols in missing_columns:
            print(f"  {schema}.{table_name}: {', '.join(cols)}")

    if args.include_extra and extra_columns:
        print("\nExtra DB columns (not in models):")
        for schema, table_name, cols in extra_columns:
            print(f"  {schema}.{table_name}: {', '.join(cols)}")

    if not missing_tables and not missing_columns:
        print("\nOK: No missing tables or columns found.")
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
