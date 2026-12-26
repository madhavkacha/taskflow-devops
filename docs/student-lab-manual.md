<div class="hero">
  <div class="kicker">BCA (Hons) · Semester VIII · DevOps with Cloud Technologies · 2320103481</div>
  <h1>TaskFlow: ship one real app through the whole DevOps pipeline</h1>
  <p>Ten practicals (12–21), one small application, and one clear outcome: a task manager that is described in Terraform, configured by Ansible, packaged with Docker, tested by GitHub Actions, scanned by Trivy and Gitleaks, deployed to Kubernetes, and opened in a browser from an AWS EC2 instance.</p>
  <div class="badges">
    <span class="badge">8 hours total</span>
    <span class="badge">4 h live + 4 h guided lab</span>
    <span class="badge">Beginner friendly</span>
    <span class="badge">Every command included</span>
    <span class="badge">Ubuntu, WSL2 or macOS</span>
  </div>
</div>

<div class="callout tip">
<span class="label">Prefer one screen per step?</span>
Open the <a href="student-step-by-step.html"><strong>step-by-step guide</strong></a>: one command per slide, the exact output to expect, then click <strong>Next</strong>. It follows this manual exactly, so you can use either one.
</div>

## Before you start: read this page

This manual assumes **you have never used Linux, Docker, Terraform or Kubernetes**. You do **not** need to memorise commands. You need to run them, read the output, and be able to explain what happened.

You will work with a ready-made project called **TaskFlow**. It is deliberately small: a web page, a REST API, and a database. The point is not the application code — the point is everything around it.

<div class="callout tip">
<span class="label">The one-sentence outcome</span>
By the end you can open a browser, see TaskFlow running, add a task, restart the server, and still see the task — because the data is in PostgreSQL, not in the container.
</div>

### What you will be able to demonstrate

<div class="kpi-grid">
  <div class="kpi"><b>12–13</b><span>Terraform plan, apply and destroy real AWS resources</span></div>
  <div class="kpi"><b>14</b><span>Ansible configures nginx and proves idempotency (changed=0)</span></div>
  <div class="kpi"><b>15–17</b><span>Docker image + Compose stack running locally with PostgreSQL</span></div>
  <div class="kpi"><b>18–19</b><span>Green GitHub Actions pipeline + Trivy/Gitleaks evidence</span></div>
  <div class="kpi"><b>20</b><span>TaskFlow pods and service running on minikube</span></div>
  <div class="kpi"><b>21</b><span>Container running on EC2, opened by public IP, then deleted</span></div>
</div>

### The 8-hour plan (2 × 4-hour sessions)

| Time | Session 1 — build and run | Practical | You produce |
|---|---|---|---|
| 0:00–0:15 | Welcome, architecture, safety rules | — | Mental map + AWS budget check |
| 0:15–0:35 | Read Terraform, `init`, `plan` | 12 | A plan with 6 resources |
| 0:35–1:15 | `apply` and `destroy` S3 + security group | 13 | Console screenshot + clean destroy |
| 1:15–1:30 | Break | — | — |
| 1:30–2:00 | Ansible installs nginx; second run is `changed=0` | 14 | Idempotency proof |
| 2:00–2:40 | Build and run the Docker image | 15 | `taskflow:1.0.0` container |
| 2:40–3:05 | Tag and push to Docker Hub | 16 | Public image |
| 3:05–3:15 | Break | — | — |
| 3:15–3:50 | Compose: web + PostgreSQL | 17 | **Runnable mini-project** at `localhost:8000` |
| 3:50–4:00 | Retro + push code to GitHub | — | GitHub repo ready |

| Time | Session 2 — automate, secure, deploy | Practical | You produce |
|---|---|---|---|
| 0:00–0:10 | Recap and repo check | — | Green local tests |
| 0:10–1:00 | GitHub Actions: green, break, fix | 18 | CI run history |
| 1:00–1:30 | Trivy image scan + Gitleaks secret scan | 19 | Scan reports |
| 1:30–1:40 | Break | — | — |
| 1:40–2:40 | Kubernetes on minikube | 20 | Pods, Deployment, Service |
| 2:40-3:30 | Terraform + cloud-init deploy; open the public URL | 21 | Public URL + cleanup |
| 3:30–3:40 | Cost cleanup and evidence check | — | Zero running AWS resources |
| 3:40–4:00 | Final demo + viva + submission | — | Completed checklist |

<div class="callout warn">
<span class="label">Do the pre-work at home</span>
The live session is 4 hours. Installing Windows updates, WSL, Docker, Terraform and Ansible during the session will eat 60–90 minutes. Complete the <strong>accounts</strong> and <strong>software setup</strong> sections before you arrive. Run <code>./scripts/preflight.sh</code> until it is all green.
</div>

## Prerequisites and accounts (do this before the session)

### 1. Accounts you already have (from Practicals 8–11)

You created these earlier in the course. **Do not create duplicates** — sign in and verify they still work. If you lost access, recreate only the missing account.

| Account | Why you need it now | Verify before the session |
|---|---|---|
| **GitHub** | Host the repo and run GitHub Actions (Practical 18) | You can sign in and create a repository |
| **Docker Hub** | Push and pull your image (Practical 16, used by Practical 21) | You can sign in at <https://hub.docker.com> |
| **AWS** | S3 and security group (Practical 13), EC2 instance (Practical 21) | `aws sts get-caller-identity` shows your **IAM user**, not `root` |

<div class="callout danger">
<span class="label">AWS cost safety — non-negotiable</span>
These practicals create **real** cloud resources in **your** account: an S3 bucket, a security group, and in Practical 21 one **t3.micro** instance. A forgotten instance or NAT Gateway costs money. Keep the <strong>$5 budget alert</strong> from Practical 8, use one region (for example <strong>us-east-1</strong>), and run the cleanup steps at the end of Practicals 13 and 21. Never create a NAT Gateway for this lab.
</div>

<div class="callout note">
<span class="label">Preparing before the session</span>
If your lecturer asked you to come ready, complete <strong>the setup and Practicals 12-15</strong> at home and stop at <strong>Checkpoint 15</strong>. Practicals 12, 14 and 15 need no cloud account. Practical 13 creates real AWS resources, so do it at home only if you already have your IAM user; it makes an empty bucket and a security group, no EC2 instance, so it costs effectively nothing. Practical 16 (push to Docker Hub) and everything after it is done in class. Before you close the laptop, run <code>trivy image --download-db-only</code> once - it downloads the ~150 MB vulnerability database so the Practical 19 scan does not wait for it.
</div>

### 2. Verify your AWS account (2 minutes)

Run these **before** the session, in the same terminal you will use for the lab (Ubuntu, WSL2 or macOS):

```bash
aws sts get-caller-identity
aws configure get region
```

Expected: your IAM user ARN (for example `arn:aws:iam::123456789012:user/devops-student`) and a region such as `us-east-1`. If `get region` prints nothing, run `aws configure` and set the region.

Then confirm in the console:

1. **Billing → Budgets** has a monthly budget (for example $5) with an email alert.
2. The IAM user has **AmazonS3FullAccess** and **AmazonEC2FullAccess**. `IAMReadOnlyAccess` is enough for the optional SSM feature, because `enable_ssm` stays `false`.
3. The top-right region is the same one printed by `aws configure get region`.

<div class="callout warn">
<span class="label">Never use the root access key</span>
The root user can delete the whole account. Use the IAM user's access key for the CLI and Terraform. Never commit the CSV, `.env`, or `~/.aws/credentials` to Git.
</div>

### 3. Software you need

| Tool | Minimum version | Why you need it | Runs on |
|---|---|---|---|
| Windows 11/10 + WSL2, **or** Ubuntu 22.04+, **or** macOS 13+ | WSL 2 / 22.04 / 13 | The terminal every command runs in | Your machine |
| Docker Engine (Ubuntu, WSL2) or Docker Desktop / Colima (macOS) | 24.x / 4.x | Build and run containers | All three |
| Git | 2.30+ | Version control | All three |
| Python | 3.10+ | Run tests, build docs | All three |
| Terraform | 1.5+ | Infrastructure as Code | All three |
| AWS CLI v2 | 2.x | Check credentials, inspect resources | All three |
| Ansible | 2.10+ | Configuration management | Linux, WSL2, macOS |
| kubectl | 1.28+ | Talk to Kubernetes | All three |
| minikube | 1.32+ | Local Kubernetes cluster | All three |
| Trivy | 0.50+ | Scan images for vulnerabilities | All three |
| Gitleaks | 8.18+ | Detect secrets in Git | All three |

**Hardware:** 8 GB RAM minimum (16 GB comfortable), 25 GB free disk, virtualization enabled in BIOS (Windows and Linux). Docker and minikube together need about 4 GB RAM.

<div class="callout tip">
<span class="label">Shortcut: one script does steps 4–6</span>
The script cannot install itself, so you still need <b>Git</b> to clone the repository. On a fresh Ubuntu or WSL2 image install it first: <code>sudo apt update &amp;&amp; sudo apt install -y git curl</code> (macOS already has Git; <code>git --version</code> confirms it). Then clone the repository (step 8), run <code>./scripts/setup.sh</code>, and come back to step 7 to configure AWS. On Ubuntu and WSL2 the script installs Docker Engine and starts it. On macOS it uses Homebrew and installs Colima when no Docker is running. Either way it also adds Terraform, the AWS CLI, Ansible, kubectl, minikube, Trivy, Gitleaks and the Python packages, creates <code>.env</code>, and prints your public IP. It is safe to run more than once. The manual keeps the long route so you can see what was installed and repair it by hand.
</div>

### 4. Install WSL2 and Ubuntu (Windows only)

```powershell
wsl --install -d Ubuntu-22.04
```

Already on Ubuntu or macOS? Skip this step and go to step 5. On Windows, restart if asked, open **Ubuntu** from the Start menu, create a Linux username and password, then run:

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y git curl unzip jq python3 python3-pip python3-venv ansible
```

### 5. Install Docker

Docker is the one tool whose install differs by system. Use your block.

**Ubuntu 22.04/24.04 and WSL2** — `./scripts/setup.sh` (step 8) installs Docker Engine and starts it. To do it by hand:

```bash
sudo apt install -y docker.io docker-compose-v2 docker-buildx
sudo service docker start
sudo usermod -aG docker "$USER"
```

Close the terminal and open a new one so the group change applies, then verify:

```bash
docker run --rm hello-world
docker compose version
```

**macOS 13+** — install Docker Desktop from <https://www.docker.com/products/docker-desktop/>, or stay on the command line with Colima:

```bash
brew install colima docker docker-compose docker-buildx
mkdir -p ~/.docker/cli-plugins
ln -sfn "$(brew --prefix)/opt/docker-compose/bin/docker-compose" ~/.docker/cli-plugins/docker-compose
ln -sfn "$(brew --prefix)/opt/docker-buildx/bin/docker-buildx" ~/.docker/cli-plugins/docker-buildx
colima start --cpu 2 --memory 4
```

Then run `docker run --rm hello-world` and `docker compose version`.

**Windows with Docker Desktop** — install it, then:

1. **Settings → General** → enable **Use the WSL 2 based engine**.
2. **Settings → Resources → WSL Integration** → enable your Ubuntu distribution.
3. **Apply & restart**. In Ubuntu, verify with `docker run --rm hello-world` and `docker compose version`.

In every case you should see the Docker whale message and a Compose version such as `v2.30+`.

### 6. Install Terraform, AWS CLI, kubectl, minikube, Trivy and Gitleaks

**Ubuntu and WSL2:** copy this whole block. It uses the official package repositories and binaries.

```bash
# --- Terraform (HashiCorp apt repository) ---
sudo apt-get install -y gnupg software-properties-common
wget -O- https://apt.releases.hashicorp.com/gpg | \
  sudo gpg --dearmor --yes -o /usr/share/keyrings/hashicorp-archive-keyring.gpg
