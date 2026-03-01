"""
Audit log writer and helpers.
"""

import uuid
from typing import Any, Dict, List, Optional, Tuple

from starlette.requests import Request

from app.core.database import SessionLocal
from app.models.audit_log import LogEntry, LogResource
from app.models.user import User


def _get_client_ip(request: Request) -> Optional[str]:
    forwarded_for = request.headers.get("X-Forwarded-For")
    if forwarded_for:
        return forwarded_for.split(",")[0].strip()
    if request.client:
        return request.client.host
    return None


def _extract_user_info(request: Request) -> Tuple[Optional[int], Optional[str], Optional[str]]:
    raw_user_id = getattr(request.state, "user_id", None)
    username = getattr(request.state, "username", None)
    real_name = getattr(request.state, "real_name", None)

    user_id: Optional[int] = None
    if isinstance(raw_user_id, int):
        user_id = raw_user_id
    elif isinstance(raw_user_id, str) and raw_user_id.isdigit():
        user_id = int(raw_user_id)
    elif username is None and isinstance(raw_user_id, str):
        username = raw_user_id

    return user_id, username, real_name


def _build_resource_summary(resources: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    if not resources:
        return None
    tables = []
    record_ids = []
    for resource in resources:
        schema_name = resource.get("schema_name")
        table_name = resource.get("table_name")
        if schema_name and table_name:
            tables.append(f"{schema_name}.{table_name}")
        record_id = resource.get("record_id")
        if record_id:
            record_ids.append(record_id)
    return {
        "tables": sorted(set(tables)),
        "record_ids": record_ids,
    }


def write_audit_log(
    *,
    request: Request,
    status_code: int,
    latency_ms: int,
    error_message: Optional[str] = None,
) -> None:
    action_payload = getattr(request.state, "audit_action", {}) or {}
    resources = getattr(request.state, "audit_resources", []) or []

    action = action_payload.get("action") or f"{request.method} {request.url.path}"
    action_display = action_payload.get("action_display")
    action_category = action_payload.get("action_category")
    module = action_payload.get("module")
    resource_summary = action_payload.get("resource_summary") or _build_resource_summary(resources)
    extra = action_payload.get("extra")

    user_id, username, real_name = _extract_user_info(request)
    request_id = getattr(request.state, "request_id", None) or request.headers.get("X-Request-Id")
    if not request_id:
        request_id = uuid.uuid4().hex

    log_data = {
        "user_id": user_id,
        "username": username,
        "real_name": real_name,
        "action": action,
        "action_display": action_display,
        "action_category": action_category,
        "module": module,
        "endpoint": request.url.path,
        "method": request.method,
        "status_code": status_code,
        "latency_ms": latency_ms,
        "ip": _get_client_ip(request),
        "user_agent": request.headers.get("User-Agent"),
        "request_id": request_id,
        "success": error_message is None and status_code < 400,
        "error_message": error_message,
        "resource_summary": resource_summary,
        "extra": extra,
    }

    session = SessionLocal()
    try:
        if real_name is None:
            if user_id is not None:
                user = session.query(User).filter(User.user_id == user_id).first()
                if user:
                    real_name = user.real_name
            elif username:
                user = session.query(User).filter(User.username == username).first()
                if user:
                    real_name = user.real_name
            log_data["real_name"] = real_name
        log_entry = LogEntry(**log_data)
        session.add(log_entry)
        session.flush()
        for resource in resources:
            resource_data = dict(resource)
            if not resource_data.get("schema_name"):
                resource_data["schema_name"] = "public"
            if not resource_data.get("table_name") or not resource_data.get("op"):
                continue
            resource_data["log_id"] = log_entry.id
            session.add(LogResource(**resource_data))
        session.commit()
    except Exception:
        session.rollback()
    finally:
        session.close()
