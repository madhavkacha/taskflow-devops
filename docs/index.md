<div class="hero">
  <div class="kicker">TaskFlow · Practicals 12–21 &amp; AWS S3 Practicals 01–10</div>
  <h1>Start here</h1>
  <p>Standalone HTML guides for the TaskFlow DevOps capstone: a click-through build log that gives you one command per screen, and a lab manual you can follow command by command. For extra practice, a third guide walks through ten task-based Amazon S3 practicals with Terraform, from a private encrypted bucket to a WORM vault.</p>
  <div class="badges">
    <span class="badge">8 hours total</span>
    <span class="badge">2 &times; 4-hour sessions</span>
    <span class="badge">10 extra S3 practicals</span>
    <span class="badge">Beginner friendly</span>
    <span class="badge">Every command tested</span>
  </div>
</div>

## Choose your document

| Document | Contains |
|---|---|
| **[Step-by-step guide](student-step-by-step.html)** | One command per slide, the output to expect, then click Next. The fastest way through the build in the live session |
| **[Student lab manual](student-lab-manual.html)** | Accounts and software setup, the 8-hour schedule, all ten practicals with commands and expected output, checkpoints, practice tasks, troubleshooting, submission checklist |
| **[AWS S3 with Terraform — student guide](s3-student-guide.html)** | Ten separate, task-based Amazon S3 practicals (S3 Practical 01–10, Basic → Advanced). Each has requirements, step-by-step tasks with hints, expected output, verification commands, checkpoints and cleanup — and deliberately **no Terraform solutions**, so you write the configuration yourself |

<div class="callout tip">
<span class="label">Before the session</span>
Read <strong>Prerequisites and accounts</strong> in the student manual. A fresh Ubuntu or WSL2 image has no Git yet, so install it first with <code>sudo apt update &amp;&amp; sudo apt install -y git curl</code> (macOS already has Git), then clone the project and run <code>./scripts/setup.sh</code>. It works on Ubuntu, WSL2 and macOS, installs Terraform, the AWS CLI, Ansible, kubectl, minikube, Trivy, Gitleaks, Docker Engine on Linux, and the Python packages in one go. Finish with <code>./scripts/preflight.sh</code> until every line is <code>[ OK ]</code>. That half hour saves about an hour of live debugging.
</div>

## AWS S3 with Terraform: ten extra practicals

Alongside the capstone are **ten independent, task-based Amazon S3 practicals**, numbered **S3 Practical 01–10**. They run from a private encrypted bucket (Basic) through lifecycle, logging, events, replication and CloudFront (Intermediate/Advanced) to Object Lock and a WORM vault (Advanced). Each practical is its own Terraform root module with a starter folder in [`s3-practicals/`](https://github.com/madhavkacha/taskflow-devops/tree/main/s3-practicals) (see also its [`README.md`](https://github.com/madhavkacha/taskflow-devops/blob/main/s3-practicals/README.md)) and uses random-suffixed resource names, so a whole class can work in one shared AWS account without collisions.

**[Open the AWS S3 with Terraform student guide](s3-student-guide.html)**

The public guide deliberately contains **no complete Terraform code**: it gives you the scenario, requirements, task-by-task hints, expected output, verification commands and cleanup, and you write `main.tf` and `outputs.tf` yourself. Work through its "Before you start" section first: it covers the tools, AWS permissions, cost and safety rules, and the Terraform conventions shared by all ten practicals.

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
└── practice/       task sheets and templates
```

See [`README.md`](../README.md) for the quick start, the practical map and the tested evidence table.
