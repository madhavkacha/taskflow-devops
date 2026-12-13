<div class="hero">
  <div class="kicker">TaskFlow · Practicals 12–21</div>
  <h1>Start here</h1>
  <p>Three documents: a click-through step-by-step guide, a student lab manual you can follow command by command, and a lecturer guide with the run sheet and tested solutions. All standalone HTML &mdash; no internet, server or build step needed.</p>
  <div class="badges">
    <span class="badge">8 hours total</span>
    <span class="badge">2 &times; 4-hour sessions</span>
    <span class="badge">Beginner friendly</span>
    <span class="badge">Every command tested</span>
  </div>
</div>

## Choose your document

| Document | Audience | Contains |
|---|---|---|
| **[Step-by-step guide](student-step-by-step.html)** | Students | One command per slide, the exact output to expect, then click Next. Best for the live session |
| **[Student lab manual](student-lab-manual.html)** | Students | Accounts and software setup, the 8-hour schedule, all ten practicals with commands and expected output, checkpoints, practice tasks, troubleshooting, submission checklist |
| **[Lecturer guide](lecturer-guide.html)** | Lecturer only | Minute-by-minute run sheet, pre-session email, tested solutions to every practice task, 25-mark rubric, 30 viva questions with answers, cleanup and contingency plans |

<div class="callout tip">
<span class="label">First time here?</span>
Read the <strong>Prerequisites and accounts</strong> section of the student manual <em>before</em> the session, install the tools, and run <code>./scripts/preflight.sh</code> until every line is <code>[ OK ]</code>. That single step saves about an hour of live debugging.
</div>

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
├── scripts/        preflight, smoke test, EC2 deploy
├── docs/           the two guides (this page)
└── practice/       task sheets and templates
```

See [`README.md`](../README.md) for the quick start, the practical map and the tested evidence table.

<div class="callout warn">
<span class="label">Do not publish the lecturer guide</span>
It contains the practice-task solutions and the marking scheme. Share `student-lab-manual.html` with students; keep `lecturer-guide.html` in a private branch or off the student template.
</div>
