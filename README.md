# CloudSentinel — Cloud Security Monitoring and Threat Detection Platform

Final Year Project (BSCS): monitors an AWS environment, detects insecure
configurations (CIS Benchmark), suspicious activity (Wazuh SIEM) and container
vulnerabilities (Trivy), and presents risk-scored findings in one dashboard.

**Stack:** AWS • Python/FastAPI • React • PostgreSQL • Terraform • Docker •
Wazuh • Trivy • Grafana • GitHub Actions

## Zero-cost rule
This project is built 100% free: LocalStack emulates AWS locally, and every
other tool is open source. No AWS account or card is required.
See `docs/FREE_UBUNTU_SETUP.md`.

## Quick start (demo mode, no AWS needed)

Backend:
```bash
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
# open http://localhost:8000/docs
```

Frontend (new terminal):
```bash
cd frontend
npm install
npm run dev
# open http://localhost:5173
```

Or everything with Docker: `docker compose up --build`
(dashboard :5173, API :8000, Grafana :3000, PostgreSQL :5432)

## Connect AWS
Follow `docs/AWS_SETUP.md`. The scanner uses a read-only IAM policy
(`docs/iam-readonly-policy.json`). Test lab: `terraform/lab/`.

## Project structure
```
backend/app/    FastAPI API, Boto3 scanner, risk engine, demo data
backend/tests/  unit tests (pytest)
frontend/src/   React dashboard
terraform/lab/  intentionally misconfigured AWS test lab (opt-in)
docs/           roadmap, AWS setup, IAM policy
.github/        CI: tests + Trivy security gate
```
