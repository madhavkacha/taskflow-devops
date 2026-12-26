# TaskFlow — DevOps with Cloud Technologies capstone

One small application taken through the whole DevOps lifecycle: **Terraform → Ansible → Docker → Docker Hub → Compose → GitHub Actions → DevSecOps → Kubernetes → AWS EC2**.

This repository is the tested reference project for **BCA (Hons) Semester VIII, DevOps with Cloud Technologies (2320103481), Practicals 12–21**. It also includes a separate practice track of ten task-based AWS workshop practicals (Terraform VPC, EC2 and S3, Ansible, Docker, Docker Compose and an EC2 container deployment).

> **New to DevOps?** Open the HTML guide, not this file:
>
> - [`docs/student-step-by-step.html`](docs/student-step-by-step.html) — the click-through build log: one command per slide, the expected output, then Next
> - [`docs/student-lab-manual.html`](docs/student-lab-manual.html) — every command, expected output, checkpoint and practice task
> - [`docs/workshop-student-guide.html`](docs/workshop-student-guide.html) — ten extra task-based AWS workshop practicals: VPC and EC2 with Terraform, S3 security, Ansible, Docker and Compose (no solutions included; starter folders in [`workshop-practicals/`](workshop-practicals/) carry the full tested structure with each learner decision marked `<CHANGES NEEDED>`)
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
└── workshop-practicals/      AWS workshop starter folders (Practical 01–10) and README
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

> **Do not push to `madhavkacha/taskflow-devops`.** That clone URL points at the public upstream repository and is **read-only** for you: `git remote -v` shows `madhavkacha` because cloning set `origin` there. Before your first `git push`:
>
> 1. Sign in at [github.com](https://github.com/login) with **your own** GitHub account.
> 2. Open [github.com/new](https://github.com/new). Set **Owner** to your own username, **Repository name** to `taskflow-devops`, choose Public or Private, **do not** tick *Add a README*, *.gitignore* or *licence*, then click **Create repository**. The page must show the new empty repository at `https://github.com/<your-username>/taskflow-devops`.
> 3. Repoint `origin` at **your** repository, replacing `YOUR_GITHUB_USER` with your **real** username (copy it from your GitHub profile — do not run the placeholder literally):
>
> ```bash
> git remote set-url origin https://github.com/YOUR_GITHUB_USER/taskflow-devops.git
> git remote -v   # both lines must show YOUR real username — never YOUR_GITHUB_USER or madhavkacha
> ```
>
> **If `git push` prints `remote: Repository not found` / `fatal: repository 'https://github.com/.../taskflow-devops.git/' not found`, GitHub cannot see a repository at that exact URL for the account it signed in as.** Check, in order: (1) `git remote -v` still contains the literal `YOUR_GITHUB_USER` — replace it and re-run `set-url`; (2) the repository was not created under your account, or has a different name — open `https://github.com/<your-username>/taskflow-devops` in the browser and create it if it is 404; (3) Git is signed in as someone else — private repositories answer "not found" to the wrong account, so clear the saved `git:https://github.com` credential and push again as yourself; (4) your token lacks access — a classic token needs the `repo` scope. Practical 18 of the lab manual walks through each fix and the login prompt.
>
> **If `git push` is rejected** with `! [rejected] main -> main (fetch first)` / `Updates were rejected because the remote contains work that you do not have locally`, the target repository already has commits your clone does not. Never `git push --force`. If the rejected push URL is `madhavkacha/taskflow-devops.git`, stop — you are pushing to the lecturer's repository with the wrong account; repoint `origin` at your own repository first. On **your own** repository, run `git pull --rebase origin main`, resolve any conflicts, then `git push -u origin main` (or `git pull --ff-only origin main` first when you have no local commits or edits to keep).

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

## Extra practice: AWS workshop (Practical 01–10)

A separate practice track of **ten standalone, task-based workshop practicals** lives in [`workshop-practicals/`](workshop-practicals/). They cover the workshop syllabus units on VPC and subnet design, Ansible idempotency, Docker images and registries, Docker Compose with a database, and deploying a container to EC2. Each practical is independent and builds on the previous one only by concept:

| Practical | Practical | Tools | Level | Terraform resources |
|---|---|---|---|---|
| 01 | VPC network foundation: subnets, routing and auto-assigned public IPs | Terraform | Basic | 11 |
| 02 | EC2 web server with automatic public IP allocation | Terraform | Basic | 9 |
| 03 | Private encrypted S3 bucket with versioning and object recovery | Terraform | Intermediate | 7 |
| 04 | Customer-managed KMS encryption with a least-privilege bucket policy | Terraform | Intermediate | 9 |
| 05 | Lifecycle cost control and server access logging to a hardened bucket | Terraform | Intermediate | 14 |
| 06 | Private static website delivered by CloudFront with Origin Access Control | Terraform, CloudFront | Advanced | 10 |
| 07 | S3 Object Lock and a WORM vault with Governance retention | Terraform | Advanced | 7 |
| 08 | Configuration management with Ansible: idempotent nginx deployment | Ansible, EC2 | Intermediate | 9 (supplied target) |
| 09 | Docker fundamentals: containerise the TaskFlow app and publish it to Docker Hub | Docker | Intermediate | — |
| 10 | Docker Compose web + PostgreSQL stack and container deployment on EC2 | Compose, EC2, AWS CLI | Advanced | — |

Follow the requirements, step-by-step tasks and hints, expected output, verification commands, checkpoints and cleanup in **[`docs/workshop-student-guide.html`](docs/workshop-student-guide.html)**, starting with its "Before you start" section. The public guide deliberately contains **no solutions**. Each starter file in [`workshop-practicals/`](workshop-practicals/) is the complete, tested structure of that practical with the values you are meant to work out replaced by a literal `<CHANGES NEEDED>` marker and a hint that names its task — for example `map_public_ip_on_launch = <CHANGES NEEDED>   # T3: automatic public IPv4 on launch`. You supply those values, so the decisions stay yours while the scaffolding does not get in the way. Every Terraform practical uses random-suffixed resource names so a whole class can work in one shared AWS account without collisions. Destroy each practical after its verification: running EC2 instances, KMS keys, CloudFront distributions and stored objects can cost money if left behind. The Docker Hub push/pull step in Practical 09 needs your own free Docker Hub account and access token.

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
- The workshop practicals also create real AWS resources (including `t3.micro` EC2 instances in Practicals 02, 08 and 10): follow each practical's cleanup steps before moving on.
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
The workshop student guide (`docs/workshop-student-guide.html`) is committed as ready-to-read HTML; its sources and build script are lecturer-only and not part of this repository. The old `docs/s3-student-guide.html` URL now redirects to it.

## Licence and reuse

Teaching material for the course above. The application code is intentionally small; adapt it, do not treat it as production software.
