from app.core.schemas import MitreMapping, NistMapping
from app.finops.security_rca import build_security_rca


def test_build_security_rca():
    nist = NistMapping(case_id="case-1", controls=["AU-6"], control_families=["AU"], confidence=0.9)
    mitre = MitreMapping(case_id="case-1", techniques=["T1078"], tactics=["Defense Evasion"], confidence=0.9)
    rca = build_security_rca("case-1", [{"event": "login"}], nist, mitre)
    assert rca.anomaly_type == "security"
    assert rca.nist_controls_implicated == ["AU-6"]
