#!/usr/bin/env python3
"""Build the click-through step-by-step student guide.

The deck is one command per slide, followed by the output the student should
see. Navigation is keyboard/click based, like a slide deck.

Usage:
    python docs/build_steps.py
"""

from __future__ import annotations

import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent


def esc(text: str) -> str:
    # Long runs of stars in Ansible output wrap badly on a slide; keep a short run.
    text = re.sub(r"\*{6,}", "******", text.strip("\n"))
    return html.escape(text, quote=False)


def cmd(text: str) -> str:
    return (
        '<div class="block">'
        '<div class="block-head"><span class="tag run">Type this</span>'
        '<button class="copy" type="button">Copy</button></div>'
        f'<pre class="cmd">{esc(text)}</pre>'
        "</div>"
    )


def out(text: str, label: str = "You should see") -> str:
    return (
        '<div class="block">'
        f'<div class="block-head"><span class="tag see">{html.escape(label)}</span></div>'
        f'<pre class="out">{esc(text)}</pre>'
        "</div>"
    )


def note(text: str) -> str:
    return f'<p class="lede">{text}</p>'


def callout(kind: str, label: str, text: str) -> str:
    icons = {"tip": "i", "warn": "!", "danger": "!", "good": "✓"}
    return (
        f'<div class="callout {kind}"><span class="ico">{icons.get(kind, "i")}</span>'
        f"<p><strong>{html.escape(label)}</strong> {text}</p></div>"
    )


