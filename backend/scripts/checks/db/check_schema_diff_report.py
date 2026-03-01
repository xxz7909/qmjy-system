#!/usr/bin/env python3
# 用途: 输出 DB 表与模型表的差异报表（按 schema）。
# 用法: /opt/qm-system/.venv/bin/python /opt/qm-system/backend/scripts/checks/db/check_schema_diff_report.py
#      /opt/qm-system/.venv/bin/python /opt/qm-system/backend/scripts/checks/db/check_schema_diff_report.py --output /data/logs/schema-diff.txt
"""Report DB vs model tables by schema."""

import argparse
import importlib.util
import sys
from pathlib import Path
from typing import Dict, Set

from sqlalchemy import inspect

BACKEND_DIR = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BACKEND_DIR))

from app.core.database import engine, ensure_required_schemas, TQBase  # noqa: E402
from app.models import AccountBase  # noqa: E402
from app.models.market import MarketBase  # noqa: E402
from app.models.consult.face_to_face_check import ConsultBase  # noqa: E402


def _import_teaching_quality_models() -> None:
    tq_dir = BACKEND_DIR / "app" / "teaching_quality"
    if not tq_dir.exists():
        return

    for path in sorted(tq_dir.glob("*.py")):
        if path.name in {"__init__.py"}:
            continue
        if path.name.endswith("_api.py") or path.name.endswith("_api.py.bak"):
            continue
        if not (path.name.endswith("_db.py") or path.name == "TQhomeroom_daily_work.py"):
            continue

        module_name = f"app.teaching_quality.{path.stem}"
        if module_name in sys.modules:
            continue

        spec = importlib.util.spec_from_file_location(module_name, str(path))
        if not spec or not spec.loader:
            continue
        module = importlib.util.module_from_spec(spec)
        module.__package__ = "app.teaching_quality"
        sys.modules[module_name] = module
        spec.loader.exec_module(module)


def _import_missing_model_modules() -> None:
    # Ensure models not exported in __init__ are registered
    try:
        from app.models import new_student_loss_detail  # noqa: F401
    except Exception:
        pass
    try:
        from app.models import press_interview_header_config  # noqa: F401
    except Exception:
        pass
    try:
        from app.models.consult import channel_agent_data  # noqa: F401
    except Exception:
        pass


def collect_model_tables() -> Dict[str, Set[str]]:
    tables: Dict[str, Set[str]] = {}

    def add_metadata(metadata) -> None:
        for table in metadata.tables.values():
            schema = table.schema or "public"
            tables.setdefault(schema, set()).add(table.name)

    _import_missing_model_modules()
    _import_teaching_quality_models()

    add_metadata(AccountBase.metadata)
    add_metadata(MarketBase.metadata)
    add_metadata(ConsultBase.metadata)
    add_metadata(TQBase.metadata)

    return tables


def get_db_tables(schema: str) -> Set[str]:
    inspector = inspect(engine)
    tables = set(inspector.get_table_names(schema=schema))
    views = set(inspector.get_view_names(schema=schema))
    return tables | views


def format_section(schema: str, db_tables: Set[str], model_tables: Set[str]) -> str:
    missing = sorted(model_tables - db_tables)
    extra = sorted(db_tables - model_tables)

    lines = []
    lines.append(f"\n=== {schema} ===")
    lines.append(f"DB tables ({len(db_tables)}):")
    for name in sorted(db_tables):
        lines.append(f"  - {name}")
    lines.append(f"Model tables ({len(model_tables)}):")
    for name in sorted(model_tables):
        lines.append(f"  - {name}")

    lines.append("Missing in DB:")
    if missing:
        for name in missing:
            lines.append(f"  - {name}")
    else:
        lines.append("  - (none)")

    lines.append("Extra in DB:")
    if extra:
        for name in extra:
            lines.append(f"  - {name}")
    else:
        lines.append("  - (none)")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Report DB vs model tables by schema")
    parser.add_argument("--output", type=str, default=None, help="Write report to file")
    args = parser.parse_args()

    ensure_required_schemas()
    model_tables = collect_model_tables()
    schemas = ["market", "consult", "academic", "teaching_quality"]

    sections = []
    for schema in schemas:
        db_tables = get_db_tables(schema)
        model_tables_for_schema = model_tables.get(schema, set())
        sections.append(format_section(schema, db_tables, model_tables_for_schema))

    report = "\n".join(sections).lstrip()
    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(report + "\n", encoding="utf-8")
        print(f"Report written to: {output_path}")
    else:
        print(report)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
