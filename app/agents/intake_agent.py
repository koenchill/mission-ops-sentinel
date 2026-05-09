from __future__ import annotations
from datetime import datetime, timezone
from uuid import uuid4
from app.core.guardrails import sanitize_text
from app.core.schemas import IntakeOutput
from app.core.audit_logger import log_tool_call


class IntakeAgent:
    name = "intake"

    def ingest_event(self, raw_event: dict) -> IntakeOutput:
        case_id = raw_event.get("case_id") or f"case-{uuid4().hex[:8]}"
        normalized = dict(raw_event)
        normalized["case_id"] = case_id
        normalized["timestamp_utc"] = raw_event.get("timestamp_utc") or datetime.now(timezone.utc).isoformat()
        redacted: list[str] = []
        for key, value in list(normalized.items()):
            if isinstance(value, str):
                normalized[key], hits = sanitize_text(value)
                redacted.extend(hits)
        output = IntakeOutput(case_id=case_id, normalized_event=normalized, redacted_fields=sorted(set(redacted)))
        log_tool_call(self.name, "ingest_event", normalized, case_id=case_id)
        return output


def register_tools(registry):
    agent = IntakeAgent()
    registry.register("ingest_event", agent.name, "Normalize raw events and assign case IDs", agent.ingest_event)
