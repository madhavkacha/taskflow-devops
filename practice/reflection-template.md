# Reflection template (300–400 words)

Answer these prompts in full sentences. Do not paste command output; explain what you learned.

## 1. What did you build?

One short paragraph: the application, the ten practicals, and the final outcome (a URL or a running stack).

## 2. Which practical was hardest, and why?

Name the practical. Explain the concept, not just the command. What did you think it did, and what did it actually do?

## 3. Describe one error you hit

- The exact error message (or the key line).
- What you thought the cause was.
- How you diagnosed it (which command, log or output).
- The fix, and why it worked.

## 4. What would you change for a real production system?

Pick two or three concrete changes, for example:

- Remote Terraform state with locking instead of a local `.tfstate`.
- A managed database (RDS) instead of PostgreSQL in a container.
- Image digests instead of `latest` tags.
- Secrets in AWS Secrets Manager instead of a Kubernetes Secret.
- HTTPS, a domain and a load balancer in front of the app.
- A rollback plan and monitoring/alerting.

Explain why each change matters for reliability, security or cost.

## 5. What will you use again?

Which tool or habit from these ten practicals will you keep using, and why?
