"""In-memory history of the most recent calculations."""
from collections import deque
from datetime import datetime, timezone
from threading import Lock

_entries: deque = deque(maxlen=10)
_lock = Lock()


def record(operation: str, expression: str, result) -> None:
    with _lock:
        _entries.appendleft({
            "operation": operation,
            "expression": expression,
            "result": result,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })


def get_all() -> list[dict]:
    with _lock:
        return list(_entries)


def clear() -> None:
    with _lock:
        _entries.clear()
