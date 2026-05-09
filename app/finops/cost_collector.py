from __future__ import annotations
from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = ["date", "service", "resource_id", "cost"]


def infer_environment(resource_group: str | None) -> str:
    value = (resource_group or "").lower()
    for env in ["dev", "test", "staging", "prod"]:
        if env in value:
            return env
    return "unknown"


class CostCollector:
    def load_csv(self, path: str | Path) -> pd.DataFrame:
        df = pd.read_csv(path)
        missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
        if missing:
            raise ValueError(f"Missing required cost columns: {missing}")
        return self.normalize(df)

    def normalize(self, df: pd.DataFrame) -> pd.DataFrame:
        normalized = df.copy()
        normalized["date"] = pd.to_datetime(normalized["date"], utc=True).dt.date.astype(str)
        normalized["cost"] = pd.to_numeric(normalized["cost"], errors="coerce").fillna(0).round(2)
        normalized["resource_id"] = normalized["resource_id"].astype(str).str.lower().str.strip()
        normalized = normalized.drop_duplicates(subset=["date", "resource_id", "service", "cost"])
        if "currency" not in normalized.columns:
            normalized["currency"] = "USD"
        if "resource_group" not in normalized.columns:
            normalized["resource_group"] = "unknown"
        if "environment" not in normalized.columns:
            normalized["environment"] = normalized["resource_group"].apply(infer_environment)
        else:
            normalized["environment"] = normalized["environment"].fillna(normalized["resource_group"].apply(infer_environment))
        for tag in ["owner", "deployment_id", "cost_center", "data_classification", "ato_boundary"]:
            if tag not in normalized.columns:
                normalized[tag] = "unknown"
            normalized[tag] = normalized[tag].fillna("unknown").replace("", "unknown")
        return normalized

    def summarize_month(self, df: pd.DataFrame, period: str) -> dict:
        period_df = df[df["date"].str.startswith(period)]
        total = float(period_df["cost"].sum().round(2))
        daily = period_df.groupby("date")["cost"].sum() if not period_df.empty else pd.Series(dtype=float)
        forecast = float((daily.mean() * 30).round(2)) if len(daily) else 0.0
        return {"period": period, "total_spend": total, "forecasted_month_end": forecast}
