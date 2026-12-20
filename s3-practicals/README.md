# AWS S3 with Terraform — practical starter folders (01–10)

Starter folders for the ten task-based AWS S3 practicals. The full step-by-step
instructions, hints, expected output, verification commands, checkpoints and cleanup
are in the student guide:

**[Open the S3 with Terraform student guide](../docs/s3-student-guide.html)**

> This folder intentionally contains **no Terraform solutions**. Only provider config,
> variables, empty `main.tf` / `outputs.tf` starters and (for Practical 09) two static
> website files are provided. You write the resources yourself.

## Practicals

| # | Practical | Starter folder | Level | Time | Terraform resources | Focus |
|---|---|---|---|---|---|---|
| 01 | Private encrypted bucket baseline | [`lab-01-private-bucket/`](lab-01-private-bucket/) | Basic | 30 min | 5 | Hardened private bucket |
| 02 | Versioning and accidental-delete recovery | [`lab-02-versioning-recovery/`](lab-02-versioning-recovery/) | Basic | 35 min | 7 | Versioning and object recovery |
| 03 | Customer-managed KMS encryption | [`lab-03-kms-encryption/`](lab-03-kms-encryption/) | Intermediate | 40 min | 7 | SSE-KMS key and bucket key |
| 04 | Least-privilege bucket policy and TLS deny | [`lab-04-least-privilege-policy/`](lab-04-least-privilege-policy/) | Intermediate | 45 min | 7 | Bucket policy and IAM simulation |
| 05 | Lifecycle policies for cost control | [`lab-05-lifecycle-cost-control/`](lab-05-lifecycle-cost-control/) | Intermediate | 40 min | 7 | Lifecycle transitions and expiry |
| 06 | Server access logging to a hardened log bucket | [`lab-06-access-logging/`](lab-06-access-logging/) | Intermediate | 45 min | 12 | Access logging and least-privilege log delivery |
| 07 | Event notifications to an encrypted SQS queue | [`lab-07-event-notifications/`](lab-07-event-notifications/) | Intermediate | 45 min | 8 | S3 events and SQS queue policy |
| 08 | Cross-region replication with dual providers | [`lab-08-cross-region-replication/`](lab-08-cross-region-replication/) | Advanced | 55 min | 14 | Cross-region replication and replication role |
| 09 | Private static website with CloudFront OAC | [`lab-09-cloudfront-static-site/`](lab-09-cloudfront-static-site/) | Advanced | 60 min | 10 | CloudFront OAC private website |
| 10 | Object Lock and WORM vault with Governance retention | [`lab-10-object-lock-worm/`](lab-10-object-lock-worm/) | Advanced | 50 min | 7 | Object Lock and WORM retention |

## Workflow

Run from the repository root (`taskflow-devops/`):

```bash
cd s3-practicals/lab-01-private-bucket
cp terraform.tfvars.example terraform.tfvars   # optional: defaults already match the guide
terraform init
terraform fmt
terraform validate
terraform plan
terraform apply -auto-approve
# ... verify using the student guide ...
terraform destroy -auto-approve
```

## Requirements

- Terraform 1.5 or newer and AWS CLI v2 configured for your own AWS account (not root).
- Keep the AWS CLI default region equal to `aws_region` (default `ap-south-1`); Practical 08
  also uses `replica_region` (default `us-east-1`).
- Use a training or shared lab account with a budget alert, and always destroy after each
  practical. Never commit `.env`, `terraform.tfvars`, state files or AWS credentials.

## What is in each starter folder

```text
versions.tf                 # Terraform + AWS/random provider config (ready to use)
variables.tf                # aws_region, project_name, environment (+ replica_region in lab 08)
terraform.tfvars.example    # example values; copy to terraform.tfvars only if changing defaults
main.tf                     # starter notes: your resources go here
outputs.tf                  # starter notes: declare the required outputs here
website/                    # lab 09 only: index.html and error.html for the CloudFront site
```

Every lab expects an 8-character random suffix from `random_id.bucket_suffix`
(`byte_length = 4`) so classmates sharing one AWS account never collide. Keep
`project_name = "taskflow"` and `environment = "lab"` and follow the naming
contract in each practical.

## Safety and cost

- Empty S3 buckets, IAM roles, SQS queues and bucket policies cost effectively nothing,
  but KMS keys, CloudFront data transfer, replication and stored objects can cost money
  if left behind. Destroy each practical before starting the next.
- Practical 03 creates a customer-managed KMS key; `terraform destroy` schedules it for
  deletion with the 7-day minimum window AWS enforces (the alias is deleted immediately).
- Practical 09 creates a CloudFront distribution; creation and deletion each take a few
  minutes. Practical 06 access logs can take 30–60 minutes to appear; that is normal.

## Related guides

- [Start here — all TaskFlow guides](../docs/index.html)
- [TaskFlow student lab manual (Practicals 12–21)](../docs/student-lab-manual.html)
- [Project README](../README.md)