echo "deb [signed-by=/usr/share/keyrings/hashicorp-archive-keyring.gpg] https://apt.releases.hashicorp.com $(lsb_release -cs) main" | \
  sudo tee /etc/apt/sources.list.d/hashicorp.list
sudo apt-get update && sudo apt-get install -y terraform

# --- AWS CLI v2 ---
curl -s "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o /tmp/awscliv2.zip
unzip -q -o /tmp/awscliv2.zip -d /tmp
sudo /tmp/aws/install --update

# --- kubectl ---
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
sudo install -o root -g root -m 0755 kubectl /usr/local/bin/kubectl
rm -f kubectl

# --- minikube ---
curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64
sudo install minikube-linux-amd64 /usr/local/bin/minikube
rm -f minikube-linux-amd64

# --- Trivy (official apt repository) ---
sudo apt-get install -y wget apt-transport-https gnupg lsb-release
wget -qO - https://aquasecurity.github.io/trivy-repo/deb/public.key | \
  sudo gpg --dearmor --yes -o /usr/share/keyrings/trivy.gpg
echo "deb [signed-by=/usr/share/keyrings/trivy.gpg] https://aquasecurity.github.io/trivy-repo/deb $(lsb_release -sc) main" | \
  sudo tee /etc/apt/sources.list.d/trivy.list
sudo apt-get update && sudo apt-get install -y trivy

# --- Gitleaks (pinned binary; change the version if the URL 404s) ---
curl -sSL https://github.com/gitleaks/gitleaks/releases/download/v8.30.1/gitleaks_8.30.1_linux_x64.tar.gz \
  | tar -xz -C /tmp gitleaks
