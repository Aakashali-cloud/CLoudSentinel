import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from app.models import Finding, Severity
from app.risk import compliance_percent, risk_score, summarize


def make(sev, status="open"):
    return Finding(id="x", title="t", severity=sev, resource="r", source="Boto3", status=status)


def test_risk_score_weights():
    assert risk_score([make(Severity.CRITICAL)]) == 15
    assert risk_score([make(Severity.CRITICAL)] * 10) == 100  # capped


def test_resolved_findings_do_not_count():
    assert risk_score([make(Severity.CRITICAL, status="resolved")]) == 0


def test_compliance_and_summary():
    assert compliance_percent(37, 50) == 74.0
    s = summarize([make(Severity.HIGH), make(Severity.LOW)])
    assert s["total_open"] == 2 and s["counts"]["high"] == 1
