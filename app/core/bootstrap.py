from __future__ import annotations
from app.core.mcp_registry import registry
from app.agents import (
    behavior_analytics_agent,
    evidence_reporting_agent,
    finops_agent,
    framework_mapping_agent,
    human_review_agent,
    incident_response_agent,
    intake_agent,
    predictive_risk_agent,
    retrieval_agent,
    threat_modeling_agent,
    triage_agent,
)


def register_default_tools() -> None:
    modules = [
        intake_agent,
        retrieval_agent,
        triage_agent,
        framework_mapping_agent,
        threat_modeling_agent,
        incident_response_agent,
        behavior_analytics_agent,
        predictive_risk_agent,
        finops_agent,
        evidence_reporting_agent,
        human_review_agent,
    ]
    for module in modules:
        try:
            module.register_tools(registry)
        except ValueError as exc:
            if "already registered" not in str(exc):
                raise
