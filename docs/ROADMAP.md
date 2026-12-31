# CloudSentinel Roadmap (14 weeks, matches proposal timeline)

- [ ] Weeks 1-2: Literature, requirements, repo + AWS test account + billing alarm
- [ ] Weeks 3-4: Terraform lab, Docker environment, seeded misconfigurations
- [ ] Weeks 5-6: Boto3 scanner (S3, SG, IAM, RDS, CloudTrail) + unit tests
- [ ] Weeks 7-8: FastAPI + PostgreSQL + correlation/risk engine + alert manager
- [ ] Weeks 9-10: Wazuh agents/rules, Trivy + GitHub Actions gate
- [ ] Weeks 11-12: React screens (all 10), Grafana, email alerts, PDF reports
- [ ] Weeks 13-14: Evaluation (detection rate, alert latency, CIS improvement),
      final report, presentation, demo rehearsal

## Sprint 1 (this week) checklist
- [ ] Install on Ubuntu: Git, Python 3, Node 20, Docker, VS Code (see docs/FREE_UBUNTU_SETUP.md)
- [ ] Create GitHub repo `cloudsentinel` and push this starter code
- [ ] Run backend + frontend locally (see README) and open the dashboard
- [ ] Start LocalStack free lab and seed misconfigurations (no AWS account, no cost)
- [ ] Run `POST /api/scan` against the test account
