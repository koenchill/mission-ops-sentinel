from __future__ import annotations
import json
from pathlib import Path
import pandas as pd
from app.core.schemas import FinOpsSummary
from app.finops.budget_alerts import evaluate_budget
from app.finops.cost_anomaly_detection import CostAnomalyDetector
from app.finops.cost_collector import CostCollector
from app.finops.cost_forecasting import forecast_month_end
from app.finops.spend_rca import build_spend_rca
from app.finops.resource_tag_validator import validate_tags
from app.finops.advisor_recommendations import estimate_savings, find_idle_resources
from app.core.audit_logger import log_tool_call


class FinOpsAgent:
    name = "finops"

    def __init__(self, budget: float = 20000.0):
        self.budget = budget
        self.collector = CostCollector()
        self.detector = CostAnomalyDetector()

    def get_finops_summary(self, period: str, cost_csv: str | Path = "data/sample/azure_cost_export_sample.csv") -> FinOpsSummary:
        df = self.collector.load_csv(cost_csv)
        period_df = df[df["date"].str.startswith(period)].copy()
        total_spend = float(period_df["cost"].sum().round(2))
        forecast = forecast_month_end(period_df)
        budget = evaluate_budget(total_spend, self.budget)
        anomalies = self.detector.detect(period_df)
        rca = [build_spend_rca(anomaly, period_df).model_dump(mode="json") for anomaly in anomalies[:5]]
        tags = validate_tags(period_df)
        idle = find_idle_resources(period_df)
        summary = FinOpsSummary(
            period=period,
            total_spend=total_spend,
            forecasted_month_end=forecast,
            budget_utilization_pct=budget["budget_utilization_pct"],
            anomalies=anomalies,
            spend_rca=rca,
            cost_per_case_avg=self.compute_cost_per_incident(total_spend, active_cases=25),
            idle_resources=idle,
            advisor_savings_opportunity=estimate_savings(period_df),
            tag_compliance_pct=tags["tag_compliance_pct"],
        )
        self._write_evidence(summary, budget, tags)
        log_tool_call(self.name, "get_finops_summary", {"period": period}, case_id=None)
        return summary

    def compute_cost_per_incident(self, total_spend: float, active_cases: int) -> float:
        return round(total_spend / max(active_cases, 1), 2)

    def _write_evidence(self, summary: FinOpsSummary, budget: dict, tags: dict) -> None:
        Path("evidence/finops").mkdir(parents=True, exist_ok=True)
        Path("evidence/rca").mkdir(parents=True, exist_ok=True)
        (Path("evidence/finops") / "monthly_cost_report.json").write_text(summary.model_dump_json(indent=2), encoding="utf-8")
        (Path("evidence/finops") / "budget_alerts.json").write_text(json.dumps(budget, indent=2), encoding="utf-8")
        (Path("evidence/finops") / "cost_anomaly_report.json").write_text(json.dumps([a.model_dump() for a in summary.anomalies], indent=2), encoding="utf-8")
        (Path("evidence/finops") / "tag_compliance_report.json").write_text(json.dumps(tags, indent=2), encoding="utf-8")
        (Path("evidence/finops") / "advisor_recommendations.json").write_text(json.dumps({"idle_resources": summary.idle_resources, "savings": summary.advisor_savings_opportunity}, indent=2), encoding="utf-8")
        (Path("evidence/finops") / "cost_per_case_report.json").write_text(json.dumps({"cost_per_case_avg": summary.cost_per_case_avg}, indent=2), encoding="utf-8")
        (Path("evidence/finops") / "token_usage_report.json").write_text(json.dumps({"status": "demo", "source": "audit_log.jsonl"}, indent=2), encoding="utf-8")
        (Path("evidence/rca") / "spend_rca_report.json").write_text(json.dumps(summary.spend_rca, indent=2), encoding="utf-8")


def register_tools(registry):
    agent = FinOpsAgent()
    registry.register("get_finops_summary", agent.name, "Return spend summary, anomalies, and spend RCA", agent.get_finops_summary)
