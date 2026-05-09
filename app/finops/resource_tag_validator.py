from __future__ import annotations
import pandas as pd

REQUIRED_TAGS = ["app", "environment", "owner", "cost_center", "data_classification", "ato_boundary", "deployment_id"]


def validate_tags(resources: pd.DataFrame) -> dict:
    if resources.empty:
        return {"tag_compliance_pct": 100.0, "missing": []}
    missing_rows = []
    for idx, row in resources.iterrows():
        missing = [tag for tag in REQUIRED_TAGS if tag not in resources.columns or str(row.get(tag, "")).strip() in {"", "unknown", "nan"}]
        if missing:
            missing_rows.append({"row": int(idx), "resource_id": row.get("resource_id", "unknown"), "missing_tags": missing})
    pct = round((1 - len(missing_rows) / len(resources)) * 100, 2)
    return {"tag_compliance_pct": pct, "missing": missing_rows}
