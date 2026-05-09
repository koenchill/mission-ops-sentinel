from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Literal, Optional
from pydantic import BaseModel, Field


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class AuditEntry(BaseModel):
    timestamp: datetime = Field(default_factory=utc_now)
    agent: str
    tool_called: Optional[str] = None
    model: str = "deterministic"
    model_version: str = "local-v1"
    input_token_count: int = 0
    output_token_count: int = 0
    input_hash: str
    output_schema_valid: bool = True
    confidence: Optional[float] = None
    fallback_triggered: bool = False
    case_id: Optional[str] = None


class IntakeOutput(BaseModel):
    case_id: str
    normalized_event: dict[str, Any]
    redacted_fields: list[str] = []


class TriageOutput(BaseModel):
    case_id: str
    priority: Literal["critical", "high", "medium", "low"]
    severity: int = Field(ge=1, le=10)
    confidence: float = Field(ge=0.0, le=1.0)
    reasoning: str
    fallback_triggered: bool = False


class NistMapping(BaseModel):
    case_id: str
    controls: list[str]
    control_families: list[str]
    confidence: float = Field(ge=0.0, le=1.0)
    review_required: bool = False


class MitreMapping(BaseModel):
    case_id: str
    techniques: list[str]
    tactics: list[str]
    confidence: float = Field(ge=0.0, le=1.0)
    review_required: bool = False


class ThreatModel(BaseModel):
    case_id: str
    attack_surface: list[str]
    likely_attack_path: list[str]
    assumptions: list[str] = []
    confidence: float = Field(ge=0.0, le=1.0)


class IncidentResponsePlan(BaseModel):
    case_id: str
    playbook_id: str
    recommended_steps: list[str]
    requires_human_approval: bool = True


class BehaviorScore(BaseModel):
    case_id: str
    anomaly_score: float
    score_suppressed: bool = False
    confidence: float = Field(ge=0.0, le=1.0)
    security_rca_summary: str = ""


class RiskForecast(BaseModel):
    case_id: str
    forecasted_risk_score: float = Field(ge=0.0, le=100.0)
    spend_risk_signal: Literal["low", "medium", "high"]
    confidence: float = Field(ge=0.0, le=1.0)
    uncertainty_flag: bool = False


class CostRecord(BaseModel):
    date: str
    service: str
    resource_id: str
    cost: float
    currency: str = "USD"
    environment: str = "unknown"
    owner: str = "unknown"
    deployment_id: str = "unknown"
    tags: dict[str, str] = {}


class CostAnomaly(BaseModel):
    resource_id: str
    service: str
    date: str
    cost: float
    method: Literal["isolation_forest", "rolling_z_score", "both"]
    score: float
    reason: str


class FinOpsSummary(BaseModel):
    period: str
    total_spend: float
    forecasted_month_end: float
    budget_utilization_pct: float
    anomalies: list[CostAnomaly] = []
    spend_rca: list[dict[str, Any]] = []
    cost_per_case_avg: float = 0.0
    idle_resources: list[dict[str, Any]] = []
    advisor_savings_opportunity: float = 0.0
    tag_compliance_pct: float = 0.0


class RcaChain(BaseModel):
    root_cause: str
    contributing_factors: list[str]
    evidence: list[str]
    deterministic_steps: list[str]


class RcaArtifact(BaseModel):
    rca_id: str
    anomaly_type: Literal["spend", "security"]
    detected_at: datetime = Field(default_factory=utc_now)
    detected_by: str
    severity: Literal["low", "medium", "high", "critical"]
    rca_chain: RcaChain
    confidence: Literal["low", "medium", "high"]
    recommended_action: str
    status: Literal["open", "under-review", "resolved", "false-positive"] = "open"
    nist_controls_implicated: list[str]
    evidence_artifacts: list[str]
    model_used: str = "deterministic"
    model_version: str = "local-v1"


class EvidenceBundle(BaseModel):
    case_id: str
    generated_at: datetime = Field(default_factory=utc_now)
    artifacts: list[str]
    nist_controls: list[str]
    summary: str


class ReviewStatus(BaseModel):
    case_id: str
    status: Literal["pending", "resolved", "false-positive", "escalated"] = "pending"
    reviewer: Optional[str] = None
    disposition_notes: Optional[str] = None


class RagQualityReport(BaseModel):
    context_recall: float
    faithfulness: float
    answer_relevance: float
    passed: bool
