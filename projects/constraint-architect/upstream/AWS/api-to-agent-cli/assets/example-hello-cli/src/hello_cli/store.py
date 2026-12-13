"""In-memory store standing in for a backend service.

A real CLI would replace this with HTTP calls to the underlying REST API.
The shape of the calls (resolve → mutate → notify) is what matters for the example.
"""
from __future__ import annotations
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import Optional


@dataclass
class Todo:
    id: str
    title: str
    priority: str = "normal"
    status: str = "open"  # open | done | archived
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    notes: str = ""

    def to_dict(self) -> dict:
        return asdict(self)


# Module-level demo state — pre-populated so the example produces visible output.
_STATE: dict[str, Todo] = {
    "TD-001": Todo(id="TD-001", title="ship the skill", priority="high", status="open"),
    "TD-002": Todo(id="TD-002", title="write the audit report", priority="normal", status="open"),
    "TD-003": Todo(id="TD-003", title="record demo video", priority="low", status="done"),
    "TD-004": Todo(id="TD-004", title="archived old item", priority="low", status="archived"),
}
_NEXT_ID = 5


def list_todos(status: Optional[str] = None) -> list[Todo]:
    items = list(_STATE.values())
    if status:
        items = [t for t in items if t.status == status]
    return items


def get_todo(todo_id: str) -> Optional[Todo]:
    return _STATE.get(todo_id)


def create_todo(title: str, priority: str = "normal", notes: str = "") -> Todo:
    global _NEXT_ID
    new_id = f"TD-{_NEXT_ID:03d}"
    _NEXT_ID += 1
    todo = Todo(id=new_id, title=title, priority=priority, notes=notes)
    _STATE[new_id] = todo
    return todo


def update_todo_status(todo_id: str, new_status: str) -> Todo:
    todo = _STATE[todo_id]
    todo.status = new_status
    return todo


def send_completion_notification(todo_id: str) -> bool:
    # Stand-in for a notification API call.
    return True
