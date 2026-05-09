from app.agents.framework_mapping_agent import FrameworkMappingAgent


def test_map_to_nist_returns_controls():
    agent = FrameworkMappingAgent()
    result = agent.map_to_nist("case-1", {"message": "privilege escalation detected"})
    assert "AC-6" in result.controls
    assert result.confidence >= 0.8


def test_map_to_mitre_returns_techniques():
    agent = FrameworkMappingAgent()
    result = agent.map_to_mitre("case-1", {"message": "malware execution"})
    assert result.techniques
    assert result.confidence >= 0.8
