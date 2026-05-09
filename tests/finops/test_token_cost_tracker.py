from app.finops.token_cost_tracker import TokenCostTracker


def test_token_cost_tracker_summary():
    tracker = TokenCostTracker()
    tracker.record("triage", "gpt-4o-mini", 1000, 1000)
    summary = tracker.summarize_by_agent()
    assert summary[0]["agent"] == "triage"
    assert summary[0]["estimated_cost"] > 0
