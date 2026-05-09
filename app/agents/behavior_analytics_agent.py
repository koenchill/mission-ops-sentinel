from __future__ import annotations
from app.core.schemas import BehaviorScore
from app.core.audit_logger import log_tool_call


class BehaviorAnalyticsAgent:
    name = "behavior_analytics"
    threshold = 0.70

    def get_behavior_score(self, case_id: str, window_events: list[dict]) -> BehaviorScore:
        high_signals = sum(1 for event in window_events if any(token in str(event).lower() for token in ["failed", "privilege", "exfiltration", "anomaly"]))
        score = min(100.0, 25.0 + high_signals * 20.0)
        confidence = 0.74 if window_events else 0.5
        output = BehaviorScore(
            case_id=case_id,
            anomaly_score=score,
            score_suppressed=confidence < self.threshold,
            confidence=confidence,
            security_rca_summary="CUSUM-style demo score based on event signal frequency.",
        )
        log_tool_call(self.name, "get_behavior_score", window_events, confidence=confidence, case_id=case_id)
        return output


def register_tools(registry):
    agent = BehaviorAnalyticsAgent()
    registry.register("get_behavior_score", agent.name, "Return anomaly score and security RCA summary", agent.get_behavior_score)
