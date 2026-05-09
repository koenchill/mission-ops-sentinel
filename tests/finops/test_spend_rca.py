import pandas as pd
from app.core.schemas import CostAnomaly
from app.finops.spend_rca import build_spend_rca


def test_build_spend_rca():
    anomaly = CostAnomaly(resource_id="r1", service="OpenAI", date="2026-05-01", cost=500, method="rolling_z_score", score=3.0, reason="test")
    df = pd.DataFrame({"resource_id": ["r1"], "owner": ["ai-team"], "deployment_id": ["v2"]})
    rca = build_spend_rca(anomaly, df)
    assert rca.anomaly_type == "spend"
    assert "CA-7" in rca.nist_controls_implicated
