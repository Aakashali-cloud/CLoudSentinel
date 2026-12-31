"""Correlation + risk scoring: the core contribution of CloudSentinel."""
from .models import Finding, Severity

WEIGHTS = {Severity.CRITICAL: 15, Severity.HIGH: 8, Severity.MEDIUM: 4, Severity.LOW: 1}


def risk_score(findings: list[Finding]) -> int:
    """0 = secure, 100 = critical. Only open findings count."""
    score = sum(WEIGHTS[f.severity] for f in findings if f.status == "open")
    return min(score, 100)


def compliance_percent(passed: int, total: int) -> float:
    if total == 0:
        return 100.0
    return round(passed / total * 100, 1)


def summarize(findings: list[Finding]) -> dict:
    counts = {s.value: 0 for s in Severity}
    for f in findings:
        if f.status == "open":
            counts[f.severity.value] += 1
    return {"risk_score": risk_score(findings), "counts": counts, "total_open": sum(counts.values())}
