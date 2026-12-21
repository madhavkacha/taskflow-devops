<div class="hero">
  <div class="kicker">TaskFlow · Practicals 12–21 &amp; AWS Workshop Practicals 01–10</div>
  <h1>Start here</h1>
  <p>Standalone HTML guides for the TaskFlow DevOps capstone: a click-through build log that gives you one command per screen, and a lab manual you can follow command by command. For extra practice, a third guide walks through ten task-based AWS workshop practicals: VPC and EC2 with Terraform, S3 security from a private bucket to a WORM vault, Ansible, Docker, Docker Compose and a container deployed on EC2.</p>
  <div class="badges">
    <span class="badge">8 hours total</span>
    <span class="badge">2 &times; 4-hour sessions</span>
    <span class="badge">10 extra workshop practicals</span>
    <span class="badge">Beginner friendly</span>
    <span class="badge">Every command tested</span>
  </div>
</div>

## Choose your document

| Document | Contains |
|---|---|
| **[Step-by-step guide](student-step-by-step.html)** | One command per slide, the output to expect, then click Next. The fastest way through the build in the live session |
| **[Student lab manual](student-lab-manual.html)** | Accounts and software setup, the 8-hour schedule, all ten practicals with commands and expected output, checkpoints, practice tasks, troubleshooting, submission checklist |
| **[AWS workshop — student guide](workshop-student-guide.html)** | Ten separate, task-based workshop practicals (Practical 01–10, Basic → Advanced): VPC, EC2 web server, S3 security, CloudFront, Object Lock, Ansible, Docker, Docker Hub, Compose and a container on EC2. Each has requirements, step-by-step tasks with hints, expected output, verification commands, checkpoints and cleanup — and deliberately **no solutions**: the starter files carry the full tested structure with each decision marked `<CHANGES NEEDED>` |

<div class="callout tip">
<span class="label">Before the session</span>
Read <strong>Prerequisites and accounts</strong> in the student manual. A fresh Ubuntu or WSL2 image has no Git yet, so install it first with <code>sudo apt update &amp;&amp; sudo apt install -y git curl</code> (macOS already has Git), then clone the project and run <code>./scripts/setup.sh</code>. It works on Ubuntu, WSL2 and macOS, installs Terraform, the AWS CLI, Ansible, kubectl, minikube, Trivy, Gitleaks, Docker Engine on Linux, and the Python packages in one go. Finish with <code>./scripts/preflight.sh</code> until every line is <code>[ OK ]</code>. That half hour saves about an hour of live debugging.
</div>

## AWS workshop: ten extra practicals

Alongside the capstone are **ten independent, task-based AWS workshop practicals**, numbered **Practical 01–10**. They follow the workshop syllabus units on cloud networking (VPC, subnets and public IP allocation), web-server deployment on EC2, AWS S3 security, configuration management with Ansible (idempotency), Docker containers and Dockerfiles, Docker Hub tag/push/pull, Docker Compose with a database, and running a Docker container on EC2.

- **01–02 (Basic, Terraform):** build a VPC with public and private subnets, routing and auto-assigned public IPs, then launch an EC2 web server that serves a page on its automatic public IP.
- **03–07 (Intermediate → Advanced, Terraform):** private versioned S3 bucket, KMS encryption with a least-privilege policy, lifecycle and access logging, a private CloudFront site with Origin Access Control, and an Object Lock WORM vault.
- **08 (Intermediate, Ansible + EC2):** configure nginx with a playbook, template and handler, then prove idempotency with `changed=0` on the second run.
- **09–10 (Intermediate → Advanced, Docker):** write a non-root, health-checked Dockerfile, push and pull through Docker Hub, run a web + PostgreSQL Compose stack with a persistent volume, then deploy a container to EC2 with a CLI user-data script.

Each practical has a starter folder in [`workshop-practicals/`](https://github.com/madhavkacha/taskflow-devops/tree/main/workshop-practicals) (see also its [`README.md`](https://github.com/madhavkacha/taskflow-devops/blob/main/workshop-practicals/README.md)). Every starter file is the complete tested structure with only the values you must work out replaced by `<CHANGES NEEDED>` plus a task-numbered hint, and every Terraform practical uses random-suffixed resource names, so a whole class can work in one shared AWS account without collisions.

**[Open the AWS workshop student guide](workshop-student-guide.html)**

The public guide deliberately contains **no complete solutions**: it gives you the scenario, requirements, task-by-task hints, expected output, verification commands and cleanup, and the starter files give you the tested structure. Replace every `<CHANGES NEEDED>` marker with the value the requirements define — `terraform fmt`, `terraform validate`, `docker build` and `ansible-playbook` fail until you do, which is your progress signal. Work through its "Before you start" section first: it covers the tools, AWS and Docker permissions, cost and safety rules, and the conventions shared by all ten practicals. The older S3-only link `s3-student-guide.html` now redirects to this guide.

## What you will build

```text
Terraform  →  AWS S3 + security group (+ optional EC2)
Ansible    →  nginx configured, second run changes nothing
Docker     →  taskflow:1.0.0, non-root, healthy
Docker Hub →  the same image available anywhere
Compose    →  web + PostgreSQL, data survives restart   ← the runnable mini-project
Actions    →  lint, test, build, smoke test on every push
Trivy      →  0 HIGH/CRITICAL findings
Gitleaks   →  no secrets in the repo
Kubernetes →  2 replicas + Service on minikube
EC2        →  the same container, opened from a public URL, then deleted
```

## The project repository

The guides assume this folder layout:

```text
taskflow-devops/
├── app/            Flask app, tests, Dockerfile
├── terraform/      infrastructure
├── ansible/        configuration management
├── k8s/            Kubernetes manifests
├── .github/        CI and security workflows
├── scripts/        setup, preflight, smoke test, EC2 deploy
├── docs/           the guides and this page
├── practice/       task sheets and templates
└── workshop-practicals/   starter folders for Practicals 01–10
```

See [`README.md`](../README.md) for the quick start, the practical map and the tested evidence table.
