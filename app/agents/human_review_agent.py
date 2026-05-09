from __future__ import annotations
from app.core.schemas import ReviewStatus
from app.core.audit_logger import log_tool_call


class HumanReviewAgent:
    name = "human_review"
    queue: dict[str, dict] = {}

    def submit_review(self, case_id: str, context: dict) -> ReviewStatus:
        self.queue[case_id] = context
        output = ReviewStatus(case_id=case_id, status="pending")
        log_tool_call(self.name, "submit_review", context, case_id=case_id)
        return output

    def close_review(self, case_id: str, disposition: str, reviewer: str = "demo-reviewer", notes: str = "") -> ReviewStatus:
        allowed = {"resolved", "false-positive", "escalated"}
        status = disposition if disposition in allowed else "escalated"
        output = ReviewStatus(case_id=case_id, status=status, reviewer=reviewer, disposition_notes=notes)
        log_tool_call(self.name, "close_review", {"disposition": disposition, "notes": notes}, case_id=case_id)
        return output


def register_tools(registry):
    agent = HumanReviewAgent()
    registry.register("submit_review", agent.name, "Submit finding to human review queue", agent.submit_review)
    registry.register("close_review", agent.name, "Close human review with disposition", agent.close_review)