sudo install /tmp/gitleaks /usr/local/bin/gitleaks
rm -f /tmp/gitleaks
```

**macOS (Homebrew):** if `brew --version` fails, install Homebrew once:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Then, in a new terminal:

```bash
brew install terraform awscli ansible kubectl minikube trivy gitleaks jq python
```

`./scripts/setup.sh` runs exactly this for you on macOS.

Verify every tool:

```bash
terraform version
aws --version
kubectl version --client
minikube version
ansible-playbook --version
trivy --version
gitleaks version
```

<div class="callout note">
<span class="label">No admin rights on your laptop?</span>
Use the college Linux server (ask for an account) or a lab PC. Docker needs administrator rights once on Windows and Linux. If you cannot install anything, pair with a classmate for Practicals 15–21 and still complete the reading/planning tasks.
</div>

### 7. Configure AWS CLI with the IAM user (not root)

```bash
aws configure
```

Enter the access key and secret key from the CSV, region `us-east-1`, output `json`. Then check:

```bash
aws sts get-caller-identity
```

Expected shape:

```json
{
  "UserId": "AIDA...",
  "Account": "123456789012",
  "Arn": "arn:aws:iam::123456789012:user/devops-student"
}
```

If you see `root`, stop and configure the IAM user instead.

### 8. Get the project and run the pre-flight check

The project is public at <https://github.com/madhavkacha/taskflow-devops>. First check that Git is installed. A fresh Ubuntu or WSL2 image ships without it, and `git clone` then stops with `Command 'git' not found`:

```bash
git --version        # expected: git version 2.34.1 (or newer)
```

If that says `command not found`, install Git and curl once:

```bash
sudo apt update && sudo apt install -y git curl
git --version
```

On macOS Git is already present; if it is not, `git --version` offers to install the Xcode Command Line Tools (or run `brew install git`).

Now clone the repository and run the pre-flight check:

```bash
cd ~
git clone https://github.com/madhavkacha/taskflow-devops.git
cd taskflow-devops
chmod +x scripts/*.sh
./scripts/setup.sh        # skip this line if you did steps 4-6 by hand
./scripts/preflight.sh
```

This clone's `origin` points at the public upstream repository under `madhavkacha` and is **read-only for you**. Do not run `git push` until Practical 18, where you create your own empty `taskflow-devops` repository under your GitHub account and repoint `origin` with `git remote set-url origin https://github.com/YOUR_GITHUB_USER/taskflow-devops.git`. Run `git remote -v` before any push: both lines must show **your** username, never `madhavkacha`.

Expected ending:

```text
All required tools are installed. You are ready.
```

If a line says `[MISS]`, fix that tool using the install section, then run the script again. Do not continue until it is green.

## The project you are deploying

### File map (what each folder is for)

```text
taskflow-devops/
├── app/                     Flask app, tests, Dockerfile
│   ├── app.py               API + web page
│   ├── tests/test_app.py    7 automated tests
│   └── Dockerfile           multi-stage, non-root image
├── compose.yaml             web + PostgreSQL + optional Adminer
├── terraform/               S3, security group, optional EC2
├── ansible/                 nginx playbook + idempotency demo
├── k8s/                     Namespace, ConfigMap, Secret, Postgres, Deployment, Service
├── .github/workflows/       ci.yml + security.yml
├── scripts/                 setup, preflight, smoke test, wait, EC2 deploy
└── docs/                    this manual + step-by-step guide
```

### Architecture (the picture to draw in your journal)

```text
                 git push
                    │
                    ▼
        ┌───────────────────────┐
        │   GitHub Actions      │
        │  lint → test → build  │
        │  Trivy + Gitleaks     │
        └───────────┬───────────┘
                    │ image
                    ▼
   ┌────────────────────────────────────┐
   │ Docker image: taskflow:1.0.0       │
   │ Flask + Gunicorn, non-root user    │
   └───────┬───────────────────┬────────┘
           │                   │
           ▼                   ▼
   Docker Compose        Kubernetes (minikube)        AWS EC2
   web + PostgreSQL      Deployment + Service         Docker + SQLite volume
           │                   │                         │
           └───────────────────┴─────────────────────────┘
                          Browser :8000 / :80
```

### The application endpoints you will test

| Endpoint | What it proves |
|---|---|
| `GET /health` | The process is alive (liveness) |
| `GET /ready` | The database connection works (readiness) |
| `GET /api/tasks` | The API returns JSON |
| `POST /api/tasks` | You can write data |
| `GET /metrics` | Prometheus-style counters (links to Practical 11) |

---

# Session 1 — Build and run the mini-project

## <span class="num">12</span> Read Terraform like a DevOps engineer

<div class="meta"><span>20 minutes</span><span>CO4</span><span>Terraform</span><span>No AWS cost</span></div>

**Goal:** open a Terraform project you did not write, identify its provider, resources, variables and outputs, then run `terraform init` and `terraform plan` without creating anything.

**New idea — Infrastructure as Code (IaC):** instead of clicking buttons in the AWS console, you write a text file that describes the infrastructure you want. Terraform reads the file, compares it with the real world, and shows you a plan. The file is the source of truth and can be reviewed like code.

### 1. Walk through the files

```bash
cd ~/taskflow-devops/terraform
ls -1
```

Expected:

```text
main.tf
outputs.tf
terraform.tfvars.example
variables.tf
versions.tf
```

Open each file in VS Code (`code .`) or with `less`. Answer these questions in your journal:

| Question | Where to look | Answer |
|---|---|---|
| Which cloud provider? | `versions.tf` | `hashicorp/aws` (plus `random`) |
| Which region? | `variables.tf` | `var.aws_region`, default `us-east-1` |
| How many resources? | `main.tf` | 6 (S3 bucket, versioning, encryption, public-access block, random ID, security group) |
| Which resource costs money? | `main.tf` | S3 storage and optional EC2 (off by default) |
| What are the outputs? | `outputs.tf` | bucket name, bucket ARN, security group ID, optional EC2 values |

### 2. Create your variable file

Terraform needs your public IP for SSH. Find it:

```bash
curl -s https://checkip.amazonaws.com
```

Create `terraform.tfvars` (this file is git-ignored):

```bash
cd ~/taskflow-devops/terraform
cp terraform.tfvars.example terraform.tfvars
nano terraform.tfvars
```

Change two lines — put **your** IP with `/32`, and make `aws_region` the same value that `aws configure get region` prints:

```hcl
aws_region       = "us-east-1"          # must match: aws configure get region
allowed_ssh_cidr = "49.36.10.20/32"     # example only — use your own IP
```

This one rule saves you a confusing hour. Terraform uses `aws_region`; every `aws ...` command in Practicals 13 and 21 uses the CLI region. If they differ, the resources are created in one region and the verification commands look in another, so `aws ec2 describe-security-groups` answers `InvalidGroup.NotFound` even though the group exists.

Save with `Ctrl+O`, `Enter`, then exit with `Ctrl+X`.

### 3. Initialise and plan

```bash
terraform init
terraform validate
terraform plan
```

Expected (trimmed):

```text
Terraform has been successfully initialized!
Success! The configuration is valid.

Plan: 6 to add, 0 to change, 0 to destroy.
```

<div class="callout tip">
<span class="label">Plan works without a working AWS account</span>
The provider block sets `skip_credentials_validation`, `skip_metadata_api_check` and `skip_requesting_account_id` to `true`, so Terraform never calls AWS during `plan`. It still wants *some* credentials before it configures the provider, so if you have not run `aws configure` yet, repeat the plan with example values:

```bash
AWS_ACCESS_KEY_ID=AKIAIOSFODNN7EXAMPLE \
AWS_SECRET_ACCESS_KEY=wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY \
terraform plan
```

Without any credentials at all the plan stops with an error about credentials — `No valid credential sources found`, or `failed to refresh cached credentials, no EC2 IMDS role found`. Nothing is created either way; `apply` is the command that needs a real account.
</div>

<div class="callout tip">
<span class="label">Names never clash, even in a shared AWS account</span>
Keep `project_name = "taskflow"` and `environment = "dev"` exactly as they are. Terraform generates a fresh random 8-character suffix (`random_id.bucket_suffix`) for each deployment and appends it to every name AWS requires to be unique: the S3 bucket (`taskflow-dev-artifacts-<suffix>`), the security group (`taskflow-dev-sg-<suffix>`), the optional IAM role and instance profile, and the EC2 Name tag. Two students running the same commands in the same account therefore create different resources, and each `terraform destroy` removes only its own. The suffix appears as `(known after apply)` in the plan and in `bucket_name` after `apply` — never hardcode it in `terraform.tfvars`.
</div>

### Checkpoint 12

- [ ] You can point at the provider, the 6 resources, the 7 outputs declared in `outputs.tf` (3 have values now, the EC2 ones stay `null`) and the `allowed_ssh_cidr` variable.
- [ ] `terraform validate` says **Success**.
- [ ] `terraform plan` says **6 to add**.
- [ ] No AWS resource has been created yet.

**Practice task:** add an output called `bucket_domain_name` that returns `aws_s3_bucket.artifacts.bucket_domain_name`. Run `terraform plan` and confirm the new output appears.

**Viva:** What is the difference between `terraform plan` and `terraform apply`? Why should the plan be reviewed before applying?

## <span class="num">13</span> Terraform on AWS: apply and destroy

<div class="meta"><span>40 minutes</span><span>CO4</span><span>AWS cost: cents</span><span>Destroy at the end</span></div>

**Goal:** create a versioned, encrypted, private S3 bucket and a security group with real AWS credentials, inspect them, then destroy everything and prove the cleanup.

<div class="callout danger">
<span class="label">Before you type apply</span>
Confirm `aws sts get-caller-identity` shows the IAM user, and your $5 budget alert exists. Keep `enable_ec2 = false` in `terraform.tfvars` for this practical.
</div>

### 1. Apply

```bash
cd ~/taskflow-devops/terraform
terraform apply
```

Type `yes` when prompted. Expected ending:

```text
Apply complete! Resources: 6 added, 0 changed, 0 destroyed.

Outputs:

bucket_arn        = "arn:aws:s3:::taskflow-dev-artifacts-xxxxxxxx"
bucket_name       = "taskflow-dev-artifacts-xxxxxxxx"
security_group_id = "sg-0123456789abcdef0"
```

Your bucket and security group end with the same random 8-character suffix (for example `taskflow-dev-artifacts-7f3a2c9b` and `taskflow-dev-sg-7f3a2c9b`), so they are different from every other student's even when the class shares one AWS account. The commands below read the names from `terraform output`; do not copy a name from this page.

### 2. Prove the bucket is safe

```bash
BUCKET=$(terraform output -raw bucket_name)
aws s3api get-bucket-versioning --bucket "$BUCKET"
aws s3api get-bucket-encryption --bucket "$BUCKET"
aws s3api get-public-access-block --bucket "$BUCKET"
```

Expected highlights:

```json
{ "Status": "Enabled" }
"SSEAlgorithm": "AES256"
"BlockPublicAcls": true, "BlockPublicPolicy": true, ...
```

In the AWS Console, open **S3 → your bucket → Properties** and take a screenshot showing **Bucket Versioning: Enabled** and **Default encryption: SSE-S3**.

### 3. Prove the security group is restricted

```bash
SG=$(terraform output -raw security_group_id)
aws ec2 describe-security-groups --group-ids "$SG" \
  --query "SecurityGroups[0].IpPermissions[].{Port:FromPort,CIDR:IpRanges[0].CidrIp}" \
  --output table
```

Expected: port 22 only from your `/32`, ports 80 and 8000 from `0.0.0.0/0`.

### 4. Destroy and verify

```bash
terraform destroy
```

Type `yes`. Expected:

```text
Destroy complete! Resources: 6 destroyed.
```

Verify the bucket is gone:

```bash
aws s3 ls | grep taskflow || echo "Clean: no taskflow bucket"
```

<div class="callout warn">
<span class="label">InvalidGroup.NotFound or NoSuchBucket, but the plan worked?</span>
Your AWS CLI region and `aws_region` in `terraform.tfvars` disagree. Check both with `aws configure get region` and `grep aws_region terraform.tfvars`, then either set them to the same value or add `--region us-east-1` to the `aws` command. Terraform always uses `aws_region`.
</div>

<div class="callout warn">
<span class="label">If destroy fails</span>
The S3 bucket must be empty. Terraform created it empty, but if you uploaded a file, delete the objects first (or set `force_destroy = true` on the bucket for the demo). Never leave a bucket or security group behind "for later".
</div>

### Checkpoint 13

- [ ] Console screenshot of versioning + encryption.
- [ ] `terraform output` values recorded.
- [ ] `terraform destroy` says **6 destroyed**.
- [ ] `aws s3 ls` shows no `taskflow` bucket.

**Practice task:** add a lifecycle rule that expires objects after 30 days, and set `force_destroy = true` on the bucket so `destroy` works even if someone uploads a file. Plan the change, then destroy.

**Viva:** Why is `terraform destroy` part of the workflow, not an afterthought? What happens to the `.tfstate` file after destroy?

## <span class="num">14</span> Ansible: configure nginx and prove idempotency

<div class="meta"><span>30 minutes</span><span>CO4</span><span>No cloud required</span><span>Linux or WSL2</span></div>

**Goal:** run a ready-made playbook that installs nginx and deploys a page, then run it again and show that Ansible changes nothing.

**New idea — configuration management:** Terraform creates the server; Ansible configures what is *inside* the server. A good playbook is **idempotent**: running it once or ten times leaves the machine in the same state.

### 1. Read the playbook

```bash
cd ~/taskflow-devops/ansible
cat playbook-webserver.yml
```

Notice the parts:

| Part | Meaning |
|---|---|
| `hosts: webservers` | Which machines to configure |
| `become: true` | Use `sudo` |
| `apt`, `template`, `service`, `wait_for` | Tasks (modules) |
| `notify: Reload nginx` | Only reload if the page changed |
| `handlers:` | Deferred action at the end |

### 2. Run it against your own machine

The `inventory.local.ini` file tells Ansible to configure `localhost` directly:

```bash
cat inventory.local.ini
ansible-playbook -i inventory.local.ini playbook-webserver.yml --ask-become-pass
```

<div class="callout warn">
<span class="label">On macOS?</span>
The playbook uses the <code>apt</code> and <code>service</code> modules, which only exist on Linux. On macOS, run Ansible against a Linux target instead: the EC2 instance from Practical 21, a Multipass VM (<code>brew install multipass</code>, then <code>multipass launch --name lab</code>), or a Ubuntu container. Point the inventory at that host and the playbook runs unchanged. <code>ansible-playbook --syntax-check</code> works locally on macOS for reading practice.
</div>

Enter your Ubuntu password when prompted. If Ansible refuses to start with `requires the locale encoding to be UTF-8`, run `export LANG=C.UTF-8 LC_ALL=C.UTF-8` once in that terminal and repeat the command; some Ubuntu installs default to `LANG=en_IN`, which is ISO-8859-1.

Expected first run (trimmed):

```text
TASK [Install nginx] *************************** changed: [localhost]
TASK [Deploy the landing page] ***************** changed: [localhost]
TASK [Ensure nginx is enabled and running] ***** changed: [localhost]
RUNNING HANDLER [Reload nginx] ***************** changed: [localhost]

PLAY RECAP
localhost : ok=7 changed=4 unreachable=0 failed=0
```

### 3. Prove idempotency

Run the **exact same command** again:

```bash
ansible-playbook -i inventory.local.ini playbook-webserver.yml --ask-become-pass
```

Expected:

```text
PLAY RECAP
localhost : ok=6 changed=0 unreachable=0 failed=0
```

`changed=0` is the evidence. Ansible checked nginx, the template and the service, found them already correct, and did nothing.

### 4. See the page

Open a second terminal:

```bash
curl -s http://localhost | head -20
```

You should see `TaskFlow · Ansible demo`, the hostname, Ubuntu version and app version.

<div class="callout note">
<span class="label">Using a real EC2 server instead</span>
Replace the host in `inventory.ini` with your EC2 public IP and key path, then run `ansible-playbook -i inventory.ini playbook-webserver.yml`. The result is the same, but you need an EC2 instance (Practical 21).
</div>

### Checkpoint 14

- [ ] First run shows `changed=4` (or a similar non-zero number).
- [ ] Second run shows `changed=0`.
- [ ] `curl http://localhost` shows the Ansible-generated page.
- [ ] You can explain why a handler only runs when notified.

**Practice task:** add a task that installs `curl` and a handler that reloads nginx only when the template changes. Run the playbook twice and capture both `PLAY RECAP` lines.

**Viva:** What does idempotency mean? Give an example of a task that is *not* idempotent and how to fix it.

## <span class="num">15</span> Docker: build and run the TaskFlow image

<div class="meta"><span>40 minutes</span><span>CO5</span><span>Local</span><span>Port 8000</span></div>

**Goal:** read a multi-stage Dockerfile, build `taskflow:1.0.0`, run it, and prove it is healthy and non-root.

**New idea — containers:** a container packages the application, its libraries and its runtime into one image. The same image runs on your laptop, in CI, on Kubernetes and on EC2.

### 1. Stop anything using port 8000

If Compose is running from an earlier attempt:

```bash
cd ~/taskflow-devops
docker compose down
docker rm -f taskflow 2>/dev/null || true
```

### 2. Read the Dockerfile

```bash
cat app/Dockerfile
```

The important lines:

```dockerfile
FROM python:3.12-slim AS builder
WORKDIR /build
COPY app/requirements.txt .
ENV PIP_DEFAULT_TIMEOUT=60 PIP_RETRIES=10
RUN pip wheel --no-cache-dir --wheel-dir /wheels -r requirements.txt

FROM python:3.12-slim AS runtime
RUN apt-get update && apt-get upgrade -y && rm -rf /var/lib/apt/lists/*
RUN groupadd --gid 10001 taskflow && useradd --uid 10001 --gid 10001 --create-home taskflow
COPY --from=builder /wheels /wheels
RUN pip install --no-index --find-links=/wheels /wheels/*.whl
COPY app/ .
USER taskflow
HEALTHCHECK ... CMD python -c "...urlopen('http://127.0.0.1:8000/health')..."
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "app:create_app()"]
```

Explain in one line each: **multi-stage build** keeps compilers out of the final image; **non-root user** limits damage if the app is exploited; **HEALTHCHECK** lets Docker and Kubernetes know whether the process is usable.

The user is created with a **fixed numeric UID** (`10001`), not an auto-assigned one. Docker is happy with the name `taskflow`, but Kubernetes is not: a Pod that sets `runAsNonRoot: true` refuses to start an image whose user is a name, because it cannot prove the name is not root. It fails with `container has runAsNonRoot and image has non-numeric user (taskflow), cannot verify user is non-root`. A number removes the doubt, which is why `k8s/04-deployment.yaml` also sets `runAsUser: 10001`.

### 3. Build

```bash
docker build -f app/Dockerfile -t taskflow:1.0.0 .
```

Expected ending (BuildKit, the default once `docker-buildx` is installed):

```text
naming to docker.io/library/taskflow:1.0.0
```

If you built with the legacy builder instead, the same last line reads `naming to docker.io/library/taskflow:1.0.0 done`. Either one means the image was created.

Check the size:

```bash
docker image ls taskflow
```

### 4. Run

```bash
docker run -d --name taskflow -p 8000:8000 taskflow:1.0.0
docker ps --filter name=taskflow
```

Expected status starts with `Up ... (health: starting)`, then becomes `(healthy)` after a few seconds.

Test the endpoints:

```bash
curl http://localhost:8000/health
curl http://localhost:8000/ready
curl -X POST http://localhost:8000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Learn Docker"}'
curl http://localhost:8000/api/tasks
```

Expected:

```json
{"status":"ok","version":"1.0.0"}
{"database":"ok","status":"ready"}
{"created_at":"...","done":false,"id":1,"title":"Learn Docker"}
```

### 5. Prove it is not running as root

```bash
docker exec taskflow whoami
docker inspect --format '{{.Config.User}}' taskflow:1.0.0
```

Expected: `taskflow` for the first command and `taskflow` for the second.

### 6. Look at the logs and stop it

```bash
docker logs taskflow
docker stop taskflow
docker rm taskflow
```

<div class="callout warn">
<span class="label">Port 8000 is already in use</span>
Run `docker ps` and stop the container using it, or use `-p 8001:8000` and open `localhost:8001`. Do not change the container port (8000); only the host side changes.
</div>

### Checkpoint 15

- [ ] Image `taskflow:1.0.0` exists.
- [ ] Container becomes `healthy`.
- [ ] `/health`, `/ready` and `POST /api/tasks` work.
- [ ] `whoami` inside the container is `taskflow`, not `root`.

**Practice task:** add a `GET /api/info` endpoint that returns `{"name":"TaskFlow","version":...}` and one pytest test for it. Rebuild the image and prove the endpoint works inside the container.

**Viva:** Why is a multi-stage build better than a single-stage build? Why should the container not run as root?

<div class="callout note">
<span class="label">Pre-lab cut line</span>
If you are preparing before the workshop, stop here. Practical 16 and everything after it happens in class. Optional: <code>trivy image --download-db-only</code> fetches the vulnerability database now, so the Practical 19 scan is immediate.
</div>

## <span class="num">16</span> Tag, push and pull from Docker Hub

<div class="meta"><span>25 minutes</span><span>CO5</span><span>Docker Hub account required</span></div>

**Goal:** publish the image so EC2, Kubernetes or a teammate can pull it without your laptop.

### 1. Sign in and create the repository

1. Open <https://hub.docker.com> and click **Sign in** (or **Sign up** if you have not created the free account yet). On a shared lab computer, sign out when you finish.
2. Click **Create repository**, name it `taskflow`, visibility **Public**. Remember your username exactly.

### 2. Log in and tag

```bash
docker login
# Username: YOUR_DOCKERHUB_USER
# Password: <paste your Personal Access Token; input is hidden>
```

Expected:

```text
Login Succeeded
```

Use a **Personal Access Token** as the password, not your Docker Hub account password (Docker Hub rejects the account password when two-factor authentication is on). To create one while signed in at hub.docker.com:

1. Click your avatar → **Account settings** → **Personal access tokens** → **Generate new token**.
2. Description: `taskflow-lab`; access permissions: **Read & Write**; expiry: 7 or 30 days.
3. Click **Generate**, copy the token, and paste it at the `Password:` prompt. The input is hidden. A token is a secret: never put it in a file, `.env`, `terraform.tfvars`, or the repository.

Docker stores the login in `~/.docker/config.json` on your machine. On a shared computer, run `docker logout` when you finish the lab.

Then tag the image and check:

```bash
docker tag taskflow:1.0.0 YOUR_DOCKERHUB_USER/taskflow:1.0.0
docker image ls | grep taskflow
```

Expected: two tags pointing at the same image ID.

### 3. Push

```bash
docker push YOUR_DOCKERHUB_USER/taskflow:1.0.0
```

Expected ending:

```text
The push refers to repository [docker.io/YOUR_DOCKERHUB_USER/taskflow]
6dfc8f3e86e8: Pushed
0329d15c3e27: Pushed
e3e428093f5e: Pushed
30f3668fa759: Pushed
40748add9f4f: Pushed
1.0.0: digest: sha256:d64a8d89... size: 856
```

One `Pushed` line per layer, not per file. On a normal connection the push takes 30-60 seconds: only the layers Docker Hub has never seen are uploaded. Refresh the Docker Hub page afterwards: you should see the tag `1.0.0` and the compressed size (usually under 120 MB).

### 4. Prove it can be pulled back

Remove the local copy, then pull it again:

```bash
docker rmi YOUR_DOCKERHUB_USER/taskflow:1.0.0
docker pull YOUR_DOCKERHUB_USER/taskflow:1.0.0
docker run -d --name taskflow-hub -p 8000:8000 YOUR_DOCKERHUB_USER/taskflow:1.0.0
curl http://localhost:8000/health
docker rm -f taskflow-hub
```

<div class="callout note">
<span class="label">Rate limits</span>
Docker Hub free accounts have pull limits. If you see `toomanyrequests`, wait a few minutes or use the image you built locally for the rest of the lab.
</div>

### Checkpoint 16

- [ ] Docker Hub shows `YOUR_USER/taskflow:1.0.0`.
- [ ] `docker pull` works after deleting the local tag.
- [ ] You can explain the difference between an image and a container.

**Practice task:** add a `latest` tag **and** a version tag, push both, then explain why production deployments should use the version tag instead of `latest`.

**Viva:** What is a registry? Why is `latest` a risky tag in production?

## <span class="num">17</span> Docker Compose: web + PostgreSQL (milestone)

<div class="meta"><span>35 minutes</span><span>CO5</span><span>Milestone: runnable project</span></div>

**Goal:** run the complete mini-project — web application plus a real PostgreSQL database — with one command, and prove the data survives a container restart.

**New idea — Compose:** a YAML file describes multiple containers, their network, volumes and startup order. `docker compose up` creates all of them together.

### 1. Read the Compose file

```bash
cd ~/taskflow-devops
cat compose.yaml
```

Identify:

| Service | Image | Port | Why |
|---|---|---|---|
| `web` | built from `app/Dockerfile` | 8000 | The Flask app |
| `db` | `postgres:16-alpine` | internal 5432 | Stores tasks |
| `adminer` (optional profile) | `adminer:4` | 8080 | Database UI |

Also find `depends_on: condition: service_healthy`, the named volume `taskflow-db`, and the healthchecks.

### 2. Create your local `.env`

```bash
cp .env.example .env
```

The defaults are fine for a local lab. **Never commit `.env`** — it is already in `.gitignore`.

### 3. Start the stack

```bash
docker compose up -d --build
docker compose ps
```

Expected:

```text
NAME             STATUS
taskflow-db-1    Up ... (healthy)
taskflow-web-1   Up ... (healthy)
```

### 4. Run the end-to-end smoke test

```bash
./scripts/smoke-test.sh http://localhost:8000
```

Expected:

```text
PASS  GET /health ...
PASS  GET /ready ...
PASS  POST /api/tasks ...
PASS  GET /api/tasks contains the new task
PASS  GET /metrics exposes counters
All checks passed
```

### 5. Prove PostgreSQL is really storing the data

```bash
docker compose exec db psql -U taskflow -d taskflow -c "SELECT id, title, done FROM tasks;"
```

Expected: the `smoke test task` row.

Now restart the web container and check again:

```bash
docker compose restart web
sleep 5
curl -s http://localhost:8000/api/tasks
```

The task is still there. That is the milestone: **the app is stateless; the database owns the data.**

### 6. Optional: open Adminer

```bash
docker compose --profile tools up -d adminer
```

Open <http://localhost:8080>. System: `PostgreSQL`, Server: `db`, Username: `taskflow`, Password: `taskflow_dev_password`, Database: `taskflow`. You should see the `tasks` table.

### 7. Stop (keep data) or wipe

```bash
docker compose down          # stop, keep the named volume
docker compose down -v       # stop and DELETE the database
```

<div class="callout tip">
<span class="label">This is your runnable mini-project</span>
Take a screenshot of the TaskFlow page with at least one task, plus `docker compose ps` showing both containers healthy. This is the main outcome of Session 1.
</div>

### Checkpoint 17

- [ ] `docker compose ps` shows `db` and `web` healthy.
- [ ] Smoke test passes all five checks.
- [ ] `psql` shows the task created through the API.
- [ ] Restarting `web` does not lose data.
- [ ] You can explain the named volume and `depends_on: service_healthy`.

**Practice task:** add an Adminer service under the `tools` profile (if it is not already in your file) and explain why it is not started by default. Then add a `restart: unless-stopped` policy to `web` and prove it comes back after `docker stop`.

**Viva:** Why does the web container not store data itself? What would happen if you used `docker compose down -v` in production?

# Session 2 — Automate, secure and deploy

## <span class="num">18</span> GitHub Actions: first pipeline, break it, fix it

<div class="meta"><span>50 minutes</span><span>CO5</span><span>GitHub account required</span></div>

**Goal:** push the project to GitHub, watch CI run lint + tests + Docker build, break a test on purpose, see the red X, then fix it and get green.

**New idea — CI:** every push triggers a fresh machine that installs dependencies, runs tests and builds the image. If it passes there, you have evidence the code works outside your laptop.

### 1. Sign in and create the GitHub repository

1. Open <https://github.com/login> and sign in with your own GitHub account (or create a free account first). On a shared lab computer, sign out when you finish.
2. Open <https://github.com/new>. The **Owner** shown must be your own username — never `madhavkacha`.
3. Repository name: `taskflow-devops` (spelling and hyphen exactly as shown). Visibility: Public or Private.
4. Do **not** initialise with a README, `.gitignore` or licence (the project already has them).
5. Click **Create repository**. The page now shows the empty repository; its browser address is `https://github.com/<your-username>/taskflow-devops`. Keep that tab open — you need the username from the address in the next step.

### 2. Log in with Git and push your local repo

The project is already a Git repository with one commit. You cloned it, so `origin` still points at the lecturer's public repository (`madhavkacha/taskflow-devops`), which is read-only for you. Point `origin` at **your** new repository with `set-url` (not `add`), and set your Git identity once on this machine so `git commit` knows who you are.

**Before running the commands, replace `YOUR_GITHUB_USER` with your real GitHub username** — the name in the address bar of your new repository (`https://github.com/<your-username>/taskflow-devops`), not your display name or email. For example, if the address is `https://github.com/priya-dev/taskflow-devops`, the URL is `https://github.com/priya-dev/taskflow-devops.git`. `YOUR_GITHUB_USER` is not a real GitHub account: leaving it in the command makes `git push` fail with `remote: Repository not found`.

```bash
cd ~/taskflow-devops

# 1. Your Git identity — your own name and email, not the lecturer's
git config --global user.name "Your Name"
git config --global user.email "you@example.com"

# 2. Point origin at YOUR repository. Replace YOUR_GITHUB_USER with your real username!
git remote set-url origin https://github.com/YOUR_GITHUB_USER/taskflow-devops.git
git remote -v

# 3. Guard: prints "remote looks ready" only when the placeholder and madhavkacha are gone
git remote get-url origin | grep -qE 'YOUR_GITHUB_USER|madhavkacha' \
  && echo 'STOP: replace YOUR_GITHUB_USER with your GitHub username' \
  || echo 'remote looks ready — confirm the username is yours'

# 4. Push
git branch -M main
git push -u origin main
```

Expected output (`<your-username>` stands for your real GitHub username — if the output shows `YOUR_GITHUB_USER`, stop and fix the URL):

```text
origin  https://github.com/<your-username>/taskflow-devops.git (fetch)
origin  https://github.com/<your-username>/taskflow-devops.git (push)
remote looks ready — confirm the username is yours
Enumerating objects: 96, done.
Counting objects: 100% (96/96), done.
Delta compression using up to 8 threads
Compressing objects: 100% (78/78), done.
Writing objects: 100% (96/96), 82.41 KiB | 4.12 MiB/s, done.
To https://github.com/<your-username>/taskflow-devops.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

Replace `Your Name` and `you@example.com` with your own GitHub name and the email on your GitHub account, and `YOUR_GITHUB_USER` with your GitHub username. `git remote -v` must show **your** repository for both `fetch` and `push`; if either line still contains the literal `YOUR_GITHUB_USER` or `madhavkacha`, stop and re-run `set-url` with your own repository URL before pushing. Without the two `git config` lines, the `git commit` commands in steps 4 and 5 stop with `Author identity unknown`; if they show the lecturer's name, your global identity is still the lecturer's and must be replaced with your own.

<div class="callout danger">
<span class="label">git push says remote: Repository not found</span>
<code>remote: Repository not found.</code> followed by <code>fatal: repository 'https://github.com/.../taskflow-devops.git/' not found</code> means GitHub cannot see a repository at the URL in <code>origin</code> for the account Git signed in as. Check in this order:
<ol>
<li><strong>The placeholder was copied literally.</strong> Run <code>git remote -v</code>. If it shows <code>YOUR_GITHUB_USER</code>, replace it with your real username and re-run <code>git remote set-url origin https://github.com/&lt;your-username&gt;/taskflow-devops.git</code> (no angle brackets). This is the most common cause.</li>
<li><strong>The repository was not created, is under another account, or has a different name.</strong> Open <code>https://github.com/&lt;your-username&gt;/taskflow-devops</code> in the browser while signed in as yourself. The empty repository page must load. If you get a 404, go to <code>github.com/new</code> and create it with <strong>Owner</strong> = your username and <strong>Repository name</strong> <code>taskflow-devops</code> exactly, with no README, <code>.gitignore</code> or licence. If you created a differently named repository, either rename it in Settings or change the URL in <code>origin</code> to match.</li>
<li><strong>Git is signed in as someone else.</strong> For a <strong>Private</strong> repository, GitHub returns <em>Repository not found</em> when the credential belongs to another account (the lecturer or another student on a shared machine). Run <code>printf 'protocol=https\nhost=github.com\n\n' | git credential fill</code> and read <code>username=</code>. If it is not you, clear the saved credential with <code>printf 'protocol=https\nhost=github.com\n\n' | git credential reject</code>, also delete <code>git:https://github.com</code> in Windows Credential Manager or macOS Keychain, then push again and sign in as yourself.</li>
<li><strong>The token has no access.</strong> A classic Personal Access Token needs the <code>repo</code> scope; a fine-grained token must be created under your own account and granted access to this repository. Generate a new classic token with <code>repo</code> if unsure.</li>
<li><strong>Username typo.</strong> Compare with your profile at <code>https://github.com/settings/profile</code>. GitHub usernames are case-insensitive, but the spelling must match exactly.</li>
</ol>
</div>

<div class="callout warn">
<span class="label">git push rejected with (fetch first)</span>
<code>! [rejected] main -&gt; main (fetch first)</code> / <code>Updates were rejected because the remote contains work that you do not have locally</code> means the target repository already has commits your local branch lacks. If the rejected line says <code>To https://github.com/madhavkacha/taskflow-devops.git</code> or the login prompt showed <code>madhavkacha</code>, stop: you are pushing to the lecturer's repository with the wrong account — repoint <code>origin</code> at your own repository first. On <strong>your own</strong> repository, never force-push: with no local commits or edits to keep, run <code>git pull --ff-only origin main</code>, then <code>git push -u origin main</code>; with local commits to keep, run <code>git pull --rebase origin main</code>, resolve any conflict (<code>git status</code>, edit, <code>git add FILE</code>, <code>git rebase --continue</code>), then push again.
</div>

<div class="callout warn">
<span class="label">Never push to madhavkacha/taskflow-devops</span>
<code>madhavkacha/taskflow-devops</code> is the lecturer's public upstream repository. A push there fails — or, on a machine with a stored lecturer credential, runs under the wrong account. Push only after the repository exists under <strong>your</strong> GitHub account, loads in the browser at <code>https://github.com/&lt;your-username&gt;/taskflow-devops</code>, and <code>git remote -v</code> shows your real username — never the literal <code>YOUR_GITHUB_USER</code> and never <code>madhavkacha</code> — for both <code>fetch</code> and <code>push</code>.
</div>

<div class="callout warn">
<span class="label">Commits must be yours too</span>
The two <code>git config --global</code> lines set the author name and email stamped on every commit. On a shared lab machine they may still hold the lecturer's or another student's values: replace both with your own before committing. Check the author of the last commit with <code>git log -1 --format='%an &lt;%ae&gt;'</code>.
</div>

**GitHub login during `git push`:** GitHub no longer accepts your account password. One of these two login paths appears:

- **Browser window (Git Credential Manager, usual on Windows and macOS):** the first push opens a window titled *Select an account* or a browser sign-in page. Pick **your own** account and click Continue. If your username is not listed, choose **Add a new account**. No token is needed on this path. If the window lists the lecturer's account (or another student's), do not select it: on a shared computer the credential may have been saved by an earlier user. Add your own account instead; if Git signs in as someone else without asking, remove the saved `git:https://github.com` credential first (Windows Credential Manager, macOS Keychain, or `printf 'protocol=https\nhost=github.com\n\n' | git credential reject`) and push again.
- **Terminal prompts `Username for 'https://github.com':` and `Password for 'https://YOUR_GITHUB_USER@github.com':`** (common on minimal Ubuntu): type your GitHub username, then paste a **Personal Access Token** as the password:
  1. GitHub → avatar → **Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token**.
  2. Note: `taskflow-lab`, expiry 7 days, scope: **repo**.
  3. Click **Generate new token**, copy it, and paste it at the `Password:` prompt (input is hidden). The push then runs.
  4. **Never put the token in a file or in the repo.** Git Credential Manager stores it in your OS keychain or Windows Credential Manager; on a shared computer, remove it afterwards.

<div class="callout warn">
<span class="label">Never choose x-access-token</span>
If a GitHub window titled <em>Select an account</em> opens, pick <strong>your own</strong> account or <strong>Add a new account</strong>. Never choose an entry called `x-access-token` or the lecturer's account: that is a credential someone else stored on the machine, not your login. On a shared computer, tell your lecturer so the stored token can be removed, and remove any saved <code>git:https://github.com</code> credential before pushing again.
</div>

### 3. Watch the pipeline

Open your repository → **Actions** tab → click the latest **CI** run.

The workflow has two jobs:

```text
lint-and-test (Python 3.11)   ✓
lint-and-test (Python 3.12)   ✓
docker-build                  ✓
```

Read the log of the `docker-build` job. Find the line where it curls `/health` and posts a task. That is a real container being tested, not a mock.

### 4. Break the build on purpose

Open `app/tests/test_app.py` and change one assertion:

```python
assert response.get_json() == {"status": "ok", "version": "test"}
```

to:

```python
assert response.get_json() == {"status": "ok", "version": "BROKEN"}
```

Commit and push:

```bash
git add app/tests/test_app.py
git commit -m "test: deliberately break the health assertion"
git push
```

Open Actions. After about a minute, the `lint-and-test` job turns **red**. Read the failure: pytest shows the expected and actual dictionaries. This is exactly how a real team catches a regression.

### 5. Fix it

Restore the original line, commit and push:

```bash
git add app/tests/test_app.py
git commit -m "test: restore the health assertion"
git push
```

The next run is green. Take a screenshot of the **red** run and the **green** run.

<div class="callout note">
<span class="label">The workflow is already written</span>
Open `.github/workflows/ci.yml`. You do not need to write it from scratch in the live session. Read the triggers (`on:`), the matrix, the cache, and the Docker build. Practical 18 asks you to understand and modify it, not to memorise YAML.
</div>

### Checkpoint 18

- [ ] Repository exists and contains `.github/workflows/ci.yml`.
- [ ] A green CI run with both Python versions and the Docker build.
- [ ] A red run caused by your deliberate test change.
- [ ] A final green run after the fix.
- [ ] You can explain what a runner, job, step and trigger are.

**Practice task:** add a step that uploads the pytest output as an artifact, and add `pip` caching if it is missing. Push and download the artifact from the Actions run.

**Viva:** What is the difference between continuous integration, continuous delivery and continuous deployment? Why do we run tests in CI if they already pass locally?

## <span class="num">19</span> DevSecOps: Trivy image scan + Gitleaks secret scan

<div class="meta"><span>30 minutes</span><span>CO6</span><span>Local + GitHub Actions</span></div>

**Goal:** find vulnerabilities in the image, find a leaked secret in a scratch file, fix both, and read the security workflow that runs on every push.

**New idea — shift left:** security checks run early, automatically, on every change — not in a yearly audit.

### 1. Scan the image with Trivy

```bash
cd ~/taskflow-devops
trivy image --severity HIGH,CRITICAL --ignore-unfixed taskflow:1.0.0
```

If Trivy is not installed, use Docker:

```bash
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
  -v trivy-cache:/root/.cache/trivy aquasec/trivy:latest \
  image --severity HIGH,CRITICAL --ignore-unfixed taskflow:1.0.0
```

Expected result: a **Report Summary** table with `0` in every row and no CVE table below it.

```text
2026-12-14T18:40:49+05:30  INFO  Detected OS  family="debian" version="13.8"
2026-12-14T18:40:49+05:30  INFO  [debian] Detecting vulnerabilities...  os_version="13" pkg_num=87

Report Summary

┌──────────────────────────────────────────────────┬────────────┬─────────────────┐
│                      Target                      │    Type    │ Vulnerabilities │
├──────────────────────────────────────────────────┼────────────┼─────────────────┤
│ taskflow:1.0.0 (debian 13.8)                     │   debian   │        0        │
├──────────────────────────────────────────────────┼────────────┼─────────────────┤
│ ...flask-3.1.2.dist-info/METADATA                │ python-pkg │        0        │
│ ...gunicorn-23.0.0.dist-info/METADATA            │ python-pkg │        0        │
└──────────────────────────────────────────────────┴────────────┴─────────────────┘
```

The first run also downloads about 150 MB of vulnerability database, so it takes a minute. When vulnerabilities *are* found, each row underneath is a CVE in a package inside the image. The project Dockerfile already runs `apt-get upgrade -y`, so the expected result is **no HIGH/CRITICAL findings**. If you see findings, check whether a fixed version exists; rebuild after `docker pull python:3.12-slim`.

Record in your journal:

| Column | Meaning |
|---|---|
| Library | The OS or Python package |
| CVE | The public vulnerability ID |
| Severity | HIGH or CRITICAL |
| Installed / Fixed | Your version vs the patched version |

### 2. Find a leaked secret with Gitleaks

Create a scratch folder **outside the repo** and plant a fake key. The key is fake, but it is high-entropy so the scanner treats it like a real one:

```bash
mkdir -p /tmp/leak-demo && cd /tmp/leak-demo
cat > app.env <<'EOF'
AWS_ACCESS_KEY_ID = 'AKIAZ7Q2W5X8B3N6M4P1R'
AWS_SECRET_ACCESS_KEY = 'kR8vN2xQ5wT9yL3mB7cF1jH6pD4sG0aE2uI5oK8'
EOF

gitleaks detect --source . --no-git -v
```

If Gitleaks is not installed:

```bash
docker run --rm -v "$PWD:/scan" zricethezav/gitleaks:latest \
  detect --source /scan --no-git -v
```

Expected: `leaks found: 1`, rule `generic-api-key`, file `app.env`, and a `Fingerprint: app.env:generic-api-key:2` line. It flags the *secret* value on line 2, not the key ID. **Exit code 1 is correct** — the scanner found something.

Delete the file and scan the real repository:

```bash
cd /tmp && rm -rf leak-demo
cd ~/taskflow-devops
gitleaks detect --source . --no-git -v
```

Expected: `no leaks found`.

<div class="callout warn">
<span class="label">If you ever find a real secret</span>
Deleting the file is not enough — it stays in Git history. Revoke the key immediately, then rewrite history or rotate the credential. The lab uses fake values only.
</div>

### 3. Read the security workflow

```bash
cat .github/workflows/security.yml
```

It has three jobs: `secret-scan` (Gitleaks), `filesystem-scan` (Trivy) and `image-scan` (Trivy). Open the **Actions → DevSecOps** run on GitHub and read the tables. The workflow starts with `exit-code: "0"` so students see the report without a red build. In production you would set `exit-code: "1"` for CRITICAL findings.

### Checkpoint 19

- [ ] Trivy report recorded (library, CVE, severity).
- [ ] Gitleaks found the fake secret and you can name the rule.
- [ ] Gitleaks finds nothing in the real repo.
- [ ] You can explain why deleting a leaked file is not enough.

**Practice task:** change the Trivy step to fail the build on CRITICAL findings (`exit-code: "1"`), and add a Gitleaks pre-commit hook so the scan runs before every commit. Test the hook with the fake key, then remove it.

**Viva:** What is the difference between a vulnerability scan and a secret scan? Why is `--ignore-unfixed` useful in a student project, and when would you not use it?

## <span class="num">20</span> Kubernetes on minikube

<div class="meta"><span>60 minutes</span><span>CO5</span><span>Docker + minikube</span><span>4 GB RAM</span></div>

**Goal:** run TaskFlow with a Pod, a Deployment (2 replicas), a Service, a ConfigMap, a Secret and a PostgreSQL database, then inspect each object with `kubectl`.

**New idea — Kubernetes:** you declare the desired state (`replicas: 2`), and the cluster continuously works to make reality match. A Deployment replaces dead Pods; a Service gives them a stable address.

### 1. Start the cluster

```bash
minikube start --driver=docker --cpus=2 --memory=3500
kubectl get nodes
```

Expected: one node named `minikube` with status `Ready`, and a last line like `Done! kubectl is now configured to use "minikube" cluster`. The first start downloads a 500 MB base image and the Kubernetes images, so it takes 3-10 minutes.

<div class="callout note">
<span class="label">On a laptop with exactly 4 GB of RAM</span>
minikube prints <code>The requested memory allocation of 3500MiB does not leave room for system overhead (total system memory: 3916MiB)</code>. It is a warning, not a failure: the cluster still comes up and all the pods below run. If you want it quiet, start with <code>--memory=3000</code> instead.
</div>

### 2. Load the local image

minikube has its own image store. Load the image you built in Practical 15:

```bash
minikube image load taskflow:1.0.0
minikube image ls | grep taskflow
```

If the image was deleted, rebuild it first: `docker build -f app/Dockerfile -t taskflow:1.0.0 .`

<div class="callout note">
<span class="label">Which image name does Kubernetes use?</span>
<code>k8s/kustomization.yaml</code> rewrites the Deployment image. Its default is
<code>taskflow:1.0.0</code>, exactly the name you just loaded. If you change
<code>newName</code> to <code>YOUR_DOCKERHUB_USER/taskflow</code> to pull from Docker Hub,
load or pull that name instead, or the Pods stop at <code>ErrImagePull</code>.
</div>

### 3. Apply the manifests

```bash
cd ~/taskflow-devops
kubectl apply -k k8s/
```

Expected:

```text
namespace/taskflow created
configmap/taskflow-config created
secret/taskflow-secret created
persistentvolumeclaim/taskflow-db-data created
deployment.apps/taskflow-db created
service/taskflow-db created
deployment.apps/taskflow-web created
service/taskflow-web created
pod/taskflow-pod created
```

### 4. Inspect each object

```bash
kubectl get all -n taskflow
kubectl get configmap,secret -n taskflow
kubectl get pods -n taskflow -o wide
```

Wait for the web pods and the database:

```bash
kubectl rollout status deployment/taskflow-web -n taskflow --timeout=180s
kubectl wait --for=condition=ready pod -l app.kubernetes.io/name=taskflow-db -n taskflow --timeout=180s
```

Expected: `deployment "taskflow-web" successfully rolled out`, then `pod/... condition met`.

### 5. Look inside the objects

```bash
kubectl describe deployment taskflow-web -n taskflow
kubectl describe pod taskflow-pod -n taskflow
kubectl logs -n taskflow deployment/taskflow-web --tail=20
```

Find in the output:

| Object | What to point at |
|---|---|
| Deployment | `Replicas: 2 desired | 2 updated | 2 total | 2 available` |
| ConfigMap | `DB_HOST=taskflow-db`, `APP_VERSION=1.0.0` |
| Secret | `DB_PASSWORD`, `SECRET_KEY` (values hidden) |
| Service | `Type: NodePort`, `Port: 80/TCP`, `NodePort: 30080` |
| Pod | labels, image, readiness probe |

### 6. Open TaskFlow

```bash
kubectl port-forward -n taskflow svc/taskflow-web 8081:80
```

Leave that terminal running. Open <http://localhost:8081> in your browser. Add a task.

In a second terminal, prove the data is in PostgreSQL:

```bash
kubectl exec -n taskflow deploy/taskflow-db -- \
  psql -U taskflow -d taskflow -c "SELECT id, title FROM tasks;"
```

### 7. Prove self-healing (optional but impressive)

```bash
kubectl delete pod -n taskflow -l app.kubernetes.io/name=taskflow
kubectl get pods -n taskflow -w
```

The Deployment creates new Pods automatically. Press `Ctrl+C` to stop watching.

### 8. Clean up

```bash
kubectl delete -k k8s/
minikube stop
```

If you need the RAM back: `minikube delete`.

<div class="callout warn">
<span class="label">Pods are not starting?</span>
Run `kubectl describe pod -n taskflow &lt;pod-name&gt;` and read the **Events** at the bottom. The usual causes are the image not loaded (`ErrImagePull`), not enough memory (`Pending`), or PostgreSQL not ready yet (CrashLoopBackOff).
</div>

### Checkpoint 20

- [ ] `kubectl get nodes` shows `Ready`.
- [ ] 2 web replicas and 1 database pod are Running.
- [ ] ConfigMap and Secret exist and are used by the pods.
- [ ] The NodePort Service is reachable through `port-forward`.
- [ ] Deleting a web Pod creates a replacement.
- [ ] You can explain Pod vs Deployment vs Service.

**Practice task:** add CPU/memory requests and limits to the web container (if missing), add a HorizontalPodAutoscaler with `minReplicas: 2`, `maxReplicas: 5`, target CPU 70%, and validate it with `kubectl apply --dry-run=client -f`. Explain why HPA needs metrics-server.

**Viva:** What is the difference between a Pod and a Deployment? Why does the Service exist if the Pods have IP addresses?

## <span class="num">21</span> Deploy the container on AWS EC2 (and delete it)

<div class="meta"><span>50 minutes</span><span>CO5</span><span>AWS cost: cents</span><span>Destroy afterwards</span></div>

**Goal:** run your Docker Hub image on a real EC2 instance and open TaskFlow from the public IP, then destroy everything. You will do it the automated way (Terraform + cloud-init), which is how real teams deploy, and optionally repeat it by hand to see what the automation replaces.

<div class="callout danger">
<span class="label">This practical creates a billable resource</span>
Use **t3.micro**, the Terraform security group, and **destroy** at the end. Do not create a NAT Gateway. Take a screenshot of the browser before you delete the instance. A t3.micro costs about one cent for this exercise; a forgotten instance costs money every hour.
</div>

## Track A — automated (recommended, this is the tested path)

### 1. Confirm your account and region

```bash
aws sts get-caller-identity
aws configure get region
```

You should see your IAM user (not root) and `us-east-1` (or whichever region you use). If `get region` is empty, run `aws configure` and set it.

### 2. Point Terraform at your image

You pushed `YOUR_DOCKERHUB_USER/taskflow:1.0.0` in Practical 16. Open `terraform/terraform.tfvars` and change three lines:

```hcl
enable_ec2 = true
app_image  = "YOUR_DOCKERHUB_USER/taskflow:1.0.0"   # the image from Practical 16
key_name   = ""                                      # empty = no SSH; the URL still works
```

Leave `ami_id = ""`. Terraform looks up the latest Ubuntu 22.04 LTS AMI for your region automatically through Canonical's public SSM parameter, so you do not need to hunt for an AMI ID.

<div class="callout note">
<span class="label">Why key_name can stay empty</span>
cloud-init installs Docker and starts the container without any login. You only need a key pair if you want to SSH in and look around. Track B shows that. If you later set <code>enable_ssm = true</code>, Terraform also creates an IAM role for a shell without SSH — but that needs IAM write permissions, so keep it <code>false</code> for now.
</div>

### 3. Apply

```bash
cd ~/taskflow-devops/terraform
terraform plan        # expect: Plan: 7 to add
terraform apply
```

Type `yes`. Expected ending (values will differ):

```text
Apply complete! Resources: 7 added, 0 changed, 0 destroyed.

Outputs:

app_health_url     = "http://13.232.145.189/health"
app_url            = "http://13.232.145.189"
bucket_arn         = "arn:aws:s3:::taskflow-dev-artifacts-xxxxxxxx"
bucket_name        = "taskflow-dev-artifacts-xxxxxxxx"
instance_public_ip = "13.232.145.189"
security_group_id  = "sg-0123456789abcdef0"
ssh_command        = null
```

`terraform apply` returns as soon as AWS creates the instance. The app is **not ready yet**: cloud-init still has to install Docker, pull your image and start the container. That takes 2–4 minutes on a fresh t3.micro.

<div class="callout warn">
<span class="label">Do not refresh the browser for five minutes</span>
An empty page or a timeout right after <code>apply</code> is normal. Use the wait script in the next step. If you open the URL too early you will think the deployment failed when it is still installing.
</div>

### 4. Wait for the app

```bash
cd ~/taskflow-devops
./scripts/wait-for-app.sh "$(cd terraform && terraform output -raw app_url)" 600
```

Expected:

```text
Waiting up to 600s for http://13.232.145.189/health
.....
PASS: http://13.232.145.189 is live
{"status":"ok","version":"1.0.0"}
```

Each dot is a 5-second poll. On a fast connection the instance answers after about **five** dots (30 seconds); on a slow one it can take twenty. If the script gives up at 600 seconds, `ssh` in (optional steps) and read `sudo tail -50 /var/log/cloud-init-output.log` - cloud-init is where the image pull and container start are logged.

### 5. Open it and prove it works

Open the `app_url` in your browser. You should see the TaskFlow page, add a task, and see it in the list.

From your laptop, also prove the API:

```bash
URL=$(cd terraform && terraform output -raw app_url)
curl -s "$URL/health"
curl -s "$URL/ready"
curl -s -X POST "$URL/api/tasks" \
  -H "Content-Type: application/json" \
  -d '{"title":"Deployed on EC2"}'
curl -s "$URL/api/tasks"
```

Take a screenshot showing the URL bar (`http://…`) and the task. That is your Practical 21 evidence.

If you created a key pair with a unique name (for example `taskflow-key-7f3a2c`) and set `key_name` in `terraform.tfvars`, you can look inside. Replace the `.pem` name with the file you downloaded:

```bash
ssh -i ~/.ssh/taskflow-key-7f3a2c.pem ubuntu@$(cd terraform && terraform output -raw instance_public_ip)
sudo docker ps
sudo docker exec taskflow whoami        # taskflow, not root
sudo docker logs taskflow --tail 20
```

### 6. Destroy — now, not later

```bash
cd ~/taskflow-devops/terraform
terraform destroy
```

Type `yes`. Expected: `Destroy complete! Resources: 7 destroyed.`

Then remove the key pair if you created one: **EC2 → Key Pairs → the key pair you created (for example `taskflow-key-7f3a2c`) → Delete**.

Verify nothing is left:

```bash
aws ec2 describe-instances \
  --filters "Name=instance-state-name,Values=running,pending,stopped" \
  --query "Reservations[].Instances[].InstanceId" --output text

aws s3 ls | grep taskflow || echo "No taskflow bucket"
```

Both should be empty.

## Track B — by hand (optional, 20 minutes)

Do this only after Track A works, or if your lecturer asks. It shows what cloud-init did for you.

### 1. Create the security group

```bash
cd ~/taskflow-devops/terraform
# set enable_ec2 = false in terraform.tfvars first
terraform apply
terraform output security_group_id

# print the group's real name for the console step below
aws ec2 describe-security-groups \
  --group-ids "$(terraform output -raw security_group_id)" \
  --query "SecurityGroups[0].GroupName" --output text
```

The last command prints a name like `taskflow-dev-sg-7f3a2c9b`. That is the group to choose in step 3 — your suffix differs from every other student's.

### 2. Create a key pair

Key pair names must be unique inside one AWS account, so do **not** use the shared example name `taskflow-key` in a class account. Generate a name with a random suffix:

```bash
KEY_NAME="taskflow-key-$(openssl rand -hex 3)"
echo "$KEY_NAME"
```

AWS Console → **EC2 → Key Pairs → Create key pair**: use the name printed by `echo` (for example `taskflow-key-7f3a2c`), type RSA, format `.pem`. Then, in the same terminal:

```bash
mkdir -p ~/.ssh
mv ~/Downloads/"$KEY_NAME.pem" ~/.ssh/"$KEY_NAME.pem"
chmod 400 ~/.ssh/"$KEY_NAME.pem"
```

Keep this terminal open: the next commands use `$KEY_NAME`. If you close it, set `KEY_NAME` again to the name you chose before continuing.

### 3. Launch the instance

AWS Console → **EC2 → Instances → Launch instance**:

| Setting | Value |
|---|---|
| Name | `taskflow-app` |
| AMI | Ubuntu Server 22.04 LTS (64-bit x86) |
| Instance type | `t3.micro` |
| Key pair | `$KEY_NAME` (the name you created, starting `taskflow-key-`) |
| Network settings | Existing security group `taskflow-dev-sg-<your suffix>` (printed in step 1) |
| Storage | 8 GiB gp3 |
| Public IP | Enabled (default) |

Wait for **Running** and **Status check = 2/2 passed**, then copy the public IPv4 address.

### 4. SSH in and run the container

```bash
ssh -i ~/.ssh/"$KEY_NAME.pem" ubuntu@YOUR_PUBLIC_IP
```

On the instance:

```bash
sudo apt-get update -y
sudo apt-get install -y docker.io
sudo systemctl enable --now docker
sudo usermod -aG docker ubuntu
exit
```

Log in again, then:

```bash
docker pull YOUR_DOCKERHUB_USER/taskflow:1.0.0
docker run -d --name taskflow --restart unless-stopped -p 80:8000 \
  -e APP_VERSION=1.0.0 \
  -e DATABASE_URL=sqlite:////data/taskflow.db \
  -v taskflow-data:/data \
  YOUR_DOCKERHUB_USER/taskflow:1.0.0
curl http://localhost/health
```

The repository also has `scripts/deploy-to-ec2.sh`, which performs exactly these steps from your laptop:

```bash
./scripts/deploy-to-ec2.sh YOUR_PUBLIC_IP ~/.ssh/"$KEY_NAME.pem" YOUR_DOCKERHUB_USER/taskflow:1.0.0
```

Read a script before you run it — never execute code you do not understand.

### 5. Clean up

Terminate the instance in the console (**Instance state → Terminate**, not Stop), delete the key pair you created (`$KEY_NAME`) in **EC2 → Key Pairs**, then run `terraform destroy`.

<div class="callout warn">
<span class="label">URL times out even though the instance is 2/2 healthy?</span>
Work through these in order:
<ol>
<li><code>docker ps</code> on the instance — is the container Up? If not, <code>sudo tail -50 /var/log/cloud-init-output.log</code>.</li>
<li>Security group allows port <strong>80</strong> from <code>0.0.0.0/0</code>.</li>
<li>In the VPC console, the subnet's route table must send <code>0.0.0.0/0</code> to an internet gateway in state <strong>active</strong>. If it says <code>blackhole</code>, the instance has no internet: use a region whose default VPC is healthy, or create a VPC with a public subnet.</li>
<li>Docker Hub rate limit — <code>docker logs taskflow</code> shows a pull error. Wait and retry, or use a different registry.</li>
</ol>
</div>

## Checkpoint 21

- [ ] `terraform apply` created **7** resources and printed `app_url`.
- [ ] `wait-for-app.sh` printed **PASS** with `{"status":"ok"}`.
- [ ] TaskFlow opened from the public URL and you added a task (screenshot).
- [ ] `docker exec taskflow whoami` returns `taskflow` (if you used SSH).
- [ ] `terraform destroy` removed **7** resources.
- [ ] The key pair is deleted and no instance or bucket remains.

**Practice task:** deploy once without a key pair (Track A) and once with `key_name` set (SSH in, restart the container with `sudo docker restart taskflow`, and confirm the task is still there). Explain which approach you would use in production and why.

**Viva:** Why is the container's data on a Docker volume on EC2 instead of inside the container? What is the difference between stopping and terminating an EC2 instance? What would you change to run this reliably for real users (load balancer, HTTPS, managed database, autoscaling)?

# Finish line

## Final demo checklist (what you show in the last 20 minutes)

| # | Evidence | Where |
|---|---|---|
| 1 | TaskFlow page with a task, running locally | `http://localhost:8000` |
| 2 | `docker compose ps` shows db + web healthy | Terminal |
| 3 | GitHub Actions CI green (and one red run from the break/fix) | GitHub → Actions |
| 4 | DevSecOps workflow results (Trivy + Gitleaks) | GitHub → Actions |
| 5 | Trivy scan output with severity counts | Terminal/journal |
| 6 | Gitleaks finding for the fake key + clean repo scan | Terminal/journal |
| 7 | `kubectl get all -n taskflow` with 2 web replicas | Terminal |
| 8 | TaskFlow opened from the EC2 public IP | Browser screenshot |
| 9 | AWS cleanup proof (no running instances, no bucket) | Terminal/console |
| 10 | One-paragraph reflection: what broke, how you fixed it | Submission |

## What to submit

1. **GitHub repository URL** with at least 4 meaningful commits (init, Docker, CI, security/K8s).
2. **PDF or document** containing:
   - Screenshots from the table above (label each one).
   - `terraform plan` and `terraform destroy` output.
   - Ansible `PLAY RECAP` showing `changed=4` then `changed=0`.
   - Trivy and Gitleaks outputs.
   - Answers to the viva questions for each practical (2–3 sentences each).
3. **Reflection (300–400 words):** Which practical was hardest? What error did you hit? How did you diagnose it? What would you change in the pipeline for a real production app?

## Troubleshooting: the errors everyone hits

| Symptom | Likely cause | Fix |
|---|---|---|
| `docker: command not found` | Docker is not installed, or not on PATH | Run `./scripts/setup.sh`. With Docker Desktop on Windows, also enable Settings → Resources → WSL Integration → Ubuntu |
| `Cannot connect to the Docker daemon` | The Docker daemon is not running | Ubuntu/WSL2: `sudo service docker start`. Docker Desktop: start it and wait for the whale. Colima: `colima start` |
| `port is already allocated` on 8000 | Another container or app uses 8000 | `docker ps`, `docker stop <name>`, or use `-p 8001:8000` |
| `permission denied while trying to connect to /var/run/docker.sock` | User not in the `docker` group (Ubuntu/WSL2/EC2) | `sudo usermod -aG docker $USER`, then close the terminal and open a new one |
| `terraform: command not found` | HashiCorp repo step failed | Re-run the Terraform install block; check `lsb_release -cs` |
| `No valid credential sources found` / `no EC2 IMDS role found` | AWS CLI not configured, so Terraform looked for an instance role | `aws configure` with the IAM user's keys; `aws sts get-caller-identity` |
| `CreateContainerConfigError` on the taskflow pods | `runAsNonRoot` with a named image user | Already fixed in this repo (numeric UID `10001`); if you edited the Dockerfile, keep the numeric IDs |
| `BucketAlreadyExists` | Bucket name is globally unique and another account already owns that exact name | Do not change `project_name`: pull the latest code and re-run `terraform apply` so a new random suffix is generated. If it repeats, choose a different `project_name` in `terraform.tfvars` |
| `InvalidGroup.Duplicate` / `EntityAlreadyExists` | A fixed security-group or IAM name already exists in the account (older checkout or a leftover from a previous run) | `terraform destroy`, remove the leftover group/role in the console, `git pull`, then apply again. Current code appends `random_id.bucket_suffix.hex` to every unique name |
| `InvalidKeyPair.Duplicate` | You typed the shared example name `taskflow-key` | Create the key pair with a unique name such as `taskflow-key-7f3a2c` (Track B shows the command) |
| `InvalidGroup.NotFound` / `NoSuchBucket` after a successful apply | CLI region differs from `aws_region` | `aws configure get region` must match `aws_region` in `terraform.tfvars`, or add `--region us-east-1` to the command |
| `docker build` prints `DEPRECATED: The legacy builder` | No BuildKit plugin on Ubuntu's `docker.io` | `sudo apt install -y docker-buildx` (setup.sh does it) |
| `ReadTimeoutError` / `pip` fails during `docker build` | Slow link, pip gives up after 15 s | The Dockerfile sets `PIP_DEFAULT_TIMEOUT=60 PIP_RETRIES=10`; rebuild |
| `terraform destroy` fails on bucket | Bucket is not empty | Empty the bucket or add `force_destroy = true` |
| Ansible asks for a password repeatedly | `--ask-become-pass` not supplied | Add `-K` or `--ask-become-pass` |
| Ansible: `requires the locale encoding to be UTF-8` | A bare SSH session has no locale | `export LANG=C.UTF-8 LC_ALL=C.UTF-8`, then run the playbook again |
| Ansible: `bind() to 0.0.0.0:80 failed (98: Address already in use)` | Apache or another web server owns port 80 | `sudo ss -ltnp 'sport = :80'` to see the owner; on a fresh Lubuntu that is usually `apache2`. `sudo systemctl disable --now apache2`, then rerun the playbook |
| Ansible `changed=1` on the second run | A task is not idempotent (e.g. `shell`) | Use a module (`copy`, `template`, `service`) or add `changed_when`/`creates` |
| `minikube start` fails with memory | Docker has too little RAM | Docker Desktop → Settings → Resources → 4 GB. Colima: `colima stop && colima start --memory 6`. Then `minikube delete` and start again |
| Pods `ErrImagePull` / `ImagePullBackOff` | Image not loaded into minikube | `minikube image load taskflow:1.0.0`; set `imagePullPolicy: IfNotPresent` |
| Pods `Pending` | Not enough CPU/memory | `kubectl describe pod`; reduce replicas or free RAM |
| `kubectl apply -f k8s/` complains about Kustomization | The folder uses Kustomize | Use `kubectl apply -k k8s/` |
| `docker login` fails with `unauthorized: incorrect username or password` | Typed your email or Docker Hub account password instead of username + token | Use your Docker Hub **username** and a **Personal Access Token** with **Read & Write** access (Practical 16 shows how) |
| `docker push` fails with `denied: requested access to the resource is denied` | Image tag username/repository does not match your account, or the `taskflow` repository was not created | Create the public `taskflow` repository in Docker Hub, tag `YOUR_DOCKERHUB_USER/taskflow:1.0.0`, and log in with the same username |
| `git push` asks for a password and rejects it | GitHub removed account-password auth | Enter **your own** GitHub username, and paste a Personal Access Token (scope `repo`) as the password |
| `git commit` fails with `Author identity unknown` or `Please tell me who you are` | Git name/email not configured on this machine | `git config --global user.name "Your Name"`, `git config --global user.email "you@example.com"`, then commit again |
| `git push` prints `remote: Repository not found.` and `fatal: repository 'https://github.com/.../taskflow-devops.git/' not found` | `origin` URL does not match a repository GitHub can see for the signed-in account: literal `YOUR_GITHUB_USER` not replaced, repository not created under your account or named differently, private repository plus someone else's saved credential, or a token without access | 1) `git remote -v` — if it shows `YOUR_GITHUB_USER`, replace it with your real username: `git remote set-url origin https://github.com/YOUR_GITHUB_USER/taskflow-devops.git`. 2) Open `https://github.com/<your-username>/taskflow-devops` in the browser; if 404, create the empty repository at github.com/new (Owner = you, name `taskflow-devops` exactly, no README/.gitignore/licence). 3) Clear the saved GitHub credential and sign in as yourself. 4) Use a classic token with `repo` scope. Full checklist: Practical 18 step 2 |
| `git push` prints `! [rejected] main -> main (fetch first)` / `Updates were rejected because the remote contains work that you do not have locally` | The target repository already has commits your local branch lacks (your clone is older than the remote, or you already pushed from another machine). If the rejected URL is `https://github.com/madhavkacha/taskflow-devops.git`, you are also pushing to the lecturer's repository with the wrong account | Never force-push. If the URL contains `madhavkacha`, stop and repoint `origin` at your own repository (Practical 18). On your own repository: no local commits or edits to keep → `git pull --ff-only origin main`, then `git push -u origin main`; local commits to keep → `git pull --rebase origin main`, resolve conflicts (`git add FILE`, `git rebase --continue`), then push |
| `git push` prints `remote: Permission to madhavkacha/taskflow-devops.git denied to <your-username>` | `origin` still points at the lecturer's repository | Run `git remote set-url origin https://github.com/YOUR_GITHUB_USER/taskflow-devops.git` with your own username and check `git remote -v` before pushing (Practical 18) |
| `git push` prints `fatal: Authentication failed for 'https://github.com/...'` | Wrong or expired token, or Git signed in with another account's saved credential | Generate a fresh classic token with `repo` scope under your own account; clear the saved `git:https://github.com` credential (Windows Credential Manager, macOS Keychain, or feed `protocol=https` and `host=github.com` to `git credential reject`) and push again |
| `git remote add origin` fails with `remote origin already exists` | The clone already has `origin` pointing at the lecturer's repo | Use `git remote set-url origin https://github.com/YOUR_GITHUB_USER/taskflow-devops.git` with your own username (Practical 18) |
| `git remote -v` shows literally `YOUR_GITHUB_USER` | The placeholder was copied without being replaced | Run `git remote set-url origin https://github.com/<your-username>/taskflow-devops.git` with your real username (no angle brackets) and check `git remote -v` again (Practical 18) |
| `git remote -v` shows `madhavkacha/taskflow-devops`, or `git push` prints `To https://github.com/madhavkacha/taskflow-devops.git` | `origin` is still the read-only upstream clone, not your repository | Create an empty `taskflow-devops` repository under your own GitHub account, then run `git remote set-url origin https://github.com/YOUR_GITHUB_USER/taskflow-devops.git` with your username; `git remote -v` must show your username on both lines before pushing (Practical 18) |
| Git push signs in as the lecturer or offers someone else's saved account | A stored GitHub credential from a previous user on a shared machine | Choose **Add a new account** / sign in with your own account; remove the saved `git:https://github.com` credential (Windows Credential Manager, macOS Keychain, or feed `protocol=https` and `host=github.com` to `git credential reject` on standard input); never choose `x-access-token` |
| Your commits show the lecturer's name or email | Global Git identity was left set to the lecturer's values | `git config --global user.name "Your Name"` and `git config --global user.email "you@example.com"`; to re-author the last commit before pushing: `git commit --amend --reset-author --no-edit` |
| A window titled `Select an account` opens, with `x-access-token` in the list | Git Credential Manager found a stored credential | Pick your own account or **Add a new account**; never pick `x-access-token`; on a shared machine ask the lecturer to clear it |
| GitHub Actions fails on `pip install` | Requirements changed or network hiccup | Re-run the job; check the log line number |
| Trivy DB download timeout | Slow network | Re-run; the DB is cached in `trivy-cache` volume |
| Gitleaks finds nothing in the fake file | Low-entropy fake key is allowlisted | Use the exact high-entropy fake key from Practical 19 |
| EC2 browser does not open | Security group missing port 80, or app not running | Check `docker ps`, `curl localhost/health` on EC2, and the security group ingress |
| SSH `Permission denied (publickey)` | Wrong key or wrong user | Ubuntu user is `ubuntu`; key permissions must be `400` |
| EC2 URL times out but status is 2/2 | No internet route (IGW `blackhole`) or port 80 blocked | VPC → route table: `0.0.0.0/0` must point to an **active** internet gateway; check the security group allows 80 |
| EC2 URL is blank for several minutes | cloud-init is still installing Docker | Use `./scripts/wait-for-app.sh "$(terraform output -raw app_url)" 600`; read `/var/log/cloud-init-output.log` over SSH |
| `docker: command not found` on EC2 | cloud-init failed before installing Docker | `sudo tail -50 /var/log/cloud-init-output.log`; check egress 80/443 and disk space |
| `terraform apply` fails with `InvalidAMIID` | Pinned an AMI from another region | Leave `ami_id = ""` so Terraform looks it up in your region |

## Command cheat sheet

```bash
# Project
cd ~/taskflow-devops
./scripts/preflight.sh
./scripts/smoke-test.sh http://localhost:8000

# Tests
cd app && python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
pytest -q && ruff check .

# Docker
docker build -f app/Dockerfile -t taskflow:1.0.0 .
docker run -d --name taskflow -p 8000:8000 taskflow:1.0.0
docker logs -f taskflow
docker exec -it taskflow whoami

# Compose
docker compose up -d --build
docker compose ps
docker compose logs -f web
docker compose down
docker compose down -v

# Terraform
cd terraform
terraform init
terraform validate
terraform plan
terraform apply
terraform destroy

# Ansible
cd ansible
ansible-playbook -i inventory.local.ini playbook-webserver.yml --ask-become-pass

# Kubernetes
minikube start --driver=docker --cpus=2 --memory=3500
minikube image load taskflow:1.0.0
kubectl apply -k k8s/
kubectl get all -n taskflow
kubectl port-forward -n taskflow svc/taskflow-web 8081:80
kubectl delete -k k8s/
minikube stop

# Security
trivy image --severity HIGH,CRITICAL --ignore-unfixed taskflow:1.0.0
gitleaks detect --source . --no-git -v

# AWS deployment (Practical 21) - set enable_ec2 = true in terraform.tfvars first
cd terraform
terraform plan
terraform apply
cd ..
./scripts/wait-for-app.sh "$(cd terraform && terraform output -raw app_url)" 600

# AWS checks
aws sts get-caller-identity
aws s3 ls
aws ec2 describe-instances --filters "Name=instance-state-name,Values=running,pending,stopped" \
  --query "Reservations[].Instances[].InstanceId" --output text
```

## Glossary (say these in the viva)

| Term | Plain-English meaning |
|---|---|
| **DevOps** | A culture and set of practices that bring development and operations together so software ships safely and often. |
| **IaC** | Infrastructure as Code — servers, buckets and networks described in files, reviewed like code. |
| **Provider** | A Terraform plugin that knows how to talk to a platform (AWS, Azure, Docker). |
| **State** | Terraform's record of what it created, stored in `terraform.tfstate`. |
| **Idempotent** | Running it again produces the same result and changes nothing. |
| **Image** | A read-only template containing the app and its dependencies. |
| **Container** | A running instance of an image. |
| **Registry** | A server that stores images (Docker Hub, GHCR, ECR). |
| **Volume** | Persistent storage that survives a container being deleted. |
| **CI** | Continuous Integration — automatically build and test every change. |
| **CD** | Continuous Delivery/Deployment — automatically release a tested change. |
| **Runner** | The fresh machine that executes a GitHub Actions job. |
| **CVE** | A public identifier for a known security vulnerability. |
| **Secret scanning** | Looking for passwords, tokens and keys committed to a repo. |
| **Pod** | The smallest Kubernetes unit; one or more containers with shared networking. |
| **Deployment** | A Kubernetes object that keeps N identical Pods running and rolls out changes. |
| **Service** | A stable network address in front of a changing set of Pods. |
| **ConfigMap / Secret** | Kubernetes objects for non-sensitive / sensitive configuration. |
| **NodePort** | A Service type that exposes a port on every cluster node. |
| **Liveness / readiness** | Is the process alive? / Is it ready to receive traffic? |
| **Shared Responsibility Model** | AWS secures the cloud; you secure what you put in it. |
