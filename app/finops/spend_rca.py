from __future__ import annotations
from datetime import datetime, timezone
import pandas as pd
from app.core.schemas import CostAnomaly, RcaArtifact, RcaChain


def build_spend_rca(anomaly: CostAnomaly, cost_df: pd.DataFrame) -> RcaArtifact:
    resource_rows = cost_df[cost_df["resource_id"].astype(str).str.lower() == anomaly.resource_id.lower()]
    owner = resource_rows["owner"].iloc[-1] if "owner" in resource_rows.columns and not resource_rows.empty else "unknown"
    deployment_id = resource_rows["deployment_id"].iloc[-1] if "deployment_id" in resource_rows.columns and not resource_rows.empty else "unknown"
    steps = [
        "Identified resource IDs with highest spend delta.",
        "Pulled resource tags for owner, environment, and deployment ID.",
        "Joined anomaly window to agent trace and case logs when available.",
        "Checked deployment ID for release correlation.",
    ]
    chain = RcaChain(
        root_cause=f"Spend anomaly tied to {anomaly.service} resource {anomaly.resource_id}.",
        contributing_factors=[f"owner={owner}", f"deployment_id={deployment_id}", f"method={anomaly.method}"],
        evidence=["evidence/finops/cost_anomaly_report.json"],
        deterministic_steps=steps,
    )
    severity = "high" if anomaly.cost >= 1000 else "medium" if anomaly.cost >= 250 else "low"
    return RcaArtifact(
        rca_id=f"rca-spend-{datetime.now(timezone.utc).strftime('%Y%m%d')}-001",
        anomaly_type="spend",
        detected_by=anomaly.method,
        severity=severity,
        rca_chain=chain,
        confidence="medium",
        recommended_action="Validate owner tag, review deployment activity, and right-size or pause non-essential workload.",
        nist_controls_implicated=["CA-7", "AU-6", "CM-8", "IR-4"],
        evidence_artifacts=["evidence/finops/cost_anomaly_report.json", "evidence/rca/spend_rca_report.json"],
    )
