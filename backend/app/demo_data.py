"""Seeded findings so the dashboard works before AWS is connected."""
from .models import Finding, Severity

DEMO_FINDINGS = [
    Finding(id="demo-1", title="S3 bucket is publicly accessible", severity=Severity.CRITICAL,
            resource="s3://company-backups", source="Boto3", cis_reference="CIS 2.1.5",
            evidence="Block Public Access disabled.", remediation="Enable S3 Block Public Access."),
    Finding(id="demo-2", title="SSH port 22 open to 0.0.0.0/0", severity=Severity.CRITICAL,
            resource="sg-0a91 (web-server-01)", source="Boto3", cis_reference="CIS 5.2",
            evidence="Ingress 0.0.0.0/0 -> 22.", remediation="Restrict SSH to admin IPs."),
    Finding(id="demo-3", title="Brute-force login attempts detected", severity=Severity.CRITICAL,
            resource="web-server-01", source="Wazuh", evidence="185 failed SSH logins in 10 minutes.",
            remediation="Block source IP and review successful logins."),
    Finding(id="demo-4", title="IAM user without MFA", severity=Severity.HIGH,
            resource="iam:user/ahmed.dev", source="Boto3", cis_reference="CIS 1.10",
            evidence="No MFA device registered.", remediation="Enforce MFA for all IAM users."),
    Finding(id="demo-5", title="Critical CVE in Docker image", severity=Severity.HIGH,
            resource="app:latest", source="Trivy", evidence="CVSS 9.8 vulnerability in base image.",
            remediation="Update base image and rebuild."),
    Finding(id="demo-6", title="RDS database not encrypted", severity=Severity.MEDIUM,
            resource="prod-db", source="Boto3", cis_reference="CIS 2.3.1",
            evidence="StorageEncrypted = false.", remediation="Enable KMS encryption at rest."),
]
