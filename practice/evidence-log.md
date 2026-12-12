# Evidence log — TaskFlow capstone

Student: ______________________  Roll no.: ____________  Date: ____________

Replace each `_` with the actual command result. Keep screenshots in `practice/evidence/` with the file names below.

## Practicals 12–13 — Terraform

| Item | Command | Result / value | Screenshot |
|---|---|---|---|
| Plan summary | `terraform plan` | `Plan: ___ to add` | `12-plan.png` |
| Bucket name | `terraform output -raw bucket_name` | `________________` | `13-output.png` |
| Versioning | `aws s3api get-bucket-versioning --bucket $BUCKET` | `Status: ______` | `13-versioning.png` |
| Encryption | `aws s3api get-bucket-encryption --bucket $BUCKET` | `SSEAlgorithm: ______` | `13-encryption.png` |
| Public access | `aws s3api get-public-access-block --bucket $BUCKET` | `BlockPublicAcls: ______` | `13-public-block.png` |
| Security group | `aws ec2 describe-security-groups --group-ids $SG` | SSH from `______/32` | `13-sg.png` |
| Destroy | `terraform destroy` | `Resources: ___ destroyed` | `13-destroy.png` |
| Final check | `aws s3 ls \| grep taskflow` | `________________` | `13-clean.png` |

Practice task evidence: `________` (plan excerpt / screenshot name)

## Practical 14 — Ansible

| Item | Command | Result | Screenshot |
|---|---|---|---|
| First run recap | `ansible-playbook ... --ask-become-pass` | `ok=__ changed=__ failed=__` | `14-first-run.png` |
| Second run recap | same command again | `ok=__ changed=__ failed=__` | `14-second-run.png` |
| Page served | `curl -s http://localhost \| head` | contains `________` | `14-page.png` |

Idempotency explanation (1–2 sentences): __________________________________________

## Practical 15 — Docker

| Item | Command | Result | Screenshot |
|---|---|---|---|
| Build | `docker build -f app/Dockerfile -t taskflow:1.0.0 .` | `naming to ...` | `15-build.png` |
| Health | `curl localhost:8000/health` | `________` | `15-health.png` |
| Readiness | `curl localhost:8000/ready` | `________` | `15-ready.png` |
| Create task | `curl -X POST ... /api/tasks` | id = `____` | `15-post.png` |
| Non-root | `docker exec taskflow whoami` | `________` | `15-whoami.png` |

## Practical 16 — Docker Hub

| Item | Command | Result | Screenshot |
|---|---|---|---|
| Push | `docker push YOUR_USER/taskflow:1.0.0` | digest `sha256:__________` | `16-push.png` |
| Pull back | `docker pull YOUR_USER/taskflow:1.0.0` | `Status: Downloaded` | `16-pull.png` |

Why production should pin a version tag: __________________________________________

## Practical 17 — Compose (milestone)

| Item | Command | Result | Screenshot |
|---|---|---|---|
| Stack status | `docker compose ps` | `db` ______, `web` ______ | `17-ps.png` |
| Smoke test | `./scripts/smoke-test.sh http://localhost:8000` | `__/5 checks passed` | `17-smoke.png` |
| Database row | `docker compose exec db psql ... -c "select * from tasks;"` | `____ rows` | `17-psql.png` |
| Persistence | restart `web`, then `curl /api/tasks` | task still present? `____` | `17-restart.png` |
| Adminer | `curl -o /dev/null -w "%{http_code}" localhost:8080` | `____` | `17-adminer.png` |

## Practical 18 — GitHub Actions

| Item | Where | Result | Screenshot |
|---|---|---|---|
| Green run | Actions → CI | `____` jobs green | `18-green.png` |
| Red run | Actions → CI after breaking assertion | failed job: `________` | `18-red.png` |
| Fixed run | Actions → CI after restoring | `____` green | `18-fixed.png` |
| Artifact | run page → Artifacts | `________` downloaded | `18-artifact.png` |

## Practical 19 — DevSecOps

| Item | Command | Result | Screenshot |
|---|---|---|---|
| Trivy | `trivy image --severity HIGH,CRITICAL --ignore-unfixed taskflow:1.0.0` | HIGH `__`, CRITICAL `__` | `19-trivy.png` |
| Gitleaks (fake key) | `gitleaks detect --source . --no-git -v` | rule `________` | `19-gitleaks-fake.png` |
| Gitleaks (repo) | same in repo | `________` | `19-gitleaks-clean.png` |

## Practical 20 — Kubernetes

| Item | Command | Result | Screenshot |
|---|---|---|---|
| Node | `kubectl get nodes` | `minikube  ______` | `20-node.png` |
| Objects | `kubectl get all -n taskflow` | web replicas: `__` | `20-all.png` |
| Config | `kubectl get configmap -n taskflow` | `________` | `20-config.png` |
| App | `kubectl port-forward ...` + browser | task added? `____` | `20-app.png` |
| Self-healing | delete a pod, watch | replacement in `__ s` | `20-healing.png` |

## Practical 21 — EC2

| Item | Where / command | Result | Screenshot |
|---|---|---|---|
| Plan | `terraform plan` with `enable_ec2 = true` | `Plan: ___ to add` | `21-plan.png` |
| Apply | `terraform apply` | `Resources: ___ added` | `21-apply.png` |
| URL | `terraform output -raw app_url` | `http://___.___.___.___` | `21-output.png` |
| Wait | `./scripts/wait-for-app.sh ... 600` | `PASS` after `__` dots | `21-wait.png` |
| Public URL | browser | page loaded? `____` | `21-browser.png` |
| Non-root | `docker exec taskflow whoami` (over SSH) | `________` | `21-whoami.png` |
| Destroy | `terraform destroy` | `Resources: ___ destroyed` | `21-destroy.png` |
| No leftovers | `aws ec2 describe-instances --filters ...` | empty? `____` | `21-clean.png` |
| Key pair | `aws ec2 describe-key-pairs ...` | empty? `____` | `21-keypair.png` |

## Final checklist

- [ ] All ten practicals have at least one screenshot with the command visible.
- [ ] AWS account has zero running instances and no `taskflow` bucket.
- [ ] Repository contains `.github/workflows/ci.yml` and `security.yml`.
- [ ] No secrets committed (`gitleaks detect --source . --no-git` is clean).
- [ ] Reflection and viva answers written.
