import pandas as pd
from app.finops.cost_collector import CostCollector


def test_normalize_cost_export():
    df = pd.DataFrame({"date": ["2026-05-01"], "service": ["OpenAI"], "resource_id": [" RES1 "], "cost": ["10.236"], "resource_group": ["rg-prod"]})
    result = CostCollector().normalize(df)
    assert result.loc[0, "cost"] == 10.24
    assert result.loc[0, "resource_id"] == "res1"
    assert result.loc[0, "environment"] == "prod"
