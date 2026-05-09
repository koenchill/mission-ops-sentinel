from __future__ import annotations
from collections import defaultdict

MODEL_RATES_PER_1K = {
    "gpt-4o-mini": {"input": 0.00015, "output": 0.0006},
    "gpt-4o": {"input": 0.005, "output": 0.015},
    "deterministic": {"input": 0.0, "output": 0.0},
}


class TokenCostTracker:
    def __init__(self):
        self.rows: list[dict] = []

    def record(self, agent: str, model: str, input_tokens: int, output_tokens: int, case_id: str | None = None) -> dict:
        rates = MODEL_RATES_PER_1K.get(model, MODEL_RATES_PER_1K["deterministic"])
        cost = (input_tokens / 1000 * rates["input"]) + (output_tokens / 1000 * rates["output"])
        row = {
            "agent": agent,
            "model": model,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "case_id": case_id,
            "estimated_cost": round(cost, 6),
        }
        self.rows.append(row)
        return row

    def summarize_by_agent(self) -> list[dict]:
        totals = defaultdict(float)
        for row in self.rows:
            totals[row["agent"]] += row["estimated_cost"]
        return [{"agent": agent, "estimated_cost": round(cost, 6)} for agent, cost in sorted(totals.items())]
