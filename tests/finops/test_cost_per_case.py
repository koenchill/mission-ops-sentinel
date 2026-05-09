from app.agents.finops_agent import FinOpsAgent


def test_cost_per_case():
    assert FinOpsAgent().compute_cost_per_incident(1000, 20) == 50
    assert FinOpsAgent().compute_cost_per_incident(1000, 0) == 1000
