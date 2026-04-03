from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def usage_logging_enabled() -> bool:
    toggle = os.getenv("TOOLFORGE_ENABLE_USAGE_LOGGING", "true").strip().lower()
    return toggle not in {"0", "false", "no", "off"}


def _usage_log_path() -> Path:
    configured = os.getenv("TOOLFORGE_USAGE_LOG", "usage.log")
    path = Path(configured)
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def log_usage(event: str, details: dict[str, Any] | None = None) -> None:
    if not usage_logging_enabled():
        return
    payload = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event": event,
        "details": details or {},
    }
    path = _usage_log_path()
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(payload) + "\n")
