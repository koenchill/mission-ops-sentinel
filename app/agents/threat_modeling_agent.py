from __future__ import annotations
from app.core.schemas import ThreatModel
from app.core.audit_logger import log_tool_call


class ThreatModelingAgent:
    name = "threat_modeling"

    def model_threat(self, case_id: str, event: dict, mitre_techniques: list[str] | None = None) -> ThreatModel:
        techniques = mitre_techniques or []
        output = ThreatModel(
            case_id=case_id,
            attack_surface=["identity", "agent-runtime", "cloud-cost-plane"],
            likely_attack_path=techniques or ["T1078"],
            assumptions=["Demo mode uses deterministic threat modeling."],
            confidence=0.76,
        )
        log_tool_call(self.name, "model_threat", event, confidence=output.confidence, case_id=case_id)
        return output


def register_tools(registry):
    agent = ThreatModelingAgent()
    registry.register("model_threat", agent.name, "Analyze threat surface and likely attack path", agent.model_threat)
