from __future__ import annotations
import json
from pathlib import Path
from app.core.schemas import EvidenceBundle
from app.core.audit_logger import log_tool_call


class EvidenceReportingAgent:
    name = "evidence_reporting"

    def package_evidence(self, case_id: str, artifacts: list[str], nist_controls: list[str], summary: str) -> EvidenceBundle:
        bundle = EvidenceBundle(case_id=case_id, artifacts=artifacts, nist_controls=nist_controls, summary=summary)
        path = Path("evidence/eval") / f"{case_id}_evidence_bundle.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(bundle.model_dump_json(indent=2), encoding="utf-8")
        log_tool_call(self.name, "package_evidence", bundle.model_dump(), case_id=case_id)
        return bundle

    def generate_report(self, case_id: str, report_type: str = "executive", context: dict | None = None) -> dict:
        report = {
            "case_id": case_id,
            "report_type": report_type,
            "summary": "MissionOps Sentinel generated an audit-ready report from structured evidence.",
            "context": context or {},
        }
        path = Path("evidence/eval") / f"{case_id}_{report_type}_report.json"
        path.write_text(json.dumps(report, indent=2), encoding="utf-8")
        log_tool_call(self.name, "generate_report", report, case_id=case_id)
        return report


def register_tools(registry):
    agent = EvidenceReportingAgent()
    registry.register("package_evidence", agent.name, "Bundle artifacts into an ATO evidence package", agent.package_evidence)
    registry.register("generate_report", agent.name, "Generate executive or audit report", agent.generate_report)
