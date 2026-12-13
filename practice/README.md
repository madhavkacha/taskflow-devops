# Practice tasks — Practicals 12–21

Complete these **after** the guided steps in the [step-by-step guide](../docs/student-step-by-step.html) or the [lab manual](../docs/student-lab-manual.html). Each task is small (10–20 minutes), changes the project, and gives you evidence for the practical file.

The lecturer guide contains tested model answers. Try the task first — partial credit is given for a correct attempt plus a clear explanation of what blocked you.

## Rules

1. Work in your own clone or a branch: `git switch -c practice/<your-name>`.
2. Commit after each task with a message that names the practical, e.g. `practice 13: lifecycle rule + force_destroy`.
3. Capture the command **and** the relevant output. A screenshot without the command is not evidence.
4. Never commit `.env`, `terraform.tfvars`, `*.pem` or real credentials.
5. Run the cleanup step for Practicals 13 and 21 even if the task failed.

## Task list

| # | Task | Deliverable | Done when |
|---|---|---|---|
| 12 | Add an output `bucket_domain_name` returning `aws_s3_bucket.artifacts.bucket_domain_name` | Diff + `terraform plan` excerpt | Plan shows `+ bucket_domain_name` |
| 13 | Add a lifecycle rule expiring objects after 30 days and set `force_destroy = true` on the bucket | Diff + plan excerpt + destroy output | Plan reports 7 to add; destroy leaves no bucket |
| 14 | Add a task that installs `curl`; prove the nginx reload handler fires only when the template changes | Two `PLAY RECAP` blocks | First run non-zero changes, second run `changed=0` |
| 15 | Add `GET /api/info` returning `{"name":"TaskFlow","version":...}` plus one pytest test; prove it inside the image | Test output + `curl` output | `pytest -q` passes; container returns JSON |
| 16 | Tag the image `1.0.0` **and** `latest`, push both, explain why production pins the version | Docker Hub screenshot + 2–3 sentences | Both tags visible; digests match |
| 17 | Confirm Adminer runs under the `tools` profile and that `web` uses `restart: unless-stopped`; prove recovery | `docker compose ps` before/after `docker stop` | Adminer returns 200; web returns without manual start |
| 18 | Upload a JUnit pytest report as a build artifact and confirm pip caching is enabled | Workflow diff + artifact screenshot | Artifact downloadable; cache hit in log |
| 19 | Make Trivy fail on CRITICAL (`exit-code: "1"`) and add a Gitleaks pre-commit hook; test with a fake key, then remove it | Workflow diff + hook output | Hook blocks the fake key commit; clean repo passes |
| 20 | Add CPU/memory requests and limits to the web container; add an HPA (2–5 replicas, 70% CPU) | Manifest + `kubectl get hpa` | HPA exists; targets show a percentage with metrics-server |
| 21 | Deploy with `enable_ec2 = true` + `app_image`, wait for the URL, then destroy; then repeat with `key_name` and SSH in | `app_url`, `wait-for-app.sh` PASS, browser screenshot, destroy output | App reachable; container non-root; 0 resources left |

## Hints (only if you are stuck for 10 minutes)

- **12:** outputs belong in `outputs.tf`; no apply is needed to see a new output in `plan`.
- **13:** use `aws_s3_bucket_lifecycle_configuration` with a single `rule`; `filter {}` is required in provider 5.x.
- **14:** `apt` with `state: present` is idempotent; `state: latest` may report a change when a package updates.
- **15:** register the route inside `create_app`, before the `/metrics` route; the test fixture sets `APP_VERSION` to `test`.
- **16:** `docker manifest inspect <image>:<tag>` shows the digest; two tags on one image share the digest.
- **17:** `profiles: ["tools"]` keeps Adminer out of the default stack, which is why plain `docker compose up` does not start it.
- **18:** `pytest --junitxml=test-results.xml`; use `if: always()` on the upload step so failures still produce a report.
- **19:** the Gitleaks hook is `repo: https://github.com/gitleaks/gitleaks`, `id: gitleaks`. The fake key must be high-entropy to trigger the rule.
- **20:** HPA needs `metrics-server`; utilisation scaling needs CPU **requests**, not just limits.
- **21:** `ami_id = ""` auto-selects Ubuntu 22.04; `key_name = ""` is fine for the URL-only path. `terraform apply` returns before cloud-init is done, so use `./scripts/wait-for-app.sh "$(terraform output -raw app_url)" 600`. If the URL never answers, check the VPC route table (`0.0.0.0/0` → active IGW), not just the app.

## Evidence log

Fill in [`evidence-log.md`](evidence-log.md) as you go. Each row needs a command, a result and a file name for the screenshot.

## Submission pack

1. GitHub repository URL, at least 4 meaningful commits.
2. `evidence-log.md` completed, plus the screenshots it references.
3. `reflection.md` from [`reflection-template.md`](reflection-template.md) (300–400 words).
4. Answers to the viva questions in the manual (2–3 sentences each).

## Marking reminder

The practical file and evidence are worth the most marks. A working stack with no labelled evidence scores lower than a partially working stack with clear, explained output.
