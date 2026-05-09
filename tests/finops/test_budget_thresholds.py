from app.finops.budget_alerts import evaluate_budget


def test_budget_threshold_90():
    result = evaluate_budget(900, 1000)
    assert result["threshold_hit"] == 90
    assert result["action"] == "Require spend review"
