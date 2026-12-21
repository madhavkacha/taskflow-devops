# AWS Workshop — practical starter folders (01–10)

Starter folders for the ten task-based workshop practicals. The full step-by-step
instructions, hints, expected output, verification commands, checkpoints and cleanup
are in the student guide:

**[Open the AWS workshop student guide](../docs/workshop-student-guide.html)**

> This folder intentionally contains **no solutions**. The Terraform practicals provide
> only provider config, variables and comment-only `main.tf` / `outputs.tf` starters.
> Practical 08 provides the ready-made Ansible target and an empty playbook. Practical 09
> provides the Python app and an empty Dockerfile. Practical 10 provides the app plus
> comment-only `compose.yaml` and `ec2/user-data.sh`. You write the implementation.

## Practicals

| # | Practical | Starter folder | Level | Time | Terraform resources | Focus |
|---|---|---|---|---|---|---|
| 01 | VPC network foundation: subnets, routing and auto-assigned public IPs | [`lab-01-vpc-network/`](lab-01-vpc-network/) | Basic | 45 min | 11 | VPC, public/private subnets, IGW and routing |
| 02 | EC2 web server with automatic public IP allocation | [`lab-02-ec2-web-server/`](lab-02-ec2-web-server/) | Basic | 50 min | 9 | EC2 deployment and automatic public IPv4 |
| 03 | Private encrypted S3 bucket with versioning and object recovery | [`lab-03-s3-secure-versioning/`](lab-03-s3-secure-versioning/) | Intermediate | 50 min | 7 | Private baseline, versioning and recovery |
| 04 | Customer-managed KMS encryption with a least-privilege bucket policy | [`lab-04-s3-kms-least-privilege/`](lab-04-s3-kms-least-privilege/) | Intermediate | 60 min | 9 | SSE-KMS, key policy and scoped access |
| 05 | Lifecycle cost control and server access logging to a hardened bucket | [`lab-05-s3-lifecycle-logging/`](lab-05-s3-lifecycle-logging/) | Intermediate | 60 min | 14 | Lifecycle rules and access logging |
| 06 | Private static website delivered by CloudFront with Origin Access Control | [`lab-06-s3-cloudfront-site/`](lab-06-s3-cloudfront-site/) | Advanced | 75 min | 10 | Private origin, OAC and HTTPS delivery |
| 07 | S3 Object Lock and a WORM vault with Governance retention | [`lab-07-s3-object-lock/`](lab-07-s3-object-lock/) | Advanced | 60 min | 7 | Immutability, retention and governance bypass |
| 08 | Configuration management with Ansible: idempotent nginx deployment | [`lab-08-ansible-webserver/`](lab-08-ansible-webserver/) | Intermediate | 75 min | 9 | Playbooks, templates and idempotency |
| 09 | Docker fundamentals: containerise the TaskFlow app and publish it to Docker Hub | [`lab-09-docker-fundamentals/`](lab-09-docker-fundamentals/) | Intermediate | 60 min | — | Images, containers, health checks and registries |
| 10 | Docker Compose web + PostgreSQL stack and container deployment on EC2 | [`lab-10-docker-compose-ec2/`](lab-10-docker-compose-ec2/) | Advanced | 90 min | — | Multi-container stacks and cloud deployment |

## Workflow (Terraform practicals 01–07)

Run from the repository root (`taskflow-devops/`):

```bash
cd workshop-practicals/lab-01-vpc-network
cp terraform.tfvars.example terraform.tfvars   # optional: defaults already match the guide
terraform init
terraform fmt
terraform validate
terraform plan
terraform apply -auto-approve
# ... verify using the student guide ...
terraform destroy -auto-approve
```

Practicals 08, 09 and 10 have their own commands (`ansible-playbook`, `docker build`,
`docker compose up`, `aws ec2 run-instances`); follow the student guide for each.

## Requirements

- **Terraform 1.5 or newer** and **AWS CLI v2** configured for your own AWS account (not root),
  with default region `ap-south-1`.
- **ansible-core 2.15 or newer** in a Python virtual environment (Practical 08).
- **Docker Engine or Docker Desktop with Compose v2** (Practicals 09–10). A free Docker Hub
  account and access token are needed only for the push/pull step in Practical 09.
- Use a training or shared lab account with a budget alert, and always clean up after each
  practical. Never commit `.env`, `terraform.tfvars`, state files, `*.pem`, `inventory.ini`
  or AWS/Docker credentials.

## What is in each starter folder

```text
lab-0[1-7]-*/
  versions.tf                 # Terraform + AWS/random provider config (ready to use)
  variables.tf                # aws_region, project_name, environment
  terraform.tfvars.example    # example values; copy to terraform.tfvars only if changing defaults
  main.tf                     # starter notes: your resources go here
  outputs.tf                  # starter notes: declare the required outputs here
lab-06-s3-cloudfront-site/website/   # index.html and error.html for the CloudFront site
lab-08-ansible-webserver/
  target/                     # complete Terraform target (VPC, subnet, EC2) - do not rewrite
  ansible.cfg, inventory.ini.example, playbook.yml (starter), templates/ (you create)
lab-09-docker-fundamentals/
  app/app.py, .dockerignore, Dockerfile (starter)
lab-10-docker-compose-ec2/
  app/ (complete Flask + Dockerfile), .env.example, compose.yaml (starter), ec2/user-data.sh (starter)
```

Every Terraform practical builds its names from an 8-character random suffix
(`random_id.bucket_suffix`, `byte_length = 4`) so classmates sharing one AWS account never
collide. Keep `project_name = "taskflow"` and `environment = "lab"` and follow the naming
contract in each practical.

## Safety and cost

- No NAT Gateway is created by default (Practical 01 keeps `enable_nat_gateway = false`).
- EC2 instances (`t3.micro`) in Practicals 02, 08 and 10 bill hourly while running; destroy or
  terminate them as soon as you finish.
- Practical 04 creates a customer-managed KMS key; `terraform destroy` schedules it for
  deletion with the 7-day minimum window AWS enforces (the alias is deleted immediately).
- Practical 06 creates a CloudFront distribution; creation and deletion each take a few
  minutes. Practical 05 access logs can take 30–60 minutes to appear; that is normal.
- Practical 07 uses Object Lock in GOVERNANCE mode (30 days). Cleanup needs
  `s3:BypassGovernanceRetention`; never use COMPLIANCE mode in a shared account.

## Related guides

- [Start here — all TaskFlow guides](../docs/index.html)
- [TaskFlow student lab manual (Practicals 12–21)](../docs/student-lab-manual.html)
- [Project README](../README.md)
