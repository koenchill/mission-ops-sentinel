from __future__ import annotations
from app.core.schemas import IncidentResponsePlan
from app.core.audit_logger import log_tool_call


class IncidentResponseAgent:
    name = "incident_response"

    def execute_playbook(self, case_id: str, severity: str, context: dict) -> IncidentResponsePlan:
        steps = [
            "Confirm event scope and affected resources.",
            "Preserve logs and evidence artifacts.",
            "Contain affected identity or workload.",
            "Open human review before destructive action.",
        ]
        if severity in {"critical", "high"}:
            steps.insert(2, "Escalate to incident lead and service owner.")
        output = IncidentResponsePlan(case_id=case_id, playbook_id=f"ir-{severity}", recommended_steps=steps)
        log_tool_call(self.name, "execute_playbook", context, case_id=case_id)
        return output


def register_tools(registry):
    agent = IncidentResponseAgent()
    registry.register("execute_playbook", agent.name, "Recommend incident response playbook steps", agent.execute_playbook)
