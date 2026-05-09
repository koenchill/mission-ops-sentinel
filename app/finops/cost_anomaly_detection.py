from __future__ import annotations
import numpy as np
import pandas as pd
from app.core.schemas import CostAnomaly

try:
    from sklearn.ensemble import IsolationForest
except Exception:  # pragma: no cover
    IsolationForest = None

FEATURE_COLUMNS = [
    "daily_spend_delta",
    "token_spend_ratio",
    "agent_call_frequency",
    "service_concentration",
    "deployment_recency",
]


def engineer_features(cost_df: pd.DataFrame) -> pd.DataFrame:
    df = cost_df.copy()
    df["date"] = pd.to_datetime(df["date"]).dt.date.astype(str)
    daily = df.groupby("date")["cost"].transform("sum")
    service_daily = df.groupby(["date", "service"])["cost"].transform("sum")
    rolling_mean = df.groupby("service")["cost"].transform(lambda s: s.rolling(7, min_periods=1).mean())
    df["daily_spend_delta"] = df["cost"] - rolling_mean
    df["token_spend_ratio"] = df.get("token_cost", pd.Series(0, index=df.index)).fillna(0) / daily.replace(0, np.nan)
    df["agent_call_frequency"] = df.get("agent_calls", pd.Series(1, index=df.index)).fillna(1)
    df["service_concentration"] = service_daily / daily.replace(0, np.nan)
    df["deployment_recency"] = df.get("deployment_recency", pd.Series(24, index=df.index)).fillna(24)
    df[FEATURE_COLUMNS] = df[FEATURE_COLUMNS].replace([np.inf, -np.inf], 0).fillna(0)
    return df


class CostAnomalyDetector:
    def __init__(self, contamination: float = 0.05, z_threshold: float = 2.5, random_state: int = 42):
        self.contamination = contamination
        self.z_threshold = z_threshold
        self.random_state = random_state

    def detect(self, cost_df: pd.DataFrame) -> list[CostAnomaly]:
        if cost_df.empty:
            return []
        df = engineer_features(cost_df).reset_index(drop=True)
        iso_flags = self._isolation_flags(df)
        z_flags = self._zscore_flags(df)
        anomalies: list[CostAnomaly] = []
        for idx, row in df.iterrows():
            iso = bool(iso_flags[idx])
            zed = bool(z_flags[idx])
            if not (iso or zed):
                continue
            method = "both" if iso and zed else "isolation_forest" if iso else "rolling_z_score"
            anomalies.append(CostAnomaly(
                resource_id=str(row["resource_id"]),
                service=str(row["service"]),
                date=str(row["date"]),
                cost=float(row["cost"]),
                method=method,
                score=float(row.get("daily_spend_delta", 0)),
                reason=f"Detected by {method} using engineered FinOps features.",
            ))
        return anomalies

    def _isolation_flags(self, df: pd.DataFrame) -> np.ndarray:
        if len(df) < 8 or IsolationForest is None:
            return np.zeros(len(df), dtype=bool)
        model = IsolationForest(contamination=self.contamination, random_state=self.random_state)
        preds = model.fit_predict(df[FEATURE_COLUMNS])
        return preds == -1

    def _zscore_flags(self, df: pd.DataFrame) -> np.ndarray:
        flags = np.zeros(len(df), dtype=bool)
        for _, indexes in df.groupby("service").groups.items():
            costs = df.loc[indexes, "cost"].astype(float)
            mean = costs.rolling(14, min_periods=2).mean()
            std = costs.rolling(14, min_periods=2).std().replace(0, np.nan)
            z = ((costs - mean) / std).abs().fillna(0)
            flags[list(indexes)] = z.to_numpy() > self.z_threshold
        return flags
