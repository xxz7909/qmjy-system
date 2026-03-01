"""
SQLAlchemy listeners for capturing data change logs.
"""

from datetime import date, datetime
from decimal import Decimal
from enum import Enum
from typing import Any, Dict, Optional, Set, Tuple

from sqlalchemy import event, inspect
from sqlalchemy.orm import Session

from app.logs.contextvars import get_current_request
from app.logs.diff import build_diff

_EXCLUDED_TABLES: Set[Tuple[str, str]] = {
    ("public", "logs"),
    ("public", "log_resources"),
    ("public", "alembic_version"),
}


def _normalize_value(value: Any) -> Any:
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    if isinstance(value, Decimal):
        return str(value)
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    if isinstance(value, dict):
        return {key: _normalize_value(val) for key, val in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [_normalize_value(val) for val in value]
    return value


def _get_table_info(instance: Any) -> Optional[Tuple[str, str]]:
    mapper = inspect(instance).mapper
    table = mapper.local_table
    schema = table.schema or "public"
    return schema, table.name


def _get_primary_key(instance: Any) -> Tuple[Optional[str], Dict[str, Any]]:
    mapper = inspect(instance).mapper
    pk_data: Dict[str, Any] = {}
    for column in mapper.primary_key:
        pk_data[column.key] = _normalize_value(getattr(instance, column.key, None))
    record_id = None
    if len(pk_data) == 1:
        value = next(iter(pk_data.values()))
        if value is not None:
            record_id = str(value)
    return record_id, pk_data


def _should_skip(instance: Any) -> bool:
    table_info = _get_table_info(instance)
    if not table_info:
        return True
    return table_info in _EXCLUDED_TABLES


def _build_full_snapshot(instance: Any) -> Dict[str, Any]:
    mapper = inspect(instance).mapper
    snapshot: Dict[str, Any] = {}
    for column in mapper.columns:
        snapshot[column.key] = _normalize_value(getattr(instance, column.key, None))
    return snapshot


def _build_update_snapshot(instance: Any) -> Optional[Tuple[Dict[str, Any], Dict[str, Any]]]:
    insp = inspect(instance)
    before: Dict[str, Any] = {}
    after: Dict[str, Any] = {}
    for column in insp.mapper.columns:
        attr = insp.attrs[column.key]
        history = attr.history
        if not history.has_changes():
            continue
        before_value = history.deleted[0] if history.deleted else getattr(instance, column.key, None)
        after_value = history.added[0] if history.added else getattr(instance, column.key, None)
        before[column.key] = _normalize_value(before_value)
        after[column.key] = _normalize_value(after_value)
    if not before and not after:
        return None
    return before, after


def _append_resource(request, payload: Dict[str, Any]) -> None:
    resources = getattr(request.state, "audit_resources", None)
    if resources is None:
        resources = []
        request.state.audit_resources = resources
    record_id = payload.get("record_id")
    if record_id is not None:
        for existing in resources:
            if (
                existing.get("schema_name") == payload.get("schema_name")
                and existing.get("table_name") == payload.get("table_name")
                and existing.get("record_id") == record_id
                and existing.get("op") == payload.get("op")
            ):
                return
    resources.append(payload)


def _collect_changes(session: Session) -> None:
    request = get_current_request()
    if request is None:
        return

    for instance in session.new:
        if _should_skip(instance):
            continue
        table_info = _get_table_info(instance)
        if not table_info:
            continue
        schema, table_name = table_info
        record_id, record_pk = _get_primary_key(instance)
        after_snapshot = _build_full_snapshot(instance)
        payload = {
            "schema_name": schema,
            "table_name": table_name,
            "record_id": record_id,
            "record_pk": record_pk or None,
            "op": "CREATE",
            "before": None,
            "after": after_snapshot,
            "diff": build_diff(None, after_snapshot),
        }
        _append_resource(request, payload)
        session.info.setdefault("audit_pending_inserts", []).append((payload, instance))

    for instance in session.deleted:
        if _should_skip(instance):
            continue
        table_info = _get_table_info(instance)
        if not table_info:
            continue
        schema, table_name = table_info
        record_id, record_pk = _get_primary_key(instance)
        before_snapshot = _build_full_snapshot(instance)
        payload = {
            "schema_name": schema,
            "table_name": table_name,
            "record_id": record_id,
            "record_pk": record_pk or None,
            "op": "DELETE",
            "before": before_snapshot,
            "after": None,
            "diff": build_diff(before_snapshot, None),
        }
        _append_resource(request, payload)

    for instance in session.dirty:
        if _should_skip(instance):
            continue
        if not session.is_modified(instance, include_collections=False):
            continue
        table_info = _get_table_info(instance)
        if not table_info:
            continue
        update_snapshots = _build_update_snapshot(instance)
        if not update_snapshots:
            continue
        before_snapshot, after_snapshot = update_snapshots
        schema, table_name = table_info
        record_id, record_pk = _get_primary_key(instance)
        payload = {
            "schema_name": schema,
            "table_name": table_name,
            "record_id": record_id,
            "record_pk": record_pk or None,
            "op": "UPDATE",
            "before": before_snapshot,
            "after": after_snapshot,
            "diff": build_diff(before_snapshot, after_snapshot),
        }
        _append_resource(request, payload)


def register_audit_listeners() -> None:
    if getattr(register_audit_listeners, "_installed", False):
        return
    event.listen(Session, "before_flush", lambda session, *_: _collect_changes(session))
    event.listen(Session, "after_flush", lambda session, *_: _finalize_inserts(session))
    register_audit_listeners._installed = True


def _finalize_inserts(session: Session) -> None:
    request = get_current_request()
    if request is None:
        session.info.pop("audit_pending_inserts", None)
        return

    pending = session.info.pop("audit_pending_inserts", [])
    for payload, instance in pending:
        record_id, record_pk = _get_primary_key(instance)
        if record_id and not payload.get("record_id"):
            payload["record_id"] = record_id
        if record_pk and not payload.get("record_pk"):
            payload["record_pk"] = record_pk
