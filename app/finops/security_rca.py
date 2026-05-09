from __future__ import annotations
from datetime import datetime, timezone
from app.core.schemas import MitreMapping, NistMapping, RcaArtifact, RcaChain


def build_security_rca(case_id: str, timeline: list[dict], nist: NistMapping, mitre: MitreMapping) -> RcaArtifact:
    chain = RcaChain(
        root_cause="Behavioral baseline drift or suspicious activity detected in the case window.",
        contributing_factors=[f"MITRE={','.join(mitre.techniques)}", f"NIST={','.join(nist.controls)}"],
        evidence=["evidence/rca/security_rca_report.json"],
        deterministic_steps=[
            "Reconstructed event timeline.",
            "Mapped event to MITRE ATT&CK techniques.",
            "Mapped event to NIST 800-53 control families.",
            "Prepared case for human review if confidence is low.",
        ],
    )
    return RcaArtifact(
        rca_id=f"rca-security-{datetime.now(timezone.utc).strftime('%Y%m%d')}-001",
        anomaly_type="security",
        detected_by="behavior_analytics_cusum_demo",
        severity="medium" if len(timeline) < 3 else "high",
        rca_chain=chain,
        confidence="medium",
        recommended_action="Review source identity, validate expected behavior, and preserve logs for IR review.",
        nist_controls_implicated=nist.controls,
        evidence_artifacts=["evidence/rca/security_rca_report.json"],
    )
