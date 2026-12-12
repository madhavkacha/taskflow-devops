# TaskFlow — DevOps with Cloud Technologies capstone

One small application taken through the whole DevOps lifecycle: **Terraform → Ansible → Docker → Docker Hub → Compose → GitHub Actions → DevSecOps → Kubernetes → AWS EC2**.

This repository is the tested reference project for **BCA (Hons) Semester VIII, DevOps with Cloud Technologies (2320103481), Practicals 12–21**.

> **New to DevOps?** Open the HTML lab manual, not this file:
>
> - [`docs/student-lab-manual.html`](docs/student-lab-manual.html) — every command, expected output, checkpoint and practice task
> - [`docs/lecturer-guide.html`](docs/lecturer-guide.html) — 4 h + 4 h run sheet, tested solutions, viva answers, rubric
> - [`docs/index.html`](docs/index.html) — landing page that links both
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
├── scripts/                  preflight.sh, smoke-test.sh, deploy-to-ec2.sh, ec2-user-data.sh
├── docs/                     HTML lab manual, lecturer guide, source Markdown
└── practice/                 task sheets, evidence log, reflection template
```

## Quick start (Docker Desktop running)

```bash
git clone <this-repo> taskflow-devops
cd taskflow-devops
chmod +x scripts/*.sh
./scripts/preflight.sh          # every line must be [ OK ]
docker compose up -d --build
./scripts/smoke-test.sh http://localhost:8000
```

Open <http://localhost:8000>. To stop and keep data: `docker compose down`. To wipe the database: `docker compose down -v`.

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
| 21 | AWS EC2 | Docker on EC2, public URL, cleanup | screenshot + zero running resources |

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
| Terraform (EC2 path) | `plan -var enable_ec2=true` | **10 to add** |
| Ansible | playbook run twice | **changed=4 → changed=0** |
| K8s manifests | `kubeconform -strict` | **9 resources valid, 0 invalid** |
| Workflows | `actionlint` | **no findings** |

## Safety and cost

- Terraform creates **real AWS resources**. Set a $5 budget alert first.
- `enable_ec2 = false` by default: Practical 13 costs cents and creates no server.
- Always finish with `terraform destroy`, terminate EC2 instances (stop is not enough) and check `aws s3 ls`.
- Never commit `.env`, `terraform.tfvars`, `*.pem` or AWS credentials. `.gitignore` covers them; Gitleaks enforces it.

## Rebuilding the HTML docs

The guides are generated from Markdown so code and styling stay consistent:

```bash
pip install markdown
python docs/build_docs.py
```

This writes `docs/student-lab-manual.html`, `docs/lecturer-guide.html` and `docs/index.html`.

## Licence and reuse

Teaching material for the course above. The application code is intentionally small; adapt it, do not treat it as production software.
