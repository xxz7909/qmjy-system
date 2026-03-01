"""
Middleware for writing audit logs.
"""

import time
from typing import Iterable

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

from app.logs.contextvars import reset_current_request, set_current_request
from app.logs.service import write_audit_log


class AuditLogMiddleware(BaseHTTPMiddleware):
    EXCLUDE_PREFIXES: Iterable[str] = (
        "/docs",
        "/redoc",
        "/openapi.json",
        "/health",
    )

    async def dispatch(self, request: Request, call_next):
        if request.method == "OPTIONS":
            return await call_next(request)

        for prefix in self.EXCLUDE_PREFIXES:
            if request.url.path == prefix or request.url.path.startswith(prefix + "/"):
                return await call_next(request)

        token = set_current_request(request)
        start_time = time.perf_counter()
        response = None
        error_message = None

        request_id = request.headers.get("X-Request-Id")
        if request_id:
            request.state.request_id = request_id

        try:
            response = await call_next(request)
            return response
        except Exception as exc:
            error_message = str(exc)
            raise
        finally:
            if response is None:
                status_code = 500
            else:
                status_code = response.status_code
                if getattr(request.state, "request_id", None):
                    response.headers["X-Request-Id"] = request.state.request_id
            latency_ms = int((time.perf_counter() - start_time) * 1000)
            try:
                write_audit_log(
                    request=request,
                    status_code=status_code,
                    latency_ms=latency_ms,
                    error_message=error_message,
                )
            except Exception:
                pass
            reset_current_request(token)
