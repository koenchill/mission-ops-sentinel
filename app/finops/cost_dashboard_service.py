from __future__ import annotations
import json
from pathlib import Path


def write_dashboard_payload(summary: dict, path: str | Path = "observability/dashboards/cost_anomaly_dashboard.json") -> Path:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = {"name": "MissionOps Sentinel Cost Anomaly Dashboard", "summary": summary}
    target.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return target
