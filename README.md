# TaskFlow — DevOps with Cloud Technologies capstone

One small application taken through the whole DevOps lifecycle: **Terraform → Ansible → Docker → Docker Hub → Compose → GitHub Actions → DevSecOps → Kubernetes → AWS EC2**.

This repository is the tested reference project for **BCA (Hons) Semester VIII, DevOps with Cloud Technologies (2320103481), Practicals 12–21**. It also includes a separate practice track of ten Amazon S3 practicals with Terraform (S3 Practical 01–10).

> **New to DevOps?** Open the HTML guide, not this file:
>
> - [`docs/student-step-by-step.html`](docs/student-step-by-step.html) — the click-through build log: one command per slide, the expected output, then Next
> - [`docs/student-lab-manual.html`](docs/student-lab-manual.html) — every command, expected output, checkpoint and practice task
> - [`docs/s3-student-guide.html`](docs/s3-student-guide.html) — ten extra task-based AWS S3 practicals with Terraform (no solutions included; starter folders in [`s3-practicals/`](s3-practicals/))
> - [`docs/index.html`](docs/index.html) — landing page that links all the student documents
>
> The HTML files are standalone: open them in any browser, no server needed.

---

## The outcome

```text
docker compose up -d --build  →  http://localhost:8000
```

A task manager with a web page, a JSON API and PostgreSQL. You add a task, restart the web container, and the task is still there — because the data lives in the database, not in the container.

## What is in the box

```text
taskflow-devops/
├── app/                      Flask + SQLAlchemy app, 7 tests, Dockerfile
├── compose.yaml              web + PostgreSQL, optional Adminer profile
├── terraform/                S3 + security group, optional EC2 (enable_ec2)
├── ansible/                  nginx playbook with idempotency proof
├── k8s/                      Namespace, ConfigMap, Secret, PVC, Postgres, web, Service
├── .github/workflows/        ci.yml (lint/test/build/smoke), security.yml (Gitleaks/Trivy)
├── scripts/                  setup.sh, preflight.sh, smoke-test.sh, wait-for-app.sh, deploy-to-ec2.sh, ec2-user-data.sh
├── docs/                     HTML guides, source Markdown, deck builder
├── practice/                 task sheets, evidence log, reflection template
└── s3-practicals/            AWS S3 starter folders (S3 Practical 01–10) and README
```

## Quick start (Ubuntu, WSL2 or macOS)

On a **fresh Ubuntu or WSL2 image Git is not installed yet** — `git clone` stops with `Command 'git' not found`. Install Git and curl once before cloning:

```bash
sudo apt update && sudo apt install -y git curl
```

On macOS Git comes with the Xcode Command Line Tools (`git --version` offers to install them if missing). Then:

```bash
git clone https://github.com/madhavkacha/taskflow-devops.git taskflow-devops
cd taskflow-devops
chmod +x scripts/*.sh
./scripts/setup.sh              # one-shot install: Docker (Linux/macOS), Terraform, AWS CLI, Ansible, kubectl, minikube, Trivy, Gitleaks, Python deps
./scripts/preflight.sh          # every line must be [ OK ]
docker compose up -d --build
./scripts/smoke-test.sh http://localhost:8000
```

`scripts/setup.sh` is idempotent: it reports what is already installed and only fills the gaps. Run it with `--check` to see the state without changing anything, or `--help` for the other flags. On Ubuntu and WSL2 it installs Docker Engine and starts it. On macOS it uses Homebrew and Colima, or Docker Desktop if you already have it. If you use Docker Desktop on Windows, switch on *Settings → Resources → WSL Integration* once.

Open <http://localhost:8000>. To stop and keep data: `docker compose down`. To wipe the database: `docker compose down -v`.

## Deploy to AWS

Practicals 13 and 21 create **real** resources in your own AWS account. Verify your IAM user and region first:

```bash
aws sts get-caller-identity     # must be your IAM user, not root
aws configure get region        # us-east-1 unless your lab says otherwise
```

Practical 13 — bucket + security group:

```bash
cd terraform
cp terraform.tfvars.example terraform.tfvars   # set allowed_ssh_cidr to YOUR_IP/32
terraform init && terraform apply               # 6 resources
terraform destroy
```

Practical 21 — after pushing your image in Practical 16:

```bash
# in terraform.tfvars: enable_ec2 = true, app_image = "YOUR_USER/taskflow:1.0.0"
terraform apply                                  # 7 resources
cd ..
./scripts/wait-for-app.sh "$(cd terraform && terraform output -raw app_url)" 600
# open the URL, add a task, screenshot
cd terraform && terraform destroy                 # 7 destroyed
```

The AMI is looked up automatically (`ami_id = ""`), and `key_name = ""` is enough — the app URL works without SSH. Every Terraform deployment appends a random 8-character suffix (`random_id.bucket_suffix`) to the names that must be unique: the S3 bucket, security group, IAM role/instance profile and EC2 Name tag. Keep `project_name = "taskflow"` and `environment = "dev"` even when the whole class shares one AWS account — resources never clash and each `terraform destroy` removes only its own. If you create an EC2 key pair for SSH, give it a unique name too (for example `taskflow-key-<random>`, not plain `taskflow-key`), then delete it and check the AWS console afterwards. `scripts/wait-for-app.sh` exists because `terraform apply` returns before cloud-init finishes installing Docker.

## Practical map

