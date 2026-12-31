# AWS Setup (OPTIONAL - not required)

> Zero-cost plan: this project runs free on LocalStack. Only follow this
> document if you personally decide to also test on real AWS one day.

1. **Use a separate test AWS account** (AWS Organizations member account or a fresh
   free-tier account). Never test misconfigurations in a production account.
2. **Set a billing alarm first**: Billing -> Budgets -> create a $5 budget alert.
   Free-tier resources only; `terraform destroy` the lab after every demo.
3. **Create a read-only IAM user/role for CloudSentinel** using
   `docs/iam-readonly-policy.json` (least privilege). Enable MFA on the root account
   and on your admin user.
4. Configure credentials locally (never commit keys to Git):
   `aws configure`  -> region `ap-south-1`, output `json`.
5. Test: `aws sts get-caller-identity`
6. Optional lab: `cd terraform/lab && terraform init && terraform apply -var enable_insecure_lab=true`
   Then run a CloudSentinel scan and confirm the seeded misconfigurations are detected.
   Destroy immediately after: `terraform destroy -var enable_insecure_lab=true`
