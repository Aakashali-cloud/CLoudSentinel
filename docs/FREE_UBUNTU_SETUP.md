# 100% Free Setup on Ubuntu (Zero Cost Plan)

Rule for this project: **no paid service anywhere.** No AWS account, no card,
no paid APIs. Everything runs locally on Ubuntu with open-source tools, and
GitHub (free tier) hosts the code and CI.

## Cost table
| Component | Tool | Cost |
|---|---|---|
| Code hosting + CI/CD | GitHub + GitHub Actions (public repo) | Free |
| AWS environment | LocalStack (local AWS emulation) + moto (tests) | Free |
| Backend | Python + FastAPI | Free |
| Frontend | React + Vite | Free |
| Database | PostgreSQL (Docker) | Free |
| SIEM | Wazuh (Docker) | Free |
| Vulnerability scanning | Trivy | Free |
| Metrics | Grafana (Docker) | Free |
| Infrastructure as code | Terraform (against LocalStack) | Free |
| Email alerts (dev) | Console/Mailhog locally; Gmail SMTP app password later | Free |

> Real AWS is OPTIONAL and only if you ever choose it. The scanner code is
> identical: unset `AWS_ENDPOINT_URL` and it talks to real AWS. For the FYP,
> LocalStack + a clearly-labelled demo is enough and costs nothing.

## 1. Install tools on Ubuntu
Easiest: run the included setup script (installs Git, Python, Node.js 20,
Docker + Compose from their official free repositories):
```bash
bash scripts/setup_ubuntu.sh
```
Then **log out and log back in** so Docker works without sudo, and verify:
```bash
git --version; python3 --version; node --version; docker --version; docker compose version
docker run hello-world
```

## 2. Get the code and run it
```bash
unzip CloudSentinel_Starter.zip
cd CloudSentinel
docker compose up --build
```
- Dashboard: http://localhost:5173
- API docs:  http://localhost:8000/docs
- Grafana:   http://localhost:3000  (admin / admin)
- LocalStack: http://localhost:4566

## 3. Seed the free AWS lab and scan it
```bash
pip install boto3
python3 scripts/seed_localstack.py
curl -X POST http://localhost:8000/api/scan
curl http://localhost:8000/api/findings
```
You should see the seeded misconfigurations detected: public S3 bucket,
SSH open to the internet, IAM user without MFA.

## 4. Push to your GitHub (free)
Create a **public** repository named `cloudsentinel` on github.com
(public = unlimited free GitHub Actions minutes + good for your resume).
Do NOT tick "Add a README" (we already have one). Then:
```bash
git remote add origin https://github.com/<your-username>/cloudsentinel.git
git branch -M main
git push -u origin main
```
GitHub will ask for login; use a Personal Access Token as the password
(Settings -> Developer settings -> Personal access tokens), never commit
tokens or AWS keys to the repo.

## 5. Daily workflow
```bash
git pull
# ... code ...
git add . && git commit -m "feat: add S3 encryption check" && git push
```
Every push runs CI for free: backend tests + Trivy security gate.
