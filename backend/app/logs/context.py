"""
Request-scoped audit logging helpers.
"""

from typing import Any, Dict, Optional

from starlette.requests import Request


class AuditLogger:
    def __init__(self, request: Request):
        self.request = request

    def set_action(
        self,
        *,
        action: str,
        action_display: Optional[str] = None,
        action_category: Optional[str] = None,
        module: Optional[str] = None,
        resource_summary: Optional[Dict[str, Any]] = None,
        extra: Optional[Dict[str, Any]] = None,
    ) -> None:
        self.request.state.audit_action = {
            "action": action,
            "action_display": action_display,
            "action_category": action_category,
            "module": module,
            "resource_summary": resource_summary,
            "extra": extra,
        }

    def add_resource(self, resource: Optional[Dict[str, Any]] = None, **kwargs: Any) -> None:
        resources = getattr(self.request.state, "audit_resources", None)
        if resources is None:
            resources = []
            self.request.state.audit_resources = resources
        payload = resource or {}
        if kwargs:
            payload.update(kwargs)
        if payload:
            resources.append(payload)


def get_audit_logger(request: Request) -> AuditLogger:
    return AuditLogger(request)
