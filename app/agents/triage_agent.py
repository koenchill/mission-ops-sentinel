from __future__ import annotations
from app.core.schemas import TriageOutput
from app.core.audit_logger import log_tool_call

KEYWORDS = {
    "critical": ["exfiltration", "ransomware", "privilege escalation", "data loss"],
    "high": ["malware", "unauthorized", "public exposure", "policy violation"],
    "medium": ["anomaly", "failed login", "misconfiguration", "budget"],
}


class TriageAgent:
    name = "triage"
    threshold = 0.75

    def classify_triage(self, case_id: str, event: dict) -> TriageOutput:
        text = " ".join(str(v).lower() for v in event.values())
        priority = "low"
        severity = 3
        confidence = 0.78
        for level, words in KEYWORDS.items():
            if any(word in text for word in words):
                priority = level
                severity = {"critical": 10, "high": 8, "medium": 5}[level]
                confidence = {"critical": 0.9, "high": 0.84, "medium": 0.8}[level]
                break
        output = TriageOutput(
            case_id=case_id,
            priority=priority,
            severity=severity,
            confidence=confidence,
            reasoning=f"Rule-based triage selected {priority} based on event content.",
            fallback_triggered=confidence < self.threshold,
        )
        log_tool_call(self.name, "classify_triage", event, confidence=confidence, case_id=case_id)
        return output


def register_tools(registry):
    agent = TriageAgent()
    registry.register("classify_triage", agent.name, "Classify event priority and severity", agent.classify_triage)
