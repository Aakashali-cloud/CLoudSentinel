# CloudSentinel AWS test lab.
# WARNING: enable_insecure_lab = true intentionally creates misconfigured
# resources so the scanner has something to detect. Use ONLY in an isolated
# test account, never in production, and run `terraform destroy` afterwards.
terraform {
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 5.0" }
  }
}

variable "region" { type = string, default = "ap-south-1" }
variable "enable_insecure_lab" { type = bool, default = false }
variable "admin_cidr" {
  type        = string
  description = "Your public IP as /32, e.g. 203.0.113.10/32. Never use 0.0.0.0/0 for real access."
  default     = "203.0.113.10/32"
}

provider "aws" { region = var.region }

resource "aws_s3_bucket" "lab" {
  count  = var.enable_insecure_lab ? 1 : 0
  bucket = "cloudsentinel-lab-${data.aws_caller_identity.current.account_id}"
  tags   = { Project = "CloudSentinel", Purpose = "FYP-Lab" }
}

# Intentionally insecure: public access block disabled (scanner should flag CIS 2.1.5)
resource "aws_s3_bucket_public_access_block" "lab" {
  count                   = var.enable_insecure_lab ? 1 : 0
  bucket                  = aws_s3_bucket.lab[0].id
  block_public_acls       = false
  ignore_public_acls      = false
  block_public_policy     = false
  restrict_public_buckets = false
}

# Intentionally insecure security group: SSH open to the world (CIS 5.2)
resource "aws_security_group" "lab" {
  count       = var.enable_insecure_lab ? 1 : 0
  name        = "cloudsentinel-lab-sg"
  description = "Intentionally insecure lab SG for scanner testing"
  ingress {
    description = "SSH (intentionally open for lab detection test)"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
  tags = { Project = "CloudSentinel", Purpose = "FYP-Lab" }
}

data "aws_caller_identity" "current" {}

output "lab_bucket" {
  value = var.enable_insecure_lab ? aws_s3_bucket.lab[0].bucket : "lab disabled"
}
