from __future__ import annotations
from app.core.schemas import MitreMapping, NistMapping
from app.core.audit_logger import log_tool_call

NIST_RULES = {
    "login": ["AC-2", "AC-6", "IA-2", "AU-2"],
    "privilege": ["AC-6", "CM-5", "AU-6"],
    "exfiltration": ["SI-4", "IR-4", "AU-6"],
    "cost": ["CA-7", "AU-6", "CM-8"],
    "budget": ["CA-7", "AU-6"],
    "default": ["CA-7", "SI-4", "AU-6"],
}

MITRE_RULES = {
    "login": (["T1110"], ["Credential Access"]),
    "privilege": (["T1068", "T1078"], ["Privilege Escalation", "Defense Evasion"]),
    "exfiltration": (["T1041"], ["Exfiltration"]),
    "malware": (["T1204", "T1059"], ["Execution"]),
    "default": (["T1078"], ["Defense Evasion"]),
}


class FrameworkMappingAgent:
    name = "framework_mapping"
    threshold = 0.80

    def map_to_nist(self, case_id: str, finding: dict) -> NistMapping:
        text = " ".join(str(v).lower() for v in finding.values())
        controls = NIST_RULES["default"]
        confidence = 0.81
        for key, mapped in NIST_RULES.items():
            if key != "default" and key in text:
                controls = mapped
                confidence = 0.88
                break
        families = sorted({control.split("-")[0] for control in controls})
        output = NistMapping(case_id=case_id, controls=controls, control_families=families, confidence=confidence, review_required=confidence < self.threshold)
        log_tool_call(self.name, "map_to_nist", finding, confidence=confidence, case_id=case_id)
        return output

    def map_to_mitre(self, case_id: str, finding: dict) -> MitreMapping:
        text = " ".join(str(v).lower() for v in finding.values())
        techniques, tactics = MITRE_RULES["default"]
        confidence = 0.81
        for key, mapped in MITRE_RULES.items():
            if key != "default" and key in text:
                techniques, tactics = mapped
                confidence = 0.87
                break
        output = MitreMapping(case_id=case_id, techniques=techniques, tactics=tactics, confidence=confidence, review_required=confidence < self.threshold)
        log_tool_call(self.name, "map_to_mitre", finding, confidence=confidence, case_id=case_id)
        return output


def register_tools(registry):
    agent = FrameworkMappingAgent()
    registry.register("map_to_nist", agent.name, "Map findings to NIST 800-53 Rev. 5 controls", agent.map_to_nist)
    registry.register("map_to_mitre", agent.name, "Map findings to MITRE ATT&CK techniques", agent.map_to_mitre)