| Practical | Tool | What is tested here | Evidence |
|---|---|---|---|
| 12 | Terraform | `init`, `validate`, offline `plan` | `Plan: 6 to add` |
| 13 | Terraform + AWS | real `apply` / `destroy` | S3 versioning, encryption, public-access block; `6 destroyed` |
| 14 | Ansible | nginx + template + handler | `changed=4` then `changed=0` |
| 15 | Docker | multi-stage build, non-root, healthcheck | container `healthy`, `/health`, `/ready`, `whoami=taskflow` |
| 16 | Docker Hub | tag, push, pull | public image |
| 17 | Compose | web + PostgreSQL + volume | smoke test 5/5, data survives restart |
| 18 | GitHub Actions | lint/test matrix, image build, smoke test | green CI + red break/fix run |
| 19 | DevSecOps | Trivy + Gitleaks | 0 HIGH/CRITICAL after fix; 1 planted secret found, repo clean |
| 20 | Kubernetes | minikube Deployment/Service/ConfigMap/Secret | 2 web replicas + 1 Postgres pod |
| 21 | AWS EC2 | Terraform + cloud-init deploy, public URL, cleanup | screenshot + zero running resources |

## Extra practice: AWS S3 with Terraform (S3 Practical 01–10)

A separate practice track of **ten standalone, task-based Amazon S3 practicals** lives in [`s3-practicals/`](s3-practicals/). They are numbered S3 Practical 01–10 so they never collide with capstone Practicals 12–21, and each is an independent Terraform root module that progresses from a private encrypted bucket to a WORM vault:

| S3 Practical | Practical | Level | Terraform resources |
|---|---|---|---|
| 01 | Private encrypted bucket baseline | Basic | 5 |
| 02 | Versioning and accidental-delete recovery | Basic | 7 |
| 03 | Customer-managed KMS encryption | Intermediate | 7 |
| 04 | Least-privilege bucket policy and TLS deny | Intermediate | 7 |
| 05 | Lifecycle policies for cost control | Intermediate | 7 |
| 06 | Server access logging to a hardened log bucket | Intermediate | 12 |
| 07 | Event notifications to an encrypted SQS queue | Intermediate | 8 |
| 08 | Cross-region replication with dual providers | Advanced | 14 |
| 09 | Private static website with CloudFront OAC | Advanced | 10 |
| 10 | Object Lock and WORM vault with Governance retention | Advanced | 7 |

Follow the requirements, step-by-step tasks and hints, expected output, verification commands, checkpoints and cleanup in **[`docs/s3-student-guide.html`](docs/s3-student-guide.html)**, starting with its "Before you start" section. The public guide deliberately contains **no Terraform solutions** — you write `main.tf` and `outputs.tf` in each starter folder yourself. Every practical uses its own random-suffixed resource names so a whole class can work in one shared AWS account without collisions. Destroy each practical after its verification: KMS keys, CloudFront, replication and stored objects can cost money if left behind (Practical 03's KMS key is scheduled for deletion with the 7-day minimum window, and Practical 10's Governance-mode Object Lock needs the bypass option described in its cleanup steps).

## Tested evidence

Recorded on Windows 11 + WSL2 Ubuntu, Docker 29.10.1, December 2026.

| Check | Command | Result |
|---|---|---|
| Unit tests | `cd app && pytest -q` | **7 passed** |
| Lint | `ruff check .` | **All checks passed** |
| Image scan | `trivy image --severity HIGH,CRITICAL --ignore-unfixed taskflow:1.0.0` | **0 findings** (base image had 9 HIGH before `apt-get upgrade`) |
| Secret scan | `gitleaks detect --source . --no-git -v` | **no leaks found** |
| Secret detection | planted high-entropy fake AWS key | **1 finding**, rule `generic-api-key` |
| Compose | `docker compose up -d --build` + smoke test | **2 containers healthy**, 5/5 checks |
| Terraform (offline) | `terraform plan` with test env vars | **6 to add** |
| Terraform (real AWS) | `apply` then `destroy` | **6 added / 6 destroyed**, nothing left |
| Terraform (EC2 path) | `apply` with `enable_ec2=true`, `wait-for-app.sh`, `destroy` | **7 added**, TaskFlow live on the public IP, non-root container, **7 destroyed** |
| Ansible | playbook run twice | **changed=4 → changed=0** |
| K8s manifests | `kubeconform -strict` | **9 resources valid, 0 invalid** |
| Workflows | `actionlint` | **no findings** |

## Safety and cost

- Terraform creates **real AWS resources**. Set a $5 budget alert first.
- `enable_ec2 = false` by default: Practical 13 costs cents and creates no server.
- The S3 practicals also create real AWS resources: follow each practical's destroy/cleanup steps before moving on.
- Always finish with `terraform destroy`, terminate EC2 instances (stop is not enough) and check `aws s3 ls`.
- Never commit `.env`, `terraform.tfvars`, `*.pem` or AWS credentials. `.gitignore` covers them; Gitleaks enforces it.

## Rebuilding the HTML docs

The guides are generated from Markdown so code and styling stay consistent:

```bash
pip install markdown
python docs/build_docs.py   # manual and landing page
python docs/build_steps.py  # click-through build log
```

or simply `make docs`. That writes `docs/student-lab-manual.html`, `docs/index.html` and
`docs/student-step-by-step.html` (the lecturer guide is built only if its source is present).
The deck's shell (CSS and navigation) lives in `docs/_steps_template.html`; its
content is the ordered `slide(...)` calls in `docs/build_steps.py`.
The S3 practicals' student guide (`docs/s3-student-guide.html`) is committed as ready-to-read HTML; its sources and build script are lecturer-only and not part of this repository.

## Licence and reuse

Teaching material for the course above. The application code is intentionally small; adapt it, do not treat it as production software.
