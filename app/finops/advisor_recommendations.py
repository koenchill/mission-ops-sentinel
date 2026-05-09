from __future__ import annotations
import pandas as pd


def find_idle_resources(resources: pd.DataFrame, min_daily_cost: float = 5.0) -> list[dict]:
    if resources.empty:
        return []
    idle = resources[(resources.get("utilization_pct", 50) < 5) & (resources["cost"] >= min_daily_cost)] if "utilization_pct" in resources.columns else resources[resources["cost"] >= min_daily_cost * 10]
    return idle[["resource_id", "service", "cost"]].head(20).to_dict(orient="records")


def estimate_savings(resources: pd.DataFrame) -> float:
    idle = find_idle_resources(resources)
    return round(sum(float(item["cost"]) * 0.5 for item in idle), 2)