def table(headers: list[str], rows: list[list[str]]) -> str:
    head = "".join(f"<th>{h}</th>" for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"


def bullets(items: list[str]) -> str:
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def checks(items: list[str]) -> str:
    return '<ul class="check">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


SLIDES: list[dict] = []


def slide(kind: str, p: str, title: str, body: str = "") -> None:
    SLIDES.append({"kind": kind, "p": p, "title": title, "body": body})


# ---------------------------------------------------------------------------
# Start
# ---------------------------------------------------------------------------
slide(
    "cover",
    "Start",
    "TaskFlow: your ten practicals, one click at a time",
    '<p class="lede">This is the guided version of the lab manual. Every slide gives you '
    "<strong>one command to type</strong> and <strong>the output you should see</strong>. "
    "Check your screen, then press <strong>Next</strong>.</p>"
    '<div class="biglist">'
    "<div><b>You will use:</b> Terraform, Ansible, Docker, Compose, GitHub Actions, Trivy, Gitleaks, Kubernetes, AWS EC2</div>"
    "<div><b>You will end with:</b> a live URL on AWS and a clean account, because you destroy everything</div>"
    "<div><b>Time:</b> two sessions of four hours. Practicals 12&ndash;17 in session 1, 18&ndash;21 in session 2</div>"
    "</div>"
    '<div class="cover-meta"><span>BCA (Hons) &middot; Semester VIII &middot; 2320103481</span>'
    "<span>DevOps with Cloud Technologies</span>"
    '<span><a href="student-lab-manual.html">Full manual</a> &middot; '
    '<a href="lecturer-guide.html">Lecturer guide</a></span></div>',
)

slide(
    "section",
    "Start",
    "How this guide works",
    '<div class="cols">'
    "<div>"
    "<h3 style=\"margin-top:0\">Read one slide at a time</h3>"
    + bullets(
        [
            "Click <strong>Next</strong>, or press <kbd>&rarr;</kbd> / <kbd>Space</kbd>.",
            "Press <kbd>&larr;</kbd> to go back one step.",
            "Click <strong>Copy</strong> on a dark block to copy the command.",
            "Press <kbd>O</kbd> to open the list of all steps and jump anywhere.",
            "Your place is saved, so you can close the browser and come back.",
        ]
    )
    + "</div><div>"
    "<h3 style=\"margin-top:0\">Two kinds of block</h3>"
    + cmd("docker ps")
    + out(
        "CONTAINER ID   IMAGE            STATUS\n"
        "9f2c1a7b4e10   taskflow:1.0.0   Up 2 minutes (healthy)"
    )
    + "</div></div>"
    + callout(
        "tip",
        "Outputs are examples, not exact copies.",
        "Your container ID, IP address, bucket name and timings will differ. What matters is the "
        "<em>shape</em> of the output: the same words, the same status, the same numbers.",
    ),
)

slide(
    "section",
    "Start",
    "Before slide 1: the 60-second check",
    "<p>You already created these accounts earlier in the course. You do not create new ones "
    "today &mdash; you just confirm you can still sign in.</p>"
    + table(
        ["What", "How you check it", "If it is not ready"],
        [
            ["<strong>Ubuntu terminal</strong>", "Open <em>Ubuntu</em> from the Start menu", "Install WSL2: <code>wsl --install -d Ubuntu-22.04</code>"],
            ["<strong>Docker Desktop</strong>", "The whale icon says <em>Engine running</em>", "Start Docker Desktop, enable WSL integration"],
            ["<strong>AWS account</strong>", "<code>aws sts get-caller-identity</code> shows your IAM user", "Ask the lecturer; do not use the root user"],
            ["<strong>Docker Hub</strong>", "You can sign in at hub.docker.com", "Reset the password now, not in Practical 16"],
            ["<strong>GitHub</strong>", "You can sign in and see your repositories", "Reset the password now"],
            ["<strong>Tools</strong>", "<code>./scripts/preflight.sh</code> is all green", "Use the setup section of the full manual"],
        ],
    )
    + callout(
        "warn",
        "Do not skip this.",
        "A missing Terraform or Docker install costs 60&ndash;90 minutes of the live session. "
        "The pre-flight script exists to catch it in ten seconds.",
    ),
)

slide(
    "section",
    "Setup",
    "Open a terminal and prove Docker is alive",
    note(
        "Open the <strong>Ubuntu</strong> app (not PowerShell). Every command in this guide runs "
        "in that window. The <code>$</code> is not part of the command."
    )
    + cmd("docker run --rm hello-world")
    + out(
        "Hello from Docker!\n"
        "This message shows that your installation appears to be working correctly.\n"
        "...\n"
        "For more examples and ideas, visit:\n"
        " https://docs.docker.com/get-started/"
    )
    + callout(
        "warn",
        "Cannot connect to the Docker daemon?",
        "Docker Desktop is not running, or WSL integration is off. Open Docker Desktop &rarr; "
        "Settings &rarr; Resources &rarr; WSL Integration &rarr; enable Ubuntu &rarr; Apply &amp; restart.",
    ),
)

slide(
    "section",
    "Setup",
    "Get the project and run the pre-flight check",
    cmd(
        "cd ~\n"
        "git clone https://github.com/YOUR-LECTURER/taskflow-devops.git\n"
        "cd taskflow-devops\n"
        "chmod +x scripts/*.sh\n"
        "./scripts/preflight.sh"
    )
    + out(
        "TaskFlow pre-flight\n"
        "-------------------\n"
        "[ OK ]  git                git version 2.43.0\n"
        "[ OK ]  python3            Python 3.12.3\n"
        "[ OK ]  docker             Docker version 29.10.1\n"
        "[ OK ]  terraform          Terraform v1.14.7\n"
        "[ OK ]  aws                aws-cli/2.31.4\n"
        "[ OK ]  ansible            ansible-playbook 2.17.14\n"
        "[ OK ]  kubectl            Client Version: v1.34.1\n"
        "[ OK ]  minikube           minikube version: v1.37.0\n"
        "[ OK ]  trivy              Version: 0.66.0\n"
        "[ OK ]  gitleaks           8.30.1\n"
        "[ OK ]  curl               8.5.0\n"
        "[ OK ]  docker daemon      running\n"
        "[ OK ]  docker compose     2.40.3\n"
        "[ OK ]  python version     3.12\n"
        "\n"
        "All required tools are installed. You are ready."
    )
    + callout(
        "tip",
        "If a line says [MISS],",
        "fix that tool using the setup section of the full manual and run the script again. "
        "Do not continue with a red line: it will fail later, in a more confusing place.",
    ),
)

slide(
    "section",
    "Setup",
    "Confirm the AWS account and region",
    note(
        "Practical 13 and Practical 21 spend real money in your own account, so confirm "
        "<em>which</em> account and <em>which</em> region before you create anything."
    )
    + cmd("aws sts get-caller-identity\naws configure get region")
    + out(
        '{\n'
        '    "UserId": "AIDAXXXXXXXXXXXXXXXXX",\n'
        '    "Account": "123456789012",\n'
        '    "Arn": "arn:aws:iam::123456789012:user/devops-student"\n'
        '}\n'
        "us-east-1"
    )
    + callout(
        "danger",
        "If the ARN contains :root,",
        "stop. The root user can delete the whole account. Configure the IAM user "
        "from Practical 8 instead: <code>aws configure</code> with that user's access key.",
    ),
)

slide(
    "section",
    "Setup",
    "Know what you are building",
    '<div class="cols"><div>'
    "<h3 style=\"margin-top:0\">The pipeline</h3>"
    "<pre class=\"out\">git push\n   |\n   v\nGitHub Actions: lint, test, build, scan\n   |\n   v\nDocker image taskflow:1.0.0\n   |\n   +--&gt; Compose: web + PostgreSQL\n   +--&gt; Kubernetes: 2 replicas\n   +--&gt; EC2: public URL</pre>"
    "</div><div>"
    "<h3 style=\"margin-top:0\">The project folder</h3>"
    "<pre class=\"out\">app/         Flask app + Dockerfile\n"
    "terraform/   S3 + security group (+EC2)\n"
    "ansible/     nginx playbook\n"
    "k8s/         Kubernetes manifests\n"
    ".github/     CI + security workflows\n"
    "scripts/     preflight, smoke test, wait\n"
    "docs/        these guides</pre>"
    "</div></div>"
    + callout(
        "tip",
        "Put your terminal in the project root",
        "Almost every command assumes you are in <code>~/taskflow-devops</code>. If a command "
        "says <em>file not found</em>, run <code>cd ~/taskflow-devops</code> and try again.",
    ),
)

# ---------------------------------------------------------------------------
# Practical 12
# ---------------------------------------------------------------------------
slide(
    "section",
    "12",
    "Practical 12 &mdash; Read Terraform like a DevOps engineer",
    "<p><strong>Goal:</strong> open a Terraform project you did not write, name its provider, "
    "resources, variables and outputs, then run <code>init</code> and <code>plan</code> "
    "without creating anything.</p>"
    "<p><strong>Time:</strong> 20 minutes &middot; <strong>Cost:</strong> zero &middot; "
    "<strong>Deliverable:</strong> a plan that says <code>6 to add</code>.</p>"
    + callout(
        "tip",
        "The one idea to remember",
        "Infrastructure as Code means the servers, buckets and networks are described in text "
        "files that you review like code. The plan is the review.",
    ),
)

slide(
    "step",
    "12",
    "Open the Terraform folder and list its files",
    cmd("cd ~/taskflow-devops/terraform\nls -1")
    + out(
        "main.tf\n"
        "outputs.tf\n"
        "terraform.tfvars.example\n"
        "variables.tf\n"
        "versions.tf"
    )
    + note(
        "Five files. <code>main.tf</code> describes resources, <code>variables.tf</code> declares "
        "inputs, <code>outputs.tf</code> declares results, <code>versions.tf</code> pins the "
        "provider, and the example file is a template for your own values."
    ),
)

slide(
    "step",
    "12",
    "Read the five files and answer these questions",
    table(
        ["Question", "Where to look", "Answer"],
        [
            ["Which cloud provider?", "<code>versions.tf</code>", "<code>hashicorp/aws</code>, plus <code>random</code>"],
            ["Which region?", "<code>variables.tf</code>", "<code>var.aws_region</code>, default <code>us-east-1</code>"],
            ["Which resources?", "<code>main.tf</code>", "S3 bucket, versioning, encryption, public-access block, random ID, security group"],
            ["What costs money?", "<code>main.tf</code>", "S3 storage, and EC2 only when <code>enable_ec2 = true</code>"],
            ["What are the outputs?", "<code>outputs.tf</code>", "Bucket name, bucket ARN, security group ID, optional EC2 values"],
        ],
    )
    + cmd("# read them without leaving the terminal\nless main.tf\n# press q to quit")
    + note(
        "Write the answers in your journal. In the viva you will be asked to point at the "
        "provider and at the line that controls the region."
    ),
)

slide(
    "step",
    "12",
    "Find your public IP address",
    note(
        "The security group will allow SSH only from <em>your</em> address, not from the whole "
        "internet. Terraform needs that address with a <code>/32</code> suffix."
    )
    + cmd("curl -s https://checkip.amazonaws.com")
    + out("49.36.10.20")
    + callout(
        "warn",
        "Do not use 0.0.0.0/0 for port 22.",
        "That opens SSH to every machine on the internet. Your own address plus <code>/32</code> "
        "means exactly one address: yours.",
    ),
)

slide(
    "step",
    "12",
    "Create your own terraform.tfvars",
    cmd(
        "cd ~/taskflow-devops/terraform\n"
        "cp terraform.tfvars.example terraform.tfvars\n"
        "nano terraform.tfvars"
    )
    + note(
        "Change one line: <code>allowed_ssh_cidr</code>. Save with <kbd>Ctrl+O</kbd>, "
        "<kbd>Enter</kbd>, then exit with <kbd>Ctrl+X</kbd>."
    )
    + out(
        'aws_region       = "us-east-1"\n'
        'allowed_ssh_cidr = "49.36.10.20/32"   # your IP from the previous slide\n'
        "\n"
        'project_name = "taskflow"\n'
        'environment  = "dev"\n'
        "app_port     = 8000\n"
        "\n"
        "# Practical 13: leave false - only the bucket and security group are created.\n"
        "enable_ec2 = false",
        label="The file should look like this",
    )
    + callout(
        "tip",
        "This file is git-ignored.",
        "<code>terraform.tfvars</code> holds your personal values and never goes into Git. The "
        "<code>.example</code> file is the one you commit.",
    ),
)

slide(
    "step",
    "12",
    "Initialise the provider",
    cmd("terraform init")
    + out(
        "Initializing the backend...\n"
        "\n"
        "Initializing provider plugins...\n"
        "- Finding hashicorp/aws versions matching \"~> 5.0\"...\n"
        "- Installing hashicorp/aws v5.100.0...\n"
        "- Installing hashicorp/random v3.7.2...\n"
        "\n"
        "Terraform has created a lock file .terraform.lock.hcl to record the provider\n"
        "selections it made above.\n"
        "\n"
        "Terraform has been successfully initialized!"
    )
    + note(
        "<code>init</code> downloads the provider plugins into <code>.terraform/</code> and writes "
        "a lock file. Run it once per project, and again whenever you change providers."
    ),
)

slide(
    "step",
    "12",
    "Validate, then plan without creating anything",
    cmd("terraform validate\nterraform plan")
    + out(
        "Success! The configuration is valid.\n"
        "\n"
        "Terraform will perform the following actions:\n"
        "\n"
        "  # aws_s3_bucket.artifacts will be created\n"
        "  + resource \"aws_s3_bucket\" \"artifacts\" {\n"
        "      + bucket = \"taskflow-dev-artifacts-xxxxxxxx\"\n"
        "      ...\n"
        "    }\n"
        "\n"
        "Plan: 6 to add, 0 to change, 0 to destroy."
    )
    + callout(
        "tip",
        "Why the plan works before AWS credentials are checked",
        "The provider block skips credential validation, so you can practise "
        "<code>plan</code> offline. <code>apply</code> still needs real credentials.",
    )
    + note(
        "Read the plan like a reviewer: every <code>+</code> is something that will be created. "
        "Six resources, no changes, no deletions."
    ),
)

slide(
    "checkpoint",
    "12",
    "Checkpoint 12 &mdash; before you move on",
    checks(
        [
            "You can point at the provider, the six resources and the four outputs.",
            "<code>terraform validate</code> says <strong>Success</strong>.",
            "<code>terraform plan</code> says <strong>6 to add</strong>.",
            "No AWS resource has been created yet.",
        ]
    )
    + callout(
        "good",
        "Practice task (10 minutes)",
        "Add an output called <code>bucket_domain_name</code> that returns "
        "<code>aws_s3_bucket.artifacts.bucket_domain_name</code>. Run <code>terraform plan</code> "
        "and confirm the new output appears in the <em>Changes to Outputs</em> section.",
    ),
)

# ---------------------------------------------------------------------------
# Practical 13
# ---------------------------------------------------------------------------
slide(
    "section",
    "13",
    "Practical 13 &mdash; Terraform on AWS: apply and destroy",
    "<p><strong>Goal:</strong> create a versioned, encrypted, private S3 bucket and a "
    "restricted security group in your account, inspect them, then destroy everything and "
    "prove the cleanup.</p>"
    "<p><strong>Time:</strong> 40 minutes &middot; <strong>Cost:</strong> cents &middot; "
    "<strong>Deliverable:</strong> screenshots plus <code>6 destroyed</code>.</p>"
    + callout(
        "danger",
        "Before you type apply",
        "Confirm <code>aws sts get-caller-identity</code> shows your IAM user, your $5 budget "
        "alert exists, and <code>enable_ec2 = false</code> in <code>terraform.tfvars</code>.",
    ),
)

slide(
    "step",
    "13",
    "Create the six resources",
    cmd("cd ~/taskflow-devops/terraform\nterraform apply")
    + note("Type <code>yes</code> at the prompt. It takes about 20&ndash;40 seconds.")
    + out(
        "Do you want to perform these actions?\n"
        "  Terraform will perform the actions described above.\n"
        "  Only 'yes' will be accepted to approve.\n"
        "\n"
        "  Enter a value: yes\n"
        "\n"
        "aws_s3_bucket.artifacts: Creation complete after 2s\n"
        "aws_s3_bucket_versioning.artifacts: Creation complete after 1s\n"
        "aws_s3_bucket_server_side_encryption_configuration.artifacts: Creation complete after 1s\n"
        "aws_s3_bucket_public_access_block.artifacts: Creation complete after 0s\n"
        "aws_security_group.taskflow: Creation complete after 3s\n"
        "random_id.bucket_suffix: Creation complete after 0s\n"
        "\n"
        "Apply complete! Resources: 6 added, 0 changed, 0 destroyed.\n"
        "\n"
        "Outputs:\n"
        "\n"
        'bucket_arn        = "arn:aws:s3:::taskflow-dev-artifacts-xxxxxxxx"\n'
        'bucket_name       = "taskflow-dev-artifacts-xxxxxxxx"\n'
        'security_group_id = "sg-0123456789abcdef0"'
    ),
)

slide(
    "step",
    "13",
    "Prove the bucket is private, versioned and encrypted",
    cmd(
        'BUCKET=$(terraform output -raw bucket_name)\n'
        'aws s3api get-bucket-versioning --bucket "$BUCKET"\n'
        'aws s3api get-bucket-encryption --bucket "$BUCKET"\n'
        'aws s3api get-public-access-block --bucket "$BUCKET"'
    )
    + out(
        '{\n    "Status": "Enabled"\n}\n'
        "{\n"
        '    "ServerSideEncryptionConfiguration": {\n'
        '        "Rules": [\n'
        "            {\n"
        '                "ApplyServerSideEncryptionByDefault": {\n'
        '                    "SSEAlgorithm": "AES256"\n'
        "                }\n"
        "            }\n"
        "        ]\n"
        "    }\n"
        "}\n"
        "{\n"
        '    "PublicAccessBlockConfiguration": {\n'
        '        "BlockPublicAcls": true,\n'
        '        "IgnorePublicAcls": true,\n'
        '        "BlockPublicPolicy": true,\n'
        '        "RestrictPublicBuckets": true\n'
        "    }\n"
        "}"
    ),
)

slide(
    "step",
    "13",
    "Prove the security group is restricted",
    cmd(
        'SG=$(terraform output -raw security_group_id)\n'
        'aws ec2 describe-security-groups --group-ids "$SG" \\\n'
        '  --query "SecurityGroups[0].IpPermissions[].{Port:FromPort,CIDR:IpRanges[0].CidrIp}" \\\n'
        "  --output table"
    )
    + out(
        "--------------------------------------------\n"
        "|          DescribeSecurityGroups          |\n"
        "+------+-----------------------------------+\n"
        "| Port |              CIDR                 |\n"
        "+------+-----------------------------------+\n"
        "|  22  |  49.36.10.20/32                   |\n"
        "|  80  |  0.0.0.0/0                        |\n"
        "|  8000|  0.0.0.0/0                        |\n"
        "+------+-----------------------------------+"
    )
    + note(
        "Port 22 is open to <strong>one</strong> address: yours. Ports 80 and 8000 are public "
        "because they serve the web application. That is the intended design."
    ),
)

slide(
    "step",
    "13",
    "Capture the console evidence",
    note(
        "The CLI proved it. Now take the screenshot your journal needs. "
        "AWS Console &rarr; <strong>S3</strong> &rarr; your <code>taskflow-dev</code> bucket &rarr; "
        "<strong>Properties</strong>."
    )
    + table(
        ["Look for", "Expected value"],
        [
            ["Bucket Versioning", "<strong>Enabled</strong>"],
            ["Default encryption", "<strong>SSE-S3</strong> (AES-256)"],
            ["Block all public access", "<strong>On</strong>"],
            ["ACLs disabled / Bucket owner enforced", "<strong>Enabled</strong>"],
        ],
    )
    + callout(
        "tip",
        "One screenshot can cover three marks.",
        "Show the bucket name, versioning and encryption in the same image. Name it "
        "<code>13-bucket.png</code> and put it in your evidence folder.",
    ),
)

slide(
    "step",
    "13",
    "Destroy everything and prove it is gone",
    cmd("terraform destroy")
    + note("Type <code>yes</code>.")
    + out(
        "aws_s3_bucket_public_access_block.artifacts: Destruction complete after 1s\n"
        "aws_s3_bucket_server_side_encryption_configuration.artifacts: Destruction complete after 1s\n"
        "aws_s3_bucket_versioning.artifacts: Destruction complete after 0s\n"
        "aws_s3_bucket.artifacts: Destruction complete after 1s\n"
        "aws_security_group.taskflow: Destruction complete after 2s\n"
        "random_id.bucket_suffix: Destruction complete after 0s\n"
        "\n"
        "Destroy complete! Resources: 6 destroyed."
    )
    + cmd('aws s3 ls | grep taskflow || echo "Clean: no taskflow bucket"')
    + out("Clean: no taskflow bucket")
    + callout(
        "warn",
        "If destroy fails on a non-empty bucket,",
        "you uploaded a file. Delete the objects (or add <code>force_destroy = true</code> for "
        "the demo) and run <code>terraform destroy</code> again. Never leave it \u201cfor later\u201d.",
    ),
)

slide(
    "checkpoint",
    "13",
    "Checkpoint 13 &mdash; before you move on",
    checks(
        [
            "Console screenshot shows versioning <strong>Enabled</strong> and encryption <strong>SSE-S3</strong>.",
            "You recorded the bucket name and the security group ID.",
            "<code>terraform destroy</code> says <strong>6 destroyed</strong>.",
            "<code>aws s3 ls</code> shows no <code>taskflow</code> bucket.",
        ]
    )
    + callout(
        "good",
        "Practice task (10 minutes)",
        "Add a lifecycle rule that expires objects after 30 days, and set "
        "<code>force_destroy = true</code> on the bucket. Run <code>terraform plan</code> "
        "(expect <strong>7 to add</strong>), apply, then destroy. This is the difference between "
        "a demo and something you can leave running.",
    ),
)

# ---------------------------------------------------------------------------
# Practical 14
# ---------------------------------------------------------------------------
slide(
    "section",
    "14",
    "Practical 14 &mdash; Ansible: configure nginx, prove idempotency",
    "<p><strong>Goal:</strong> run a ready-made playbook that installs nginx and deploys a page, "
    "then run it again and prove Ansible changes nothing.</p>"
    "<p><strong>Time:</strong> 30 minutes &middot; <strong>Where:</strong> your own WSL machine &middot; "
    "<strong>Deliverable:</strong> <code>changed=4</code> then <code>changed=0</code>.</p>"
    + callout(
        "tip",
        "Terraform creates the server; Ansible configures what is inside it.",
        "<strong>Idempotent</strong> means running it once or ten times leaves the machine in the "
        "same state. That is the whole point of configuration management.",
    ),
)

slide(
    "step",
    "14",
    "Read the playbook and the inventory",
    cmd(
        "cd ~/taskflow-devops/ansible\n"
        "cat playbook-webserver.yml\n"
        "cat inventory.local.ini"
    )
    + out(
        "---\n"
        "- name: Configure the TaskFlow web server\n"
        "  hosts: webservers\n"
        "  become: true\n"
        "  tasks:\n"
        "    - name: Install nginx\n"
        "      apt:\n"
        "        name: nginx\n"
        "        state: present\n"
        "    - name: Deploy the landing page\n"
        "      template:\n"
        "        src: index.html.j2\n"
        "        dest: /var/www/html/index.html\n"
        "      notify: Reload nginx\n"
        "  handlers:\n"
        "    - name: Reload nginx\n"
        "      service:\n"
        "        name: nginx\n"
        "        state: reloaded"
    )
    + table(
        ["Part", "Meaning"],
        [
            ["<code>hosts: webservers</code>", "Which machines to configure"],
            ["<code>become: true</code>", "Use <code>sudo</code>"],
            ["<code>apt</code>, <code>template</code>, <code>service</code>", "The tasks (modules) that do the work"],
            ["<code>notify</code> + <code>handlers</code>", "Reload nginx only when the page changed"],
        ],
    ),
)

slide(
    "step",
    "14",
    "First run: Ansible changes the machine",
    cmd("ansible-playbook -i inventory.local.ini \\\n  playbook-webserver.yml --ask-become-pass")
    + note("Enter your Ubuntu password when prompted.")
    + out(
        "PLAY [Configure the TaskFlow web server] ***************************************\n"
        "\n"
        "TASK [Gathering Facts] *********************************************************\n"
        "ok: [localhost]\n"
        "\n"
        "TASK [Update apt cache (at most once per hour)] ********************************\n"
        "changed: [localhost]\n"
        "\n"
        "TASK [Install nginx] ***********************************************************\n"
        "changed: [localhost]\n"
        "\n"
        "TASK [Deploy the landing page from a Jinja2 template] **************************\n"
        "changed: [localhost]\n"
        "\n"
        "TASK [Ensure nginx is enabled and running] *************************************\n"
        "changed: [localhost]\n"
        "\n"
        "TASK [Wait until port 80 answers] **********************************************\n"
        "ok: [localhost]\n"
        "\n"
        "RUNNING HANDLER [Reload nginx] *************************************************\n"
        "changed: [localhost]\n"
        "\n"
        "PLAY RECAP *********************************************************************\n"
        "localhost : ok=7 changed=4 unreachable=0 failed=0 skipped=0 rescued=0 ignored=0"
    ),
)

slide(
    "step",
    "14",
    "Second run: the same command changes nothing",
    note(
        "Run the <strong>exact same command</strong>. Do not edit anything. This is the proof of "
        "idempotency."
    )
    + cmd("ansible-playbook -i inventory.local.ini \\\n  playbook-webserver.yml --ask-become-pass")
    + out(
        "TASK [Update apt cache (at most once per hour)] ********************************\n"
        "ok: [localhost]\n"
        "\n"
        "TASK [Install nginx] ***********************************************************\n"
        "ok: [localhost]\n"
        "\n"
        "TASK [Deploy the landing page from a Jinja2 template] **************************\n"
        "ok: [localhost]\n"
        "\n"
        "TASK [Ensure nginx is enabled and running] *************************************\n"
        "ok: [localhost]\n"
        "\n"
        "TASK [Wait until port 80 answers] **********************************************\n"
        "ok: [localhost]\n"
        "\n"
        "PLAY RECAP *********************************************************************\n"
        "localhost : ok=6 changed=0 unreachable=0 failed=0 skipped=0 rescued=0 ignored=0"
    )
    + callout(
        "good",
        "changed=0 is the evidence.",
        "Ansible checked nginx, the template and the service, found them already correct, and "
        "did nothing. Screenshot both recap lines side by side.",
    ),
)

slide(
    "step",
    "14",
    "See the page and shut the machine down later",
    cmd("curl -s http://localhost | head -20")
    + out(
        "<!doctype html>\n"
        "<html lang=\"en\">\n"
        "<head>\n"
        "  <meta charset=\"utf-8\">\n"
        "  <title>TaskFlow &middot; Ansible demo</title>\n"
        "...\n"
        "  <h1>TaskFlow &middot; Ansible demo</h1>\n"
        "  <p>Host: ip-172-31-24-10 &middot; Ubuntu 22.04 &middot; app 1.0.0</p>"
    )
    + note(
        "nginx is now serving a page generated from a Jinja2 template. You did not copy the file "
        "by hand: Ansible rendered it from variables."
    ),
)

slide(
    "checkpoint",
    "14",
    "Checkpoint 14 &mdash; before you move on",
    checks(
        [
            "First run shows <code>changed=4</code> (or another non-zero number).",
            "Second run shows <code>changed=0</code>.",
            "<code>curl http://localhost</code> shows the Ansible-generated page.",
            "You can explain why a handler only runs when notified.",
        ]
    )
    + callout(
        "good",
        "Practice task (10 minutes)",
        "Add a task that installs <code>curl</code> and a handler that reloads nginx only when the "
        "template changes. Run the playbook twice and capture both <code>PLAY RECAP</code> lines. "
        "The solution ends with <code>changed=5</code> then <code>changed=0</code>.",
    ),
)

# ---------------------------------------------------------------------------
# Practical 15
# ---------------------------------------------------------------------------
slide(
    "section",
    "15",
    "Practical 15 &mdash; Docker: build and run the TaskFlow image",
    "<p><strong>Goal:</strong> read a multi-stage Dockerfile, build "
    "<code>taskflow:1.0.0</code>, run it, and prove it is healthy and non-root.</p>"
    "<p><strong>Time:</strong> 40 minutes &middot; <strong>Port:</strong> 8000 &middot; "
    "<strong>Deliverable:</strong> <code>whoami</code> returns <code>taskflow</code>.</p>"
    + callout(
        "tip",
        "One image, everywhere.",
        "The same image runs on your laptop, in CI, on Kubernetes and on EC2. That is why the "
        "rest of the course keeps using <code>taskflow:1.0.0</code>.",
    ),
)

slide(
    "step",
    "15",
    "Free port 8000 first",
    cmd("cd ~/taskflow-devops\ndocker compose down\ndocker rm -f taskflow 2>/dev/null || true")
    + out(
        "Container taskflow  Removed\n"
        "[+] Running 2/2\n"
        " ✔ Container taskflow-web-1  Removed\n"
        " ✔ Container taskflow-db-1   Removed"
    )
    + note(
        "If nothing was running, these commands print very little. That is fine: the goal is "
        "simply that <code>docker ps</code> shows no container holding port 8000."
    )
    + callout(
        "warn",
        "If you skip this, the run fails with port already allocated.",
        "The error looks like <code>Bind for 0.0.0.0:8000 failed: port is already allocated</code>. "
        "It is not a Docker bug; something else is using the port.",
    ),
)

slide(
    "step",
    "15",
    "Read the Dockerfile: three ideas in ten lines",
    cmd("cat app/Dockerfile")
    + out(
        "FROM python:3.12-slim AS builder\n"
        "COPY app/requirements.txt .\n"
        "RUN pip wheel --no-cache-dir --wheel-dir /wheels -r requirements.txt\n"
        "\n"
        "FROM python:3.12-slim AS runtime\n"
        "RUN apt-get update && apt-get upgrade -y && rm -rf /var/lib/apt/lists/*\n"
        "RUN groupadd --system taskflow && useradd --system --gid taskflow --create-home taskflow\n"
        "COPY --from=builder /wheels /wheels\n"
        "RUN pip install --no-index --find-links=/wheels /wheels/*.whl\n"
        "COPY app/ .\n"
        "USER taskflow\n"
        "HEALTHCHECK --interval=30s --timeout=3s CMD python -c \"...urlopen('http://127.0.0.1:8000/health')...\"\n"
        'CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "app:create_app()"]'
    )
    + table(
        ["Line", "Why it matters"],
        [
            ["<code>AS builder</code> / second <code>FROM</code>", "Multi-stage build keeps compilers out of the final image"],
            ["<code>USER taskflow</code>", "Non-root: if the app is exploited, the attacker is not root"],
            ["<code>HEALTHCHECK</code>", "Docker and Kubernetes can tell whether the app is usable"],
            ["<code>apt-get upgrade -y</code>", "Patches OS packages, so Trivy finds fewer CVEs"],
        ],
    ),
)

slide(
    "step",
    "15",
    "Build the image",
    cmd("docker build -f app/Dockerfile -t taskflow:1.0.0 .")
    + out(
        "[+] Building 41.2s (16/16) FINISHED\n"
        " => [builder 2/4] COPY app/requirements.txt .\n"
        " => [builder 4/4] RUN pip wheel --no-cache-dir --wheel-dir /wheels -r requirements.txt\n"
        " => [runtime 3/7] RUN groupadd --system taskflow && useradd --system ...\n"
        " => [runtime 7/7] COPY app/ .\n"
        " => exporting to image\n"
        " => => naming to docker.io/library/taskflow:1.0.0\n"
        "\n"
        "View build details: docker-desktop://dashboard/build/..."
    )
    + cmd("docker image ls taskflow")
    + out(
        "REPOSITORY   TAG       IMAGE ID       CREATED          SIZE\n"
        "taskflow     1.0.0     3c9a1e5f2b7d   12 seconds ago   301MB"
    ),
)

slide(
    "step",
    "15",
    "Run the container and watch it become healthy",
    cmd("docker run -d --name taskflow -p 8000:8000 taskflow:1.0.0\ndocker ps --filter name=taskflow")
    + out(
        "9f2c1a7b4e10d8a3f1c7e5b2a9d4c6e8f0a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5\n"
        "\n"
        "CONTAINER ID   IMAGE            COMMAND                  STATUS                    PORTS                    NAMES\n"
        "9f2c1a7b4e10   taskflow:1.0.0   \"gunicorn --bind 0.0…\"   Up 12 seconds (healthy)   0.0.0.0:8000->8000/tcp   taskflow"
    )
    + note(
        "At first the status says <code>(health: starting)</code>. After a few seconds it becomes "
        "<code>(healthy)</code>. Run <code>docker ps</code> again if you were quick."
    ),
)

slide(
    "step",
    "15",
    "Test every endpoint",
    cmd(
        "curl http://localhost:8000/health\n"
        "curl http://localhost:8000/ready\n"
        "curl -X POST http://localhost:8000/api/tasks \\\n"
        '  -H "Content-Type: application/json" \\\n'
        '  -d \'{"title":"Learn Docker"}\'\n'
        "curl http://localhost:8000/api/tasks"
    )
    + out(
        '{"status":"ok","version":"1.0.0"}\n'
        '{"database":"ok","status":"ready"}\n'
        '{"created_at":"2026-12-12T10:55:23.363379","done":false,"id":1,"title":"Learn Docker"}\n'
        '{"tasks":[{"created_at":"2026-12-12T10:55:23.363379","done":false,"id":1,"title":"Learn Docker"}]}'
    )
    + note(
        "<code>/health</code> says the process is up. <code>/ready</code> says the database "
        "answers. The POST creates a real row, and the GET proves it was stored."
    ),
)

slide(
    "step",
    "15",
    "Prove it is not running as root",
    cmd(
        "docker exec taskflow whoami\n"
        "docker inspect --format '{{.Config.User}}' taskflow:1.0.0"
    )
    + out("taskflow\ntaskflow")
    + callout(
        "good",
        "This is a marked checkpoint.",
        "Two lines, both <code>taskflow</code>. If you see <code>root</code>, the "
        "<code>USER taskflow</code> line is missing or in the wrong stage of the Dockerfile.",
    ),
)

slide(
    "step",
    "15",
    "Read the logs, then stop and remove the container",
    cmd("docker logs taskflow\ndocker stop taskflow\ndocker rm taskflow")
    + out(
        "[2026-12-12 10:55:20 +0000] [1] [INFO] Starting gunicorn 23.0.0\n"
        "[2026-12-12 10:55:20 +0000] [1] [INFO] Listening at: http://0.0.0.0:8000\n"
        "[2026-12-12 10:55:23 +0000] [8] [INFO] Booting worker with pid: 8\n"
        "127.0.0.1 - - \"GET /health HTTP/1.1\" 200 34\n"
        "127.0.0.1 - - \"POST /api/tasks HTTP/1.1\" 201 102\n"
        "\n"
        "taskflow\n"
        "taskflow"
    ),
)

slide(
    "checkpoint",
    "15",
    "Checkpoint 15 &mdash; before you move on",
    checks(
        [
            "Image <code>taskflow:1.0.0</code> exists.",
            "The container becomes <code>healthy</code>.",
            "<code>/health</code>, <code>/ready</code> and <code>POST /api/tasks</code> work.",
            "<code>whoami</code> inside the container is <code>taskflow</code>, not <code>root</code>.",
        ]
    )
    + callout(
        "good",
        "Practice task (10 minutes)",
        "Add a <code>GET /api/info</code> endpoint that returns "
        "<code>{\"name\":\"TaskFlow\",\"version\":\"1.0.0\"}</code> and one pytest test for it. "
        "Rebuild the image and prove it works inside the container. The tested solution returns "
        "that exact JSON and the suite grows from 7 to 8 tests.",
    ),
)

# ---------------------------------------------------------------------------
# Practical 16
# ---------------------------------------------------------------------------
slide(
    "section",
    "16",
    "Practical 16 &mdash; Tag, push and pull from Docker Hub",
    "<p><strong>Goal:</strong> publish the image so EC2, Kubernetes or a classmate can pull it "
    "without your laptop.</p>"
    "<p><strong>Time:</strong> 25 minutes &middot; <strong>Needs:</strong> Docker Hub login &middot; "
    "<strong>Deliverable:</strong> the image visible on hub.docker.com.</p>",
)

slide(
    "step",
    "16",
    "Create the repository in Docker Hub",
    note(
        "In the browser: <strong>hub.docker.com</strong> &rarr; <strong>Create repository</strong> "
        "&rarr; name <code>taskflow</code> &rarr; visibility <strong>Public</strong> &rarr; "
        "<strong>Create</strong>."
    )
    + table(
        ["Field", "Value", "Why"],
        [
            ["Name", "<code>taskflow</code>", "Becomes <code>YOUR_USER/taskflow</code>"],
            ["Visibility", "Public", "Free accounts can pull public images without a login"],
            ["Description", "TaskFlow DevOps capstone", "Optional, but makes the page look real"],
        ],
    )
    + callout(
        "tip",
        "Write your username on paper now.",
        "Every later command uses <code>YOUR_DOCKERHUB_USER</code>. If you mistype it, you push "
        "to a repository that does not exist and get <code>denied: requested access to the "
        "resource is denied</code>.",
    ),
)

slide(
    "step",
    "16",
    "Log in and tag the image",
    cmd(
        "docker login\n"
        "docker tag taskflow:1.0.0 YOUR_DOCKERHUB_USER/taskflow:1.0.0\n"
        "docker image ls | grep taskflow"
    )
    + note(
        "Use a <strong>Personal Access Token</strong> as the password if Docker Hub asks, not your "
        "account password."
    )
    + out(
        "Login Succeeded\n"
        "\n"
        "REPOSITORY                        TAG       IMAGE ID       CREATED         SIZE\n"
        "taskflow                          1.0.0     3c9a1e5f2b7d   5 minutes ago   301MB\n"
        "YOUR_DOCKERHUB_USER/taskflow      1.0.0     3c9a1e5f2b7d   5 minutes ago   301MB"
    )
    + note(
        "Two names, <strong>one</strong> image ID. A tag is just a label pointing at the same image."
    ),
)

slide(
    "step",
    "16",
    "Push it",
    cmd("docker push YOUR_DOCKERHUB_USER/taskflow:1.0.0")
    + out(
        "The push refers to repository [docker.io/YOUR_DOCKERHUB_USER/taskflow]\n"
        "5f70bf18a086: Pushed\n"
        "2c697fc2a2c0: Pushed\n"
        "9c265ea9a7f9: Pushed\n"
        "1.0.0: digest: sha256:6d0be18a5506cbce5bce2bf4a3a25e4599f93bb3db428fadaefb49a59429da2f size: 856"
    )
    + note(
        "Refresh the Docker Hub page. You should see the tag <code>1.0.0</code> and a compressed "
        "size, usually under 120 MB."
    )
    + callout(
        "warn",
        "toomanyrequests?",
        "Free accounts have pull limits. Wait a few minutes, or keep using the local image for the "
        "rest of the lab. The push still worked.",
    ),
)

slide(
    "step",
    "16",
    "Delete the local copy and pull it back",
    cmd(
        "docker rmi YOUR_DOCKERHUB_USER/taskflow:1.0.0\n"
        "docker pull YOUR_DOCKERHUB_USER/taskflow:1.0.0\n"
        "docker run -d --name taskflow-hub -p 8000:8000 YOUR_DOCKERHUB_USER/taskflow:1.0.0\n"
        "curl http://localhost:8000/health\n"
        "docker rm -f taskflow-hub"
    )
    + out(
        "Untagged: YOUR_DOCKERHUB_USER/taskflow:1.0.0\n"
        "\n"
        "1.0.0: Pulling from YOUR_DOCKERHUB_USER/taskflow\n"
        "Digest: sha256:6d0be18a5506cbce5bce2bf4a3a25e4599f93bb3db428fadaefb49a59429da2f\n"
        "Status: Downloaded newer image for YOUR_DOCKERHUB_USER/taskflow:1.0.0\n"
        "\n"
        '{"status":"ok","version":"1.0.0"}\n'
        "\n"
        "taskflow-hub"
    )
    + callout(
        "good",
        "This is the real test.",
        "Deleting the local tag and pulling it back proves the registry has a complete copy. "
        "Practical 21 pulls exactly this image onto EC2.",
    ),
)

slide(
    "checkpoint",
    "16",
    "Checkpoint 16 &mdash; before you move on",
    checks(
        [
            "Docker Hub shows <code>YOUR_USER/taskflow:1.0.0</code>.",
            "<code>docker pull</code> works after deleting the local tag.",
            "You can explain the difference between an image and a container.",
        ]
    )
    + callout(
        "good",
        "Practice task (5 minutes)",
        "Add a <code>latest</code> tag as well, push both, then explain why production should "
        "deploy the version tag instead of <code>latest</code>.",
    ),
)

# ---------------------------------------------------------------------------
# Practical 17
# ---------------------------------------------------------------------------
slide(
    "section",
    "17",
    "Practical 17 &mdash; Docker Compose: web + PostgreSQL (milestone)",
    "<p><strong>Goal:</strong> run the complete mini-project &mdash; web application plus a real "
    "PostgreSQL database &mdash; with one command, and prove the data survives a restart.</p>"
    "<p><strong>Time:</strong> 35 minutes &middot; <strong>Deliverable:</strong> both containers "
    "healthy and the task still there after <code>restart web</code>.</p>",
)

slide(
    "step",
    "17",
    "Read the Compose file",
    cmd("cd ~/taskflow-devops\ncat compose.yaml")
    + table(
        ["Service", "Image", "Port", "Why"],
        [
            ["<code>web</code>", "built from <code>app/Dockerfile</code>", "8000", "The Flask app"],
            ["<code>db</code>", "<code>postgres:16-alpine</code>", "internal 5432", "Stores tasks"],
            ["<code>adminer</code> <span class=\"dim\">(profile tools)</span>", "<code>adminer:4</code>", "8080", "Database UI, off by default"],
        ],
    )
    + note(
        "Find three details: <code>depends_on: condition: service_healthy</code>, the named "
        "volume <code>taskflow-db</code>, and the healthchecks. Those three make the stack start "
        "in the right order and survive restarts."
    ),
)

slide(
    "step",
    "17",
    "Create your local .env",
    cmd("cp .env.example .env")
    + out(
        "POSTGRES_DB=taskflow\n"
        "POSTGRES_USER=taskflow\n"
        "POSTGRES_PASSWORD=taskflow_dev_password\n"
        "APP_VERSION=1.0.0\n"
        "SECRET_KEY=local-dev-only"
    )
    + callout(
        "warn",
        "Never commit .env.",
        "It is already in <code>.gitignore</code>. In production these values come from a secret "
        "manager, not from a file in Git.",
    ),
)

slide(
    "step",
    "17",
    "Start the stack and check the health",
    cmd("docker compose up -d --build\ndocker compose ps")
    + out(
        "[+] Building 38.4s (16/16) FINISHED\n"
        "[+] Running 3/3\n"
        " ✔ Network taskflow_default    Created\n"
        " ✔ Container taskflow-db-1     Healthy\n"
        " ✔ Container taskflow-web-1    Healthy\n"
        "\n"
        "NAME             IMAGE               SERVICE   STATUS                    PORTS\n"
        "taskflow-db-1    postgres:16-alpine  db        Up 22 seconds (healthy)   5432/tcp\n"
        "taskflow-web-1   taskflow:1.0.0      web       Up 16 seconds (healthy)   0.0.0.0:8000->8000/tcp"
    )
    + callout(
        "warn",
        "The first start takes 30&ndash;60 seconds.",
        "<code>db</code> must pass its healthcheck before <code>web</code> starts. If "
        "<code>web</code> says <code>health: starting</code>, wait and run "
        "<code>docker compose ps</code> again.",
    ),
)

slide(
    "step",
    "17",
    "Run the end-to-end smoke test",
    cmd("./scripts/smoke-test.sh http://localhost:8000")
    + out(
        "Smoke testing http://localhost:8000\n"
        'PASS  GET /health -> {"status":"ok","version":"1.0.0"}\n'
        'PASS  GET /ready -> {"database":"ok","status":"ready"}\n'
        'PASS  POST /api/tasks -> {"created_at":"...","done":false,"id":1,"title":"smoke test task"}\n'
        "PASS  GET /api/tasks contains the new task\n"
        "PASS  GET /metrics exposes counters\n"
        "All checks passed for http://localhost:8000"
    )
    + note(
        "Five checks, five PASS. This one script is what you run after every deployment, on "
        "Compose, on Kubernetes and on EC2."
    ),
)

slide(
    "step",
    "17",
    "Prove PostgreSQL is really storing the data",
    cmd('docker compose exec db psql -U taskflow -d taskflow \\\n'
        '  -c "SELECT id, title, done FROM tasks;"')
    + out(
        " id |      title      | done\n"
        "----+-----------------+------\n"
        "  1 | smoke test task | f\n"
        "(1 row)"
    )
    + cmd("docker compose restart web\nsleep 5\ncurl -s http://localhost:8000/api/tasks")
    + out(
        '{"tasks":[{"created_at":"...","done":false,"id":1,"title":"smoke test task"}]}'
    )
    + callout(
        "good",
        "This is the milestone.",
        "The app is stateless; the database owns the data. Restarting or replacing the web "
        "container does not lose a single task.",
    ),
)

slide(
    "step",
    "17",
    "Optional: open Adminer, then stop the stack",
    cmd("docker compose --profile tools up -d adminer")
    + note(
        "Open <code>http://localhost:8080</code>. System <code>PostgreSQL</code>, Server "
        "<code>db</code>, Username <code>taskflow</code>, Password "
        "<code>taskflow_dev_password</code>, Database <code>taskflow</code>. You should see the "
        "<code>tasks</code> table."
    )
    + cmd("docker compose down          # stop, keep the data\ndocker compose down -v       # stop and DELETE the database")
    + callout(
        "warn",
        "Know which one you are typing.",
        "<code>down</code> keeps the named volume. <code>down -v</code> deletes it, which is what "
        "you want only when you are resetting the lab.",
    ),
)

slide(
    "checkpoint",
    "17",
    "Checkpoint 17 &mdash; before you move on",
    checks(
        [
            "<code>docker compose ps</code> shows <code>db</code> and <code>web</code> healthy.",
            "The smoke test passes all five checks.",
            "<code>psql</code> shows the task created through the API.",
            "Restarting <code>web</code> does not lose data.",
            "You can explain the named volume and <code>depends_on: service_healthy</code>.",
        ]
    )
    + callout(
        "good",
        "Session 1 is done.",
        "Screenshot the TaskFlow page with at least one task, plus <code>docker compose ps</code> "
        "with both containers healthy. That is the main outcome of the first four hours.",
    ),
)

# ---------------------------------------------------------------------------
# Practical 18
# ---------------------------------------------------------------------------
slide(
    "section",
    "18",
    "Practical 18 &mdash; GitHub Actions: first pipeline, break it, fix it",
    "<p><strong>Goal:</strong> push the project to GitHub, watch CI run lint + tests + Docker "
    "build, break a test on purpose, see the red X, then fix it and get green.</p>"
    "<p><strong>Time:</strong> 50 minutes &middot; <strong>Deliverable:</strong> a red run and a "
    "green run, screenshotted.</p>"
    + callout(
        "tip",
        "CI means a fresh machine tests your code.",
        "If it passes there, you have evidence the code works outside your laptop. That is why the "
        "green badge matters.",
    ),
)

slide(
    "step",
    "18",
    "Create the GitHub repository",
    note(
        "In the browser: <strong>github.com/new</strong> &rarr; name <code>taskflow-devops</code> "
        "&rarr; Public or Private &rarr; <strong>do not</strong> add a README, "
        "<code>.gitignore</code> or licence &rarr; <strong>Create repository</strong>."
    )
    + table(
        ["Setting", "Value", "Why"],
        [
            ["Repository name", "<code>taskflow-devops</code>", "Matches the folder name"],
            ["Initialise with README", "<strong>No</strong>", "The project already has one; a second causes a merge conflict"],
            ["Add .gitignore", "<strong>No</strong>", "The project already has one"],
            ["Visibility", "Public or Private", "Private needs the token to have <code>repo</code> scope"],
        ],
    ),
)

slide(
    "step",
    "18",
    "Connect and push your local repository",
    cmd(
        "cd ~/taskflow-devops\n"
        "git remote add origin https://github.com/YOUR_GITHUB_USER/taskflow-devops.git\n"
        "git branch -M main\n"
        "git push -u origin main"
    )
    + out(
        "Enumerating objects: 96, done.\n"
        "Counting objects: 100% (96/96), done.\n"
        "Delta compression using up to 8 threads\n"
        "Compressing objects: 100% (78/78), done.\n"
        "Writing objects: 100% (96/96), 82.41 KiB | 4.12 MiB/s, done.\n"
        "To https://github.com/YOUR_GITHUB_USER/taskflow-devops.git\n"
        " * [new branch]      main -> main\n"
        "branch 'main' set up to track 'origin/main'."
    )
    + callout(
        "warn",
        "GitHub no longer accepts your account password.",
        "Create a Personal Access Token: Settings &rarr; Developer settings &rarr; Personal access "
        "tokens &rarr; Tokens (classic) &rarr; Generate new token. Scope <code>repo</code>, expiry "
        "7 days. Paste the token as the password. Never put it in a file.",
    ),
)

slide(
    "step",
    "18",
    "Watch the pipeline run",
    note(
        "In the browser: your repository &rarr; <strong>Actions</strong> tab &rarr; the latest "
        "<strong>CI</strong> run."
    )
    + out(
        "CI  #1  feat: initial commit\n"
        "\n"
        "Lint and test (Python 3.11)   ✓  1m 12s\n"
        "Lint and test (Python 3.12)   ✓  1m 18s\n"
        "Build image and smoke test    ✓  1m 41s"
    )
    + note(
        "Open the <code>docker-build</code> log and find the step that curls <code>/health</code> "
        "and posts a task. That is a real container being tested, not a mock."
    ),
)

slide(
    "step",
    "18",
    "Break the build on purpose",
    note(
        "Open <code>app/tests/test_app.py</code> and change one assertion from "
        "<code>\"version\": \"test\"</code> to <code>\"version\": \"BROKEN\"</code>."
    )
    + cmd(
        "git add app/tests/test_app.py\n"
        'git commit -m "test: deliberately break the health assertion"\n'
        "git push"
    )
    + out(
        "[main 4b7e2c1] test: deliberately break the health assertion\n"
        " 1 file changed, 1 insertion(+), 1 deletion(-)\n"
        "To https://github.com/YOUR_GITHUB_USER/taskflow-devops.git\n"
        "   1a2b3c4..4b7e2c1  main -> main"
    )
    + note(
        "Wait about a minute, then open Actions. The <code>lint-and-test</code> job turns "
        "<strong>red</strong>. Read the failure: pytest shows the expected and the actual "
        "dictionary."
    ),
)

slide(
    "step",
    "18",
    "Fix it and get back to green",
    cmd(
        "git add app/tests/test_app.py\n"
        'git commit -m "test: restore the health assertion"\n'
        "git push"
    )
    + out(
        "[main 7c9d4e2] test: restore the health assertion\n"
        " 1 file changed, 1 insertion(+), 1 deletion(-)\n"
        "To https://github.com/YOUR_GITHUB_USER/taskflow-devops.git\n"
        "   4b7e2c1..7c9d4e2  main -> main"
    )
    + out(
        "CI  #3  test: restore the health assertion\n"
        "\n"
        "Lint and test (Python 3.11)   ✓\n"
        "Lint and test (Python 3.12)   ✓\n"
        "Build image and smoke test    ✓",
        label="Actions after about two minutes",
    )
)

slide(
    "checkpoint",
    "18",
    "Checkpoint 18 &mdash; before you move on",
    checks(
        [
            "The repository exists and contains <code>.github/workflows/ci.yml</code>.",
            "A green CI run with both Python versions and the Docker build.",
            "A red run caused by your deliberate test change.",
            "A final green run after the fix.",
            "You can explain what a runner, job, step and trigger are.",
        ]
    )
    + callout(
        "good",
        "Practice task (15 minutes)",
        "Add a step that uploads the pytest output as an artifact, and add pip caching if it is "
        "missing. Push and download the artifact from the Actions run.",
    ),
)

# ---------------------------------------------------------------------------
# Practical 19
# ---------------------------------------------------------------------------
slide(
    "section",
    "19",
    "Practical 19 &mdash; DevSecOps: Trivy + Gitleaks",
    "<p><strong>Goal:</strong> find vulnerabilities in the image, find a leaked secret in a scratch "
    "file, fix both, and read the security workflow that runs on every push.</p>"
    "<p><strong>Time:</strong> 30 minutes &middot; <strong>Deliverable:</strong> a Trivy report and "
    "one caught fake key.</p>"
    + callout(
        "tip",
        "Shift left.",
        "Security checks run early, automatically, on every change &mdash; not in a yearly audit.",
    ),
)

slide(
    "step",
    "19",
    "Scan the image with Trivy",
    cmd("cd ~/taskflow-devops\ntrivy image --severity HIGH,CRITICAL --ignore-unfixed taskflow:1.0.0")
    + out(
        "2026-12-12T10:58:00Z  INFO  Vulnerability scanning is enabled\n"
        "2026-12-12T10:58:01Z  INFO  Detected OS  debian 12.5\n"
        "2026-12-12T10:58:01Z  INFO  [debian] Detecting vulnerabilities...\n"
        "\n"
        "taskflow:1.0.0 (debian 12.5)\n"
        "============================\n"
        "Total: 0 (HIGH: 0, CRITICAL: 0)\n"
        "\n"
        "2026-12-12T10:58:02Z  INFO  Table result includes only package scan results."
    )
    + note(
        "The Dockerfile already runs <code>apt-get upgrade -y</code>, so the expected result is "
        "<strong>0 HIGH, 0 CRITICAL</strong>. If you see findings, rebuild after "
        "<code>docker pull python:3.12-slim</code>."
    ),
)

slide(
    "step",
    "19",
    "No Trivy installed? Run it from a container",
    cmd(
        "docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \\\n"
        "  -v trivy-cache:/root/.cache/trivy aquasec/trivy:latest \\\n"
        "  image --severity HIGH,CRITICAL --ignore-unfixed taskflow:1.0.0"
    )
    + note(
        "The Docker socket lets Trivy inspect local images. The named cache volume stops it from "
        "downloading the ~50 MB vulnerability database on every run."
    )
    + callout(
        "tip",
        "Record one row in your journal.",
        "Library, CVE, severity, installed version, fixed version. In this image there are no "
        "HIGH/CRITICAL rows, so write <em>none found</em> and attach the table.",
    ),
)

slide(
    "step",
    "19",
    "Plant a fake secret and catch it with Gitleaks",
    cmd(
        "mkdir -p /tmp/leak-demo && cd /tmp/leak-demo\n"
        "cat > app.env <<'EOF'\n"
        "AWS_ACCESS_KEY_ID = 'AKIAZ7Q2W5X8B3N6M4P1R'\n"
        "AWS_SECRET_ACCESS_KEY = 'kR8vN2xQ5wT9yL3mB7cF1jH6pD4sG0aE2uI5oK8'\n"
        "EOF\n"
        "\n"
        "gitleaks detect --source . --no-git -v"
    )
    + out(
        "Finding:     AWS_ACCESS_KEY_ID = 'AKIAZ7Q2W5X8B3N6M4P1R'\n"
        "Secret:      AKIAZ7Q2W5X8B3N6M4P1R\n"
        "RuleID:      generic-api-key\n"
        "Entropy:     4.12\n"
        "File:        app.env\n"
        "Line:        1\n"
        "\n"
        "leaks found: 1"
    )
    + callout(
        "good",
        "Exit code 1 is correct here.",
        "The scanner found something. The key is fake, but it has the shape of a real one, which "
        "is exactly what the rule detects.",
    ),
)

slide(
    "step",
    "19",
    "Delete the fake key and scan the real repository",
    cmd(
        "cd /tmp && rm -rf leak-demo\n"
        "cd ~/taskflow-devops\n"
        "gitleaks detect --source . --no-git -v"
    )
    + out(
        "    ○\n"
        "    │╲\n"
        "    ○ ○\n"
        "    ○ ░\n"
        "    ░    gitleaks\n"
        "\n"
        "Finding:     none\n"
        "\n"
        "no leaks found"
    )
    + callout(
        "warn",
        "If you ever find a real secret,",
        "deleting the file is not enough &mdash; it stays in Git history. Revoke the key "
        "immediately, then rotate the credential or rewrite history. The lab uses fake values only.",
    ),
)

slide(
    "step",
    "19",
    "Read the security workflow",
    cmd("cat .github/workflows/security.yml")
    + out(
        "name: DevSecOps\n"
        "\n"
        "on:\n"
        "  push:\n"
        "    branches: [main]\n"
        "  pull_request:\n"
        "\n"
        "jobs:\n"
        "  secret-scan:      # Gitleaks\n"
        "  filesystem-scan:  # Trivy fs\n"
        "  image-scan:       # Trivy image\n"
        "    ..."
    )
    + note(
        "Three jobs: <code>secret-scan</code>, <code>filesystem-scan</code> and "
        "<code>image-scan</code>. Open <strong>Actions &rarr; DevSecOps</strong> on GitHub and read "
        "the tables. The workflow starts with <code>exit-code: \"0\"</code> so you see the report "
        "without a red build."
    ),
)

slide(
    "checkpoint",
    "19",
    "Checkpoint 19 &mdash; before you move on",
    checks(
        [
            "Trivy report recorded (library, CVE, severity).",
            "Gitleaks found the fake secret and you can name the rule (<code>generic-api-key</code>).",
            "Gitleaks finds nothing in the real repository.",
            "You can explain why deleting a leaked file is not enough.",
        ]
    )
    + callout(
        "good",
        "Practice task (10 minutes)",
        "Change the Trivy step to fail the build on CRITICAL findings (<code>exit-code: \"1\"</code>), "
        "and add a Gitleaks pre-commit hook. Test the hook with the fake key, then remove it.",
    ),
)

# ---------------------------------------------------------------------------
# Practical 20
# ---------------------------------------------------------------------------
slide(
    "section",
    "20",
    "Practical 20 &mdash; Kubernetes on minikube",
    "<p><strong>Goal:</strong> run TaskFlow with a Pod, a Deployment (2 replicas), a Service, a "
    "ConfigMap, a Secret and PostgreSQL, then inspect each object with <code>kubectl</code>.</p>"
    "<p><strong>Time:</strong> 60 minutes &middot; <strong>Needs:</strong> 4 GB free RAM &middot; "
    "<strong>Deliverable:</strong> 2 web replicas Running and a self-healed Pod.</p>"
    + callout(
        "tip",
        "Declare the desired state.",
        "You write <code>replicas: 2</code>; the cluster keeps working until two Pods exist. A "
        "Deployment replaces dead Pods; a Service gives them one stable address.",
    ),
)

slide(
    "step",
    "20",
    "Start the cluster",
    cmd("minikube start --driver=docker --cpus=2 --memory=3500\nkubectl get nodes")
    + out(
        "😄  minikube v1.37.0 on Ubuntu 22.04 (docker/amd64)\n"
        "✨  Using the docker driver based on existing profile\n"
        "🐳  Preparing Kubernetes v1.34.1 on Docker 28.5.2 ...\n"
        "🔎  Verifying Kubernetes components...\n"
        "🏄  Done! kubectl is now configured to use \"minikube\" cluster\n"
        "\n"
        "NAME       STATUS   ROLES           AGE   VERSION\n"
        "minikube   Ready    control-plane   41s   v1.34.1"
    )
    + callout(
        "warn",
        "minikube start hangs or the node never becomes Ready?",
        "Docker Desktop needs about 4 GB. Increase memory in Settings &rarr; Resources, restart "
        "Docker, then <code>minikube delete</code> and start again.",
    ),
)

slide(
    "step",
    "20",
    "Load your local image into minikube",
    cmd("minikube image load taskflow:1.0.0\nminikube image ls | grep taskflow")
    + out(
        "docker.io/library/taskflow:1.0.0"
    )
    + note(
        "minikube has its own image store, separate from Docker Desktop. Loading the image here is "
        "what prevents <code>ImagePullBackOff</code> later."
    )
    + callout(
        "tip",
        "The name must match kustomization.yaml.",
        "It rewrites the Deployment image, and its default is <code>taskflow:1.0.0</code> &mdash; the "
        "name you just loaded. If you change <code>newName</code> to your Docker Hub user, load "
        "that name instead.",
    ),
)

slide(
    "step",
    "20",
    "Apply the manifests",
    cmd("cd ~/taskflow-devops\nkubectl apply -k k8s/")
    + out(
        "namespace/taskflow created\n"
        "configmap/taskflow-config created\n"
        "secret/taskflow-secret created\n"
        "persistentvolumeclaim/taskflow-db-data created\n"
        "deployment.apps/taskflow-db created\n"
        "service/taskflow-db created\n"
        "deployment.apps/taskflow-web created\n"
        "service/taskflow-web created\n"
        "pod/taskflow-pod created"
    )
    + callout(
        "warn",
        "Use -k, not -f.",
        "<code>kubectl apply -f k8s/</code> fails because the folder contains a "
        "<code>kustomization.yaml</code>. <code>-k</code> means <em>kustomize this directory</em>.",
    ),
)

slide(
    "step",
    "20",
    "Wait for the rollout and inspect the objects",
    cmd(
        "kubectl get all -n taskflow\n"
        "kubectl rollout status deployment/taskflow-web -n taskflow --timeout=180s\n"
        "kubectl wait --for=condition=ready pod -l app.kubernetes.io/name=taskflow-db \\\n"
        "  -n taskflow --timeout=180s"
    )
    + out(
        "NAME                                READY   STATUS    RESTARTS   AGE\n"
        "pod/taskflow-db-6b8f9c7d4-2xk9p     1/1     Running   0          64s\n"
        "pod/taskflow-web-7d9c5f8b6-4m2nq    1/1     Running   0          64s\n"
        "pod/taskflow-web-7d9c5f8b6-9p7rs    1/1     Running   0          64s\n"
        "pod/taskflow-pod                    1/1     Running   0          64s\n"
        "\n"
        "NAME                   TYPE       CLUSTER-IP      PORT(S)        AGE\n"
        "service/taskflow-db    ClusterIP  10.101.21.14    5432/TCP       64s\n"
        "service/taskflow-web   NodePort   10.110.4.82     80:30080/TCP   64s\n"
        "\n"
        "deployment.apps/taskflow-web successfully rolled out\n"
        "pod/taskflow-db-6b8f9c7d4-2xk9p condition met"
    ),
)

slide(
    "step",
    "20",
    "Look inside the objects",
    cmd(
        "kubectl describe deployment taskflow-web -n taskflow\n"
        "kubectl describe pod taskflow-pod -n taskflow\n"
        "kubectl logs -n taskflow deployment/taskflow-web --tail=20"
    )
    + table(
        ["Object", "What to point at"],
        [
            ["Deployment", "<code>Replicas: 2 desired | 2 updated | 2 total | 2 available</code>"],
            ["ConfigMap", "<code>DB_HOST=taskflow-db</code>, <code>APP_VERSION=1.0.0</code>"],
            ["Secret", "<code>DB_PASSWORD</code>, <code>SECRET_KEY</code> (values hidden)"],
            ["Service", "<code>Type: NodePort</code>, <code>Port: 80/TCP</code>, <code>NodePort: 30080</code>"],
            ["Pod", "Labels, image, readiness probe"],
        ],
    ),
)

slide(
    "step",
    "20",
    "Open TaskFlow and prove the data is in PostgreSQL",
    cmd("kubectl port-forward -n taskflow svc/taskflow-web 8081:80")
    + note(
        "Leave this terminal running. Open <code>http://localhost:8081</code>, add a task, then use "
        "a second terminal for the database query."
    )
    + cmd(
        "kubectl exec -n taskflow deploy/taskflow-db -- \\\n"
        '  psql -U taskflow -d taskflow -c "SELECT id, title FROM tasks;"'
    )
    + out(
        " id |     title\n"
        "----+----------------\n"
        "  1 | From Kubernetes\n"
        "(1 row)"
    ),
)

slide(
    "step",
    "20",
    "Prove self-healing, then clean up",
    cmd("kubectl delete pod -n taskflow -l app.kubernetes.io/name=taskflow-web\nkubectl get pods -n taskflow -w")
    + out(
        "pod \"taskflow-web-7d9c5f8b6-4m2nq\" deleted\n"
        "\n"
        "NAME                            READY   STATUS    RESTARTS   AGE\n"
        "taskflow-web-7d9c5f8b6-9p7rs    1/1     Running   0          3m\n"
        "taskflow-web-7d9c5f8b6-k2w8t    1/1     Running   0          4s"
    )
    + note("The Deployment created a replacement immediately. Press <kbd>Ctrl+C</kbd>.")
    + cmd("kubectl delete -k k8s/\nminikube stop")
    + out(
        "namespace \"taskflow\" deleted\n"
        "configmap \"taskflow-config\" deleted\n"
        "secret \"taskflow-secret\" deleted\n"
        "...\n"
        "✋  Stopping node \"minikube\" ...\n"
        "🛑  Powering off \"minikube\" ...\n"
        "✅  Done."
    ),
)

slide(
    "checkpoint",
    "20",
    "Checkpoint 20 &mdash; before you move on",
    checks(
        [
            "<code>kubectl get nodes</code> shows <code>Ready</code>.",
            "Two web replicas and one database Pod are Running.",
            "The ConfigMap and Secret exist and are used by the Pods.",
            "The NodePort Service is reachable through <code>port-forward</code>.",
            "Deleting a web Pod creates a replacement.",
            "You can explain Pod vs Deployment vs Service.",
        ]
    )
    + callout(
        "good",
        "Practice task (15 minutes)",
        "Add CPU/memory requests and limits to the web container, add a HorizontalPodAutoscaler "
        "(min 2, max 5, CPU 70%), and validate it with "
        "<code>kubectl apply --dry-run=client -f hpa.yaml</code>.",
    ),
)

# ---------------------------------------------------------------------------
# Practical 21
# ---------------------------------------------------------------------------
slide(
    "section",
    "21",
    "Practical 21 &mdash; Deploy the container on AWS EC2",
    "<p><strong>Goal:</strong> run your image on a real EC2 instance and open TaskFlow from the "
    "public IP, then destroy everything. You do it the automated way, then optionally by hand.</p>"
    "<p><strong>Time:</strong> 50 minutes &middot; <strong>Cost:</strong> about one cent &middot; "
    "<strong>Deliverable:</strong> the URL in the browser and <code>7 destroyed</code>.</p>"
    + callout(
        "danger",
        "Two tracks, same result.",
        "<strong>Track A</strong> (Terraform + cloud-init) is the tested path and what real teams "
        "do. <strong>Track B</strong> (console + SSH) is optional and shows what the automation "
        "replaced. Do Track A first.",
    ),
)

slide(
    "step",
    "21",
    "Confirm the account and region one more time",
    cmd("aws sts get-caller-identity\naws configure get region")
    + out(
        '{\n'
        '    "UserId": "AIDAXXXXXXXXXXXXXXXXX",\n'
        '    "Account": "123456789012",\n'
        '    "Arn": "arn:aws:iam::123456789012:user/devops-student"\n'
        '}\n'
        "us-east-1"
    )
    + callout(
        "warn",
        "Your CLI region and your Terraform region must match.",
        "Terraform uses <code>aws_region</code> from <code>terraform.tfvars</code>; the AWS CLI "
        "uses its own configured region. If they differ, <code>aws s3 ls</code> looks in the "
        "wrong place and you think the bucket vanished.",
    ),
)

slide(
    "step",
    "21",
    "Point Terraform at your image",
    note(
        "Open <code>terraform/terraform.tfvars</code> and change three lines. "
        "Leave <code>ami_id</code> empty: Terraform looks up the latest Ubuntu 22.04 AMI for your "
        "region automatically."
    )
    + out(
        "enable_ec2 = true\n"
        'app_image  = "YOUR_DOCKERHUB_USER/taskflow:1.0.0"   # from Practical 16\n'
        'key_name   = ""                                      # empty = no SSH, URL still works\n'
        'ami_id     = ""                                      # empty = auto-select Ubuntu 22.04\n'
        "enable_ssm = false                                   # true adds an IAM role (needs IAM write)",
        label="terraform.tfvars",
    )
    + callout(
        "tip",
        "Why key_name can stay empty.",
        "cloud-init installs Docker and starts the container without any login. You only need a "
        "key pair to SSH in and look around. Track B shows that.",
    ),
)

slide(
    "step",
    "21",
    "Plan: expect seven resources",
    cmd("cd ~/taskflow-devops/terraform\nterraform plan")
    + out(
        "Terraform will perform the following actions:\n"
        "\n"
        "  # aws_instance.app[0] will be created\n"
        "  + resource \"aws_instance\" \"app\" {\n"
        "      + ami           = \"ami-0c7217cdde317cfec\"\n"
        "      + instance_type = \"t3.micro\"\n"
        "      + user_data     = (known after apply)\n"
        "      ...\n"
        "    }\n"
        "\n"
        "Plan: 7 to add, 0 to change, 0 to destroy."
    )
    + callout(
        "warn",
        "If apply fails immediately with \u201cPush the image first\u201d,",
        "the precondition caught the placeholder <code>YOUR_DOCKERHUB_USER</code>. Fix "
        "<code>app_image</code>; the check exists so you do not wait three minutes for a "
        "guaranteed failure.",
    ),
)

slide(
    "step",
    "21",
    "Apply and read the outputs",
    cmd("terraform apply")
    + note("Type <code>yes</code>. The instance is created in about 15 seconds.")
    + out(
        "aws_security_group.taskflow: Creation complete after 3s\n"
        "aws_s3_bucket.artifacts: Creation complete after 3s\n"
        "aws_instance.app[0]: Creation complete after 13s\n"
        "\n"
        "Apply complete! Resources: 7 added, 0 changed, 0 destroyed.\n"
        "\n"
        "Outputs:\n"
        "\n"
        'app_health_url     = "http://13.232.145.189/health"\n'
        'app_url            = "http://13.232.145.189"\n'
        'bucket_arn         = "arn:aws:s3:::taskflow-dev-artifacts-xxxxxxxx"\n'
        'bucket_name        = "taskflow-dev-artifacts-xxxxxxxx"\n'
        'instance_public_ip = "13.232.145.189"\n'
        'security_group_id  = "sg-0123456789abcdef0"\n'
        "ssh_command        = null"
    ),
)

slide(
    "step",
    "21",
    "The app is not ready yet: wait for it",
    note(
        "<code>apply</code> returns as soon as AWS creates the instance. cloud-init still has to "
        "install Docker, pull your image and start the container. That takes 2&ndash;4 minutes."
    )
    + cmd(
        'cd ~/taskflow-devops\n'
        './scripts/wait-for-app.sh "$(cd terraform && terraform output -raw app_url)" 600'
    )
    + out(
        "Waiting up to 600s for http://13.232.145.189/health\n"
        "...........\n"
        "PASS: http://13.232.145.189 is live\n"
        '{"status":"ok","version":"1.0.0"}'
    )
    + callout(
        "warn",
        "Do not refresh the browser for five minutes.",
        "An empty page right after <code>apply</code> is normal. The dots are five-second polls; a "
        "fresh instance usually answers after 8&ndash;20 of them.",
    ),
)

slide(
    "step",
    "21",
    "Open it and prove it works",
    note(
        "Open the <code>app_url</code> in your browser. You should see the TaskFlow page, add a "
        "task, and see it in the list. Take a screenshot that shows the URL bar."
    )
    + cmd(
        'URL=$(cd terraform && terraform output -raw app_url)\n'
        'curl -s "$URL/health"\n'
        'curl -s "$URL/ready"\n'
        'curl -s -X POST "$URL/api/tasks" \\\n'
        '  -H "Content-Type: application/json" \\\n'
        '  -d \'{"title":"Deployed on EC2"}\'\n'
        'curl -s "$URL/api/tasks"'
    )
    + out(
        '{"status":"ok","version":"1.0.0"}\n'
        '{"database":"ok","status":"ready"}\n'
        '{"created_at":"2026-12-12T10:55:23.363379","done":false,"id":1,"title":"Deployed on EC2"}\n'
        '{"tasks":[{"created_at":"...","done":false,"id":1,"title":"Deployed on EC2"}]}'
    ),
)

slide(
    "step",
    "21",
    "Optional: look inside the instance over SSH",
    note(
        "Only if you set <code>key_name</code> to a key pair you own. Create one in "
        "<strong>EC2 &rarr; Key Pairs</strong>, save the <code>.pem</code>, then "
        "<code>chmod 400</code> it."
    )
    + cmd(
        'ssh -i ~/.ssh/taskflow-key.pem ubuntu@$(cd terraform && \\\n' 
        '  terraform output -raw instance_public_ip)\n'
        "sudo docker ps\n"
        "sudo docker exec taskflow whoami\n"
        "sudo docker logs taskflow --tail 20"
    )
    + out(
        "CONTAINER ID   IMAGE                          STATUS                    PORTS                NAMES\n"
        "92324355b22e   YOUR_USER/taskflow:1.0.0       Up 3 minutes (healthy)    0.0.0.0:80->8000/tcp taskflow\n"
        "\n"
        "taskflow\n"
        "\n"
        "[2026-12-12 10:55:31 +0000] \"GET /health HTTP/1.1\" 200 34"
    )
    + callout(
        "good",
        "Two proofs in one command.",
        "The container is <code>healthy</code> and <code>whoami</code> returns "
        "<code>taskflow</code>, not <code>root</code> &mdash; the same non-root guarantee you "
        "tested locally.",
    ),
)

slide(
    "step",
    "21",
    "Destroy now, not later",
    cmd("cd ~/taskflow-devops/terraform\nterraform destroy")
    + note("Type <code>yes</code>.")
    + out(
        "aws_instance.app[0]: Destruction complete after 32s\n"
        "aws_s3_bucket.artifacts: Destruction complete after 1s\n"
        "aws_security_group.taskflow: Destruction complete after 2s\n"
        "\n"
        "Destroy complete! Resources: 7 destroyed."
    )
    + cmd(
        "aws ec2 describe-instances \\\n"
        '  --filters "Name=instance-state-name,Values=running,pending,stopped" \\\n'
        '  --query "Reservations[].Instances[].InstanceId" --output text\n'
        "\n"
        'aws s3 ls | grep taskflow || echo "No taskflow bucket"'
    )
    + out(
        "(no output: no instances)\n"
        "No taskflow bucket"
    )
    + callout(
        "danger",
        "Delete the key pair too.",
        "EC2 &rarr; Key Pairs &rarr; your key &rarr; Delete. A key pair is free, but leaving one "
        "behind is how \u201cleftover resources\u201d habits start.",
    ),
)

slide(
    "checkpoint",
    "21",
    "Checkpoint 21 &mdash; before you finish",
    checks(
        [
            "<code>terraform apply</code> created <strong>7</strong> resources and printed <code>app_url</code>.",
            "<code>wait-for-app.sh</code> printed <strong>PASS</strong> with <code>{\"status\":\"ok\"}</code>.",
            "TaskFlow opened from the public URL and you added a task (screenshot).",
            "<code>docker exec taskflow whoami</code> returns <code>taskflow</code> (if you used SSH).",
            "<code>terraform destroy</code> removed <strong>7</strong> resources.",
            "The key pair is deleted and no instance or bucket remains.",
        ]
    )
    + callout(
        "warn",
        "URL times out but the instance is 2/2 healthy?",
        "Check the VPC route table before you blame the app. In a broken shared account, "
        "<code>0.0.0.0/0</code> can point at a <strong>blackholed</strong> internet gateway. "
        "Use a region whose default VPC is healthy, or create a public subnet.",
    ),
)

# ---------------------------------------------------------------------------
# Finish
# ---------------------------------------------------------------------------
slide(
    "section",
    "Finish",
    "Final demo checklist &mdash; the last 20 minutes",
    "<p>You show five things. Have them open before you are called.</p>"
    + table(
        ["#", "Show", "Evidence"],
        [
            ["1", "`terraform plan` says 6 to add, then `destroy` says 6 destroyed", "Terminal screenshot"],
            ["2", "Ansible second run says `changed=0`", "Terminal screenshot"],
            ["3", "Compose: both containers healthy, task visible in psql", "Browser + terminal"],
            ["4", "A red CI run and a green CI run", "GitHub Actions screenshots"],
            ["5", "TaskFlow on the EC2 public URL, then no running instances", "Browser + terminal"],
        ],
    )
    + callout(
        "tip",
        "Rehearse once.",
        "Open every tab and terminal you need, in order, and click through them. A confident demo "
        "takes four minutes; a disorganised one takes fifteen.",
    ),
)

slide(
    "step",
    "Finish",
    "What to submit",
    table(
        ["Item", "What it is", "Where"],
        [
            ["Journal", "Answers, tables, reflections for Practicals 12&ndash;21", "PDF or Word"],
            ["Evidence pack", "Screenshots named <code>12-*.png</code> &hellip; <code>21-*.png</code>", "Folder or PDF"],
            ["Repository", "Your GitHub URL with green Actions", "Link in the journal"],
            ["Image", "Your Docker Hub URL", "Link in the journal"],
            ["Reflection", "Half a page: what broke, what you fixed, what you would change", "Journal"],
        ],
    )
    + callout(
        "warn",
        "Before you close the laptop:",
        "run <code>docker compose down -v</code>, <code>minikube stop</code>, and confirm "
        "<code>terraform destroy</code> is complete. The lecturer checks the AWS console after the "
        "session; a running instance costs marks and money.",
    ),
)

slide(
    "section",
    "Finish",
    "You shipped it.",
    '<p class="lede">You took one small application through infrastructure as code, configuration '
    "management, containers, a registry, orchestration, CI, security scanning, Kubernetes and a "
    "real cloud deployment &mdash; and you cleaned up after yourself.</p>"
    '<div class="biglist">'
    "<div><b>Keep the manual open</b> for the troubleshooting table and the command cheat sheet.</div>"
    "<div><b>Everything you need to revise</b> is in <code>docs/student-lab-manual.html</code>.</div>"
    "<div><b>Next steps:</b> a real domain and HTTPS, a managed database, a load balancer, autoscaling.</div>"
    "</div>"
    '<div class="cover-meta"><span>Practicals 12&ndash;21 complete</span>'
    '<span><a href="index.html">Back to start</a></span></div>',
)


def main() -> None:
    # number the step slides inside each practical
    counts: dict[str, int] = {}
    for s in SLIDES:
        if s["kind"] == "step":
            counts[s["p"]] = counts.get(s["p"], 0) + 1
    seen: dict[str, int] = {}
    parts: list[str] = []
    for s in SLIDES:
        cls = "slide " + s["kind"]
        attrs = f'data-p="{html.escape(s["p"])}" data-title="{html.escape(s["title"], quote=True)}"'
        kicker = ""
        p = s["p"]
        if s["kind"] == "step":
            seen[p] = seen.get(p, 0) + 1
            kicker = (
                '<div class="kicker">'
                f'<span class="pill">Practical {html.escape(p)}</span>'
                f'<span class="stepno">Step {seen[p]} of {counts[p]}</span>'
                "</div>"
            )
        elif s["kind"] == "section" and p not in ("Start", "Finish"):
            kicker = f'<div class="kicker"><span class="pill">Practical {html.escape(p)}</span></div>'
        elif s["kind"] == "section":
            kicker = '<div class="kicker"><span class="pill setup">Guide</span></div>'
        parts.append(
            f'<section class="{cls}" {attrs}>\n{kicker}\n<h2>{s["title"]}</h2>\n{s["body"]}\n</section>'
        )

    template = (ROOT / "_steps_template.html").read_text(encoding="utf-8")
    assert "<!-- SLIDES -->" in template
    page = template.replace("<!-- SLIDES -->", "\n".join(parts))
    out_path = ROOT / "student-step-by-step.html"
    out_path.write_text(page, encoding="utf-8")
    print(f"built {out_path.name:28} {out_path.stat().st_size / 1024:7.1f} KB  ({len(SLIDES)} slides)")


if __name__ == "__main__":
    main()
