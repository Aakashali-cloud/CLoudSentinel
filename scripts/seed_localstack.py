"""Create deliberately insecure resources in FREE local LocalStack.

Usage:
  docker compose --profile aws-lab up -d localstack
  pip install boto3
  python scripts/seed_localstack.py
Then POST http://localhost:8000/api/scan and watch CloudSentinel detect them.
No AWS account, no card, no cost.
"""
import boto3

ENDPOINT = "http://localhost:4566"
KW = dict(endpoint_url=ENDPOINT, region_name="ap-south-1",
          aws_access_key_id="test", aws_secret_access_key="test")

s3 = boto3.client("s3", **KW)
try:
    s3.create_bucket(Bucket="company-backups",
                     CreateBucketConfiguration={"LocationConstraint": "ap-south-1"})
    print("created bucket: company-backups (no public access block)")
except Exception as e:
    print("bucket:", e)

iam = boto3.client("iam", **KW)
try:
    iam.create_user(UserName="ahmed.dev")
    print("created IAM user: ahmed.dev (no MFA)")
except Exception as e:
    print("iam:", e)

ec2 = boto3.client("ec2", **KW)
try:
    sg = ec2.create_security_group(GroupName="lab-sg", Description="lab")
    ec2.authorize_security_group_ingress(
        GroupId=sg["GroupId"],
        IpPermissions=[{"IpProtocol": "tcp", "FromPort": 22, "ToPort": 22,
                        "IpRanges": [{"CidrIp": "0.0.0.0/0"}]}])
    print(f"created security group {sg['GroupId']} with SSH open to 0.0.0.0/0")
except Exception as e:
    print("ec2:", e)
