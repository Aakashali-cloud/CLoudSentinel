"""AWS configuration scanner (Boto3) mapped to CIS AWS Foundations Benchmark.

Uses a read-only IAM role. Every check fails gracefully: if a permission is
missing, the check is skipped and reported instead of crashing the scan.
"""
import os

from .models import Finding, Severity


def _finding(fid, title, sev, resource, cis, evidence, fix):
    return Finding(id=fid, title=title, severity=sev, resource=resource,
                   source="Boto3", cis_reference=cis, evidence=evidence, remediation=fix)


def check_s3_public_access(s3) -> list[Finding]:
    findings = []
    for bucket in s3.list_buckets().get("Buckets", []):
        name = bucket["Name"]
        try:
            cfg = s3.get_public_access_block(Bucket=name)["PublicAccessBlockConfiguration"]
            blocked = all(cfg.get(k) for k in
                          ("BlockPublicAcls", "IgnorePublicAcls", "BlockPublicPolicy", "RestrictPublicBuckets"))
        except Exception:
            blocked = False
        if not blocked:
            findings.append(_finding(
                f"s3-public-{name}", "S3 bucket may be publicly accessible", Severity.CRITICAL,
                f"s3://{name}", "CIS 2.1.5", "S3 Block Public Access is not fully enabled.",
                "Enable all four S3 Block Public Access settings and review the bucket policy."))
    return findings


def check_security_groups(ec2) -> list[Finding]:
    findings = []
    for sg in ec2.describe_security_groups().get("SecurityGroups", []):
        for rule in sg.get("IpPermissions", []):
            ports = range(rule.get("FromPort", -1), rule.get("ToPort", -1) + 1)
            open_world = any(r.get("CidrIp") == "0.0.0.0/0" for r in rule.get("IpRanges", []))
            if open_world and (22 in ports or 3389 in ports):
                findings.append(_finding(
                    f"sg-open-{sg['GroupId']}", "Admin port (SSH/RDP) open to the internet",
                    Severity.CRITICAL, sg["GroupId"], "CIS 5.2",
                    f"Ingress rule allows 0.0.0.0/0 to port(s) {rule.get('FromPort')}-{rule.get('ToPort')}.",
                    "Restrict SSH/RDP to admin IP addresses or a VPN."))
    return findings


def check_iam_mfa(iam) -> list[Finding]:
    findings = []
    for user in iam.list_users().get("Users", []):
        name = user["UserName"]
        devices = iam.list_mfa_devices(UserName=name).get("MFADevices", [])
        if not devices:
            findings.append(_finding(
                f"iam-mfa-{name}", "IAM user without MFA", Severity.HIGH,
                f"iam:user/{name}", "CIS 1.10", "No MFA device is registered for this user.",
                "Enable MFA for all IAM users, especially privileged ones."))
    return findings


def check_rds_encryption(rds) -> list[Finding]:
    findings = []
    for db in rds.describe_db_instances().get("DBInstances", []):
        if not db.get("StorageEncrypted"):
            findings.append(_finding(
                f"rds-enc-{db['DBInstanceIdentifier']}", "RDS database not encrypted at rest",
                Severity.MEDIUM, db["DBInstanceIdentifier"], "CIS 2.3.1",
                "StorageEncrypted is false.", "Enable encryption at rest using AWS KMS."))
    return findings


def check_cloudtrail(ct) -> list[Finding]:
    trails = ct.describe_trails().get("trailList", [])
    if not trails:
        return [_finding("cloudtrail-off", "CloudTrail is not enabled", Severity.HIGH,
                         "account", "CIS 3.1", "No CloudTrail trail exists in this region.",
                         "Enable a multi-region CloudTrail trail with log validation.")]
    findings = []
    for trail in trails:
        if not trail.get("LogFileValidationEnabled"):
            findings.append(_finding(
                f"cloudtrail-validation-{trail['Name']}", "CloudTrail log validation disabled",
                Severity.MEDIUM, trail["Name"], "CIS 3.2",
                "LogFileValidationEnabled is false.",
                "Enable log file integrity validation."))
    return findings


def run_aws_scan(region: str = "ap-south-1") -> list[Finding]:
    import boto3  # imported lazily so demo mode works without AWS
    # AWS_ENDPOINT_URL points the scanner at free local LocalStack
    # (http://localhost:4566) instead of real AWS. Unset = real AWS.
    endpoint = os.getenv("AWS_ENDPOINT_URL") or None
    session = boto3.Session(region_name=region)
    checks = [
        ("s3", check_s3_public_access), ("ec2", check_security_groups),
        ("iam", check_iam_mfa), ("rds", check_rds_encryption),
        ("cloudtrail", check_cloudtrail),
    ]
    findings: list[Finding] = []
    for service, fn in checks:
        try:
            findings.extend(fn(session.client(service, endpoint_url=endpoint)))
        except Exception as exc:  # missing permission / service unavailable
            print(f"[scanner] {service} check skipped: {exc}")
    return findings
