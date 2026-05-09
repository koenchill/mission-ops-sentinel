import pandas as pd
from app.finops.cost_anomaly_detection import CostAnomalyDetector, engineer_features


def test_engineer_features_has_expected_columns():
    df = pd.DataFrame({
        "date": ["2026-05-01", "2026-05-02"],
        "service": ["OpenAI", "OpenAI"],
        "resource_id": ["r1", "r1"],
        "cost": [10, 50],
    })
    features = engineer_features(df)
    assert "daily_spend_delta" in features.columns
    assert "service_concentration" in features.columns


def test_detector_returns_list():
    df = pd.DataFrame({
        "date": [f"2026-05-{i:02d}" for i in range(1, 16)],
        "service": ["OpenAI"] * 15,
        "resource_id": ["r1"] * 15,
        "cost": [10] * 14 + [500],
    })
    anomalies = CostAnomalyDetector(contamination=0.1, z_threshold=1.5).detect(df)
    assert isinstance(anomalies, list)
