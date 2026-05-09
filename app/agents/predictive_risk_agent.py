from __future__ import annotations
from app.core.schemas import BehaviorScore, FinOpsSummary, RiskForecast
from app.core.audit_logger import log_tool_call


class PredictiveRiskAgent:
    name = "predictive_risk"
    threshold = 0.72

    def get_risk_forecast(self, case_id: str, behavior_score: BehaviorScore | None = None, finops_summary: FinOpsSummary | None = None) -> RiskForecast:
        base = behavior_score.anomaly_score if behavior_score else 35.0
        spend_signal = "low"
        if finops_summary and finops_summary.budget_utilization_pct >= 90:
            spend_signal = "high"
            base += 15
        elif finops_summary and finops_summary.anomalies:
            spend_signal = "medium"
            base += 8
        confidence = 0.78 if behavior_score else 0.7
        output = RiskForecast(
            case_id=case_id,
            forecasted_risk_score=min(100.0, base),
            spend_risk_signal=spend_signal,
            confidence=confidence,
            uncertainty_flag=confidence < self.threshold,
        )
        log_tool_call(self.name, "get_risk_forecast", {"behavior": behavior_score, "finops": finops_summary}, confidence=confidence, case_id=case_id)
        return output


def register_tools(registry):
    agent = PredictiveRiskAgent()
    registry.register("get_risk_forecast", agent.name, "Forecast risk score and spend-risk signal", agent.get_risk_forecast)
