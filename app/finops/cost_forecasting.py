from __future__ import annotations
import pandas as pd


def forecast_month_end(df: pd.DataFrame, days_in_month: int = 30) -> float:
    if df.empty:
        return 0.0
    daily = df.groupby("date")["cost"].sum()
    return float(round(daily.mean() * days_in_month, 2))
