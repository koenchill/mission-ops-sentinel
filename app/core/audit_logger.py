from __future__ import annotations
import hashlib
import json
from pathlib import Path
from typing import Any
from app.core.schemas import AuditEntry

AUDIT_PATH = Path("evidence/eval/audit_log.jsonl")


def stable_hash(payload: Any) -> str:
    raw = json.dumps(payload, sort_keys=True, default=str).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


class AuditLogger:
    def __init__(self, path: Path = AUDIT_PATH):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def write(self, entry: AuditEntry) -> AuditEntry:
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(entry.model_dump_json() + "\n")
        return entry


def log_tool_call(agent: str, tool: str, payload: Any, confidence: float | None = None, case_id: str | None = None) -> AuditEntry:
    entry = AuditEntry(
        agent=agent,
        tool_called=tool,
        input_hash=stable_hash(payload),
        confidence=confidence,
        case_id=case_id,
    )
    return AuditLogger().write(entry)
