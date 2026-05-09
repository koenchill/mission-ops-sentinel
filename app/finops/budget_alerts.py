from __future__ import annotations

THRESHOLDS = [
    (110, "Freeze non-essential workloads"),
    (100, "Escalate to service owner"),
    (90, "Require spend review"),
    (75, "Notify owner and FinOps reviewer"),
    (50, "Notify project owner"),
]


def evaluate_budget(total_spend: float, budget: float) -> dict:
    if budget <= 0:
        raise ValueError("Budget must be greater than zero")
    pct = round((total_spend / budget) * 100, 2)
    action = "No action"
    threshold_hit = 0
    for threshold, threshold_action in THRESHOLDS:
        if pct >= threshold:
            action = threshold_action
            threshold_hit = threshold
            break
    return {"budget_utilization_pct": pct, "threshold_hit": threshold_hit, "action": action}
