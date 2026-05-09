from __future__ import annotations
from typing import Any, TypedDict
from app.core.schemas import (
    AuditEntry, BehaviorScore, EvidenceBundle, FinOpsSummary, IntakeOutput,
    MitreMapping, NistMapping, RcaArtifact, ReviewStatus, RiskForecast,
    ThreatModel, TriageOutput,
)


class SentinelState(TypedDict, total=False):
    case_id: str
    raw_event: dict[str, Any]
    normalized_event: dict[str, Any]
    intake_output: IntakeOutput
    triage_output: TriageOutput
    nist_mapping: NistMapping
    mitre_mapping: MitreMapping
    threat_model: ThreatModel
    behavior_score: BehaviorScore
    risk_forecast: RiskForecast
    finops_summary: FinOpsSummary
    rca_findings: list[RcaArtifact]
    evidence_bundle: EvidenceBundle
    review_status: ReviewStatus
    audit_log: list[AuditEntry]
