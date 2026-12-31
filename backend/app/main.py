"""CloudSentinel API. Run: uvicorn app.main:app --reload --port 8000"""
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .demo_data import DEMO_FINDINGS
from .risk import compliance_percent, summarize
from .scanner import run_aws_scan

app = FastAPI(title="CloudSentinel API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"],
                   allow_methods=["*"], allow_headers=["*"])

# In-memory store for Sprint 1; PostgreSQL replaces this in Sprint 3.
findings = list(DEMO_FINDINGS)


@app.get("/health")
def health():
    return {"status": "ok", "service": "cloudsentinel-api"}


@app.get("/api/overview")
def overview():
    summary = summarize(findings)
    return {**summary, "cis_compliance_percent": compliance_percent(37, 50),
            "resources_monitored": 42, "region": os.getenv("AWS_REGION", "ap-south-1")}


@app.get("/api/findings")
def list_findings(severity: str | None = None):
    if severity:
        return [f for f in findings if f.severity.value == severity]
    return findings


@app.post("/api/scan")
def scan():
    """Run a real AWS scan if credentials exist; otherwise keep demo data."""
    global findings
    try:
        results = run_aws_scan(os.getenv("AWS_REGION", "ap-south-1"))
        if results:
            findings = results
            return {"mode": "aws", **summarize(findings)}
    except Exception as exc:
        return {"mode": "demo", "note": f"AWS scan unavailable: {exc}", **summarize(findings)}
    return {"mode": "demo", "note": "No AWS findings returned; showing demo data.",
            **summarize(findings)}
