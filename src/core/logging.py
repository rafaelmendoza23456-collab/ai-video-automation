from __future__ import annotations

import json
import logging
import re
from datetime import UTC, datetime
from typing import Any

from core.ids import current_trace_context

_SECRET_KEY = re.compile(
    r"(password|passwd|secret|token|api[_-]?key|authorization|credential)", re.I
)
_BEARER = re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/=-]+")
_KEY_VALUE = re.compile(
    r"(?i)\b(api[_-]?key|access[_-]?token|refresh[_-]?token|password|secret)"
    r"(\s*[:=]\s*)(['\"]?)[A-Za-z0-9._~+/=-]{6,}\3"
)


def redact(value: Any, *, key: str = "") -> Any:
    if _SECRET_KEY.search(key):
        return "[REDACTED]"
    if isinstance(value, dict):
        return {str(k): redact(v, key=str(k)) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [redact(item) for item in value]
    if isinstance(value, str):
        value = _BEARER.sub("Bearer [REDACTED]", value)
        return _KEY_VALUE.sub(r"\1\2[REDACTED]", value)
    if value is None or isinstance(value, (bool, int, float)):
        return value
    return str(value)


class JsonLogFormatter(logging.Formatter):
    def __init__(self, service_name: str) -> None:
        super().__init__()
        self.service_name = service_name

    def format(self, record: logging.LogRecord) -> str:
        trace = current_trace_context()
        payload: dict[str, Any] = {
            "timestamp": datetime.fromtimestamp(record.created, tz=UTC).isoformat(),
            "level": record.levelname,
            "service": self.service_name,
            "message": record.getMessage(),
            "job_id": str(trace.job_id) if trace.job_id else None,
            "task_id": str(trace.task_id) if trace.task_id else None,
            "asset_id": str(trace.asset_id) if trace.asset_id else None,
            "trace_id": str(trace.trace_id) if trace.trace_id else None,
        }
        for key in ("agent", "event", "provider", "error_category"):
            if hasattr(record, key):
                payload[key] = getattr(record, key)
        if record.exc_info:
            payload["exception"] = self.formatException(record.exc_info)
        return json.dumps(redact(payload), ensure_ascii=False, separators=(",", ":"))


def configure_logging(*, level: str = "INFO", service_name: str = "ai-video-automation") -> None:
    handler = logging.StreamHandler()
    handler.setFormatter(JsonLogFormatter(service_name))
    root = logging.getLogger()
    root.handlers.clear()
    root.addHandler(handler)
    root.setLevel(level.upper())
