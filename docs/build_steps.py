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
    return (
        '<div class="table-wrap">'
        f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"
        "</div>"
    )


def bullets(items: list[str]) -> str:
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def checks(items: list[str]) -> str:
    return '<ul class="check">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


SLIDES: list[dict] = []


def slide(kind: str, p: str, title: str, body: str = "") -> None:
    SLIDES.append({"kind": kind, "p": p, "title": title, "body": body})


# ---------------------------------------------------------------------------
# The ten parts of the build. The guide is one project, not ten separate
# exercises, so the reader only ever sees these names.
# ---------------------------------------------------------------------------
STAGES = [
    ("plan", "Plan before you build", "Read the infrastructure, then preview it"),
    ("cloud", "Create the cloud resources", "Apply, inspect and destroy"),
    ("configure", "Configure the server", "Ansible, nginx and idempotency"),
    ("container", "Package the application", "A small image that runs as a normal user"),
    ("publish", "Publish the image", "Tag, push and pull from Docker Hub"),
    ("stack", "Run the full stack", "Compose, PostgreSQL and a real task"),
    ("pipeline", "Automate the build", "GitHub Actions on every push"),
    ("secure", "Scan for problems", "Trivy, Gitleaks and a fixed finding"),
    ("cluster", "Run it on Kubernetes", "Deployments, Services and self-healing"),
    ("deploy", "Ship it to AWS", "A public URL, then a clean account"),
]
STAGE_NO = {key: i + 1 for i, (key, _, _) in enumerate(STAGES)}
STAGE_NAME = {key: name for key, name, _ in STAGES}
START_LABEL = {
    "start": "Start here",
    "setup": "Set up your machine",
    "finish": "Finish",
}


def stage_label(key: str) -> str:
    if key in STAGE_NO:
        return f"Part {STAGE_NO[key]} \u00b7 {STAGE_NAME[key]}"
    return START_LABEL.get(key, "Start here")


def chips(items: list[str]) -> str:
    return '<p class="chips">' + "".join(f"<span>{i}</span>" for i in items) + "</p>"


# ---------------------------------------------------------------------------
# Start
# ---------------------------------------------------------------------------
slide(
    "cover",
    "start",
    "TaskFlow: one app, built the way a team would build it",
    '<p class="lede">This is the working notebook for the capstone. You will go from an empty '
    "terminal to a live URL on AWS, one command at a time, and stop to check the output after "
    "every step.</p>"
    '<div class="biglist">'
    "<div><b>What you build:</b> a small task manager with a REST API, a PostgreSQL database and a health check</div>"
    "<div><b>What you practise:</b> Terraform, Ansible, Docker, Compose, GitHub Actions, Trivy, Gitleaks, Kubernetes and EC2</div>"
    "<div><b>What you keep:</b> a public URL, a clean AWS account and screenshots you can explain</div>"
    "</div>"
    '<div class="cover-meta"><span>BCA (Hons) &middot; Semester VIII &middot; 2320103481</span>'
    "<span>DevOps with Cloud Technologies</span>"
    "<span>About eight hours, in two sittings</span>"
    '<span><a href="student-lab-manual.html">Companion lab manual</a></span></div>',
)

slide(
    "section",
    "start",
    "How to use this notebook",
    '<div class="cols">'
    "<div>"
    "<h3>Move at your own pace</h3>"
    + bullets(
        [
            "Click <strong>Next</strong>, or press <kbd>&rarr;</kbd> / <kbd>Space</kbd>.",
            "Press <kbd>&larr;</kbd> to go back one step.",
            "Click <strong>Copy</strong> on a dark block to copy the command.",
            "Press <kbd>O</kbd> to see every step and jump anywhere.",
            "Your place is saved, so you can close the browser and come back.",
        ]
    )
    + "</div><div>"
    "<h3>Two kinds of block</h3>"
    + cmd("docker ps")
    + out(
        "CONTAINER ID   IMAGE            STATUS\n"
        "9f2c1a7b4e10   taskflow:1.0.0   Up 2 minutes (healthy)"
    )
    + "</div></div>"
    + callout(
        "warn",
        "Opening this before the workshop?",
        "Bring the machine ready through <strong>Practical 15</strong>: setup, Terraform and the "
        "built image. Finish the slide called <em>Checkpoint: a healthy, non-root container</em>, "
        "then stop - Practical 16 onwards is done in class. One exception: Practical 13 creates "
        "real AWS resources, so do it at home only if your lecturer has given you an IAM user. It "
        "makes an empty bucket and a security group, no EC2 instance, so it costs effectively "
        "nothing.",
    )
    + callout(
        "tip",
        "Your output will not match word for word.",
        "Container IDs, IP addresses, bucket names and timings are different on every machine. "
        "Read the shape of the output: the same words, the same status, the same kind of number.",
    ),
)

slide(
    "section",
    "start",
    "Before you begin: a 60-second check",
    "<p>You made these accounts earlier in the course. There is nothing new to create here. "
    "Just make sure you can still get into each one.</p>"
    + table(
        ["What", "How you check it", "If it is not ready"],
        [
            ["<strong>Your terminal</strong>", "The <em>Ubuntu</em> app on Windows, <em>Terminal</em> on Ubuntu and macOS", "Windows: install WSL2 with <code>wsl --install -d Ubuntu-24.04</code>"],
            ["<strong>Docker</strong>", "<code>docker run --rm hello-world</code> succeeds", "Start it, or run <code>./scripts/setup.sh</code> to install and start Docker Engine"],
            ["<strong>AWS account</strong>", "<code>aws sts get-caller-identity</code> shows your IAM user", "Ask the lecturer; do not use the root user"],
            ["<strong>Docker Hub</strong>", "You can sign in at hub.docker.com", "Reset the password now, not halfway through the build"],
            ["<strong>GitHub</strong>", "You can sign in and see your repositories", "Reset the password now"],
            ["<strong>Tools</strong>", "<code>./scripts/preflight.sh</code> is all green", "Run <code>./scripts/setup.sh</code> in the next part"],
        ],
    )
    + callout(
        "warn",
        "Do not skip this.",
        "A missing Terraform or Docker install costs 60&ndash;90 minutes of the live session. "
        "The pre-flight script exists to catch it in ten seconds.",
    ),
)

# ---------------------------------------------------------------------------
# Part: setup
# ---------------------------------------------------------------------------
slide(
    "section",
    "setup",
    "Set up your machine",
    '<p class="lede">Get the tools in place before the first build step. If everything is already '
    "installed, this part takes ten minutes. If not, one script does the boring work for you.</p>"
    + chips(["About 30 minutes", "No AWS cost", "You finish with a green pre-flight check"])
    + callout(
        "tip",
        "Why this gets its own part",
        "A missing tool is the most common reason a lab session stalls. Half an hour here saves "
        "an hour of guessing later.",
    ),
)

slide(
    "step",
    "setup",
    "Pick the terminal you will use",
    note(
        "The commands are the same on all three systems. Only the install differs, and the script "
        "a few steps from here does the install for you."
    )
    + table(
        ["Your machine", "Open this", "Docker comes from", "One thing to check"],
        [
            [
                "Windows 11/10 + WSL2",
                "Ubuntu app",
                "Docker Engine (setup.sh) or Docker Desktop",
                "If you use Docker Desktop, turn on WSL integration",
            ],
            [
                "Ubuntu 22.04/24.04",
                "Terminal",
                "Docker Engine (setup.sh)",
                "Log out once after setup adds you to the docker group",
            ],
            [
                "macOS 13+",
                "Terminal",
                "Docker Desktop, or Colima (setup.sh)",
                "Start Docker Desktop, or run <code>colima start</code>",
            ],
        ],
    )
    + callout(
        "tip",
        "Windows, but not sure WSL is installed?",
        "Run <code>wsl --list</code> in PowerShell. If Ubuntu appears, open the Ubuntu app and stay "
        "in that window for the whole build. If it does not, install it with "
        "<code>wsl --install -d Ubuntu-24.04</code>, then come back.",
    ),
)

slide(
    "step",
    "setup",
    "Install Git first",
    note(
        "A fresh Ubuntu or WSL image has no Git, so <code>git clone</code> stops with "
        "<code>Command 'git' not found</code>. <code>setup.sh</code> cannot help yet: it lives "
        "inside the repository you are trying to download. This is the one install you do by hand."
    )
    + cmd(
        "sudo apt update\n"
        "sudo apt install -y git curl\n"
        "git --version"
    )
    + out("git version 2.34.1")
    + callout(
        "tip",
        "On macOS?",
        "Git is already there. Run <code>git --version</code>; if the Xcode Command Line Tools are "
        "missing, macOS offers to install them. With Homebrew: <code>brew install git</code>.",
    )
    + callout(
        "warn",
        "Why is curl in that list too?",
        "A minimal Ubuntu image often ships without <code>curl</code>, and every download in "
        "<code>setup.sh</code> uses it. Installing it now costs one word and avoids a surprise later.",
    ),
)

slide(
    "step",
    "setup",
    "Get the project onto your machine",
    note(
        "The project is public at <code>github.com/madhavkacha/taskflow-devops</code>. Clone it once, then work inside that folder "
        "for the rest of the build. The clone is <strong>read-only for you</strong>: cloning sets <code>origin</code> to the "
        "lecturer's repository, so never run <code>git push</code> until you create your own repository and repoint "
        "<code>origin</code> in the Pipeline section."
    )
    + callout(
        "warn",
        "Do not push to madhavkacha/taskflow-devops.",
        "That repository belongs to the lecturer. Before your first push you will create an empty "
        "<code>taskflow-devops</code> repository under <strong>your own</strong> GitHub account, then run "
        "<code>git remote set-url origin https://github.com/YOUR_GITHUB_USER/taskflow-devops.git</code>. "
        "<code>git remote -v</code> must show <strong>your</strong> username for fetch and push, never "
        "<code>madhavkacha</code>.",
    )
    + cmd(
        "cd ~\n"
        "git clone https://github.com/madhavkacha/taskflow-devops.git\n"
        "cd taskflow-devops\n"
        "chmod +x scripts/*.sh"
    )
    + out(
        "Cloning into 'taskflow-devops'...\n"
        "remote: Enumerating objects: 218, done.\n"
        "remote: Counting objects: 100% (218/218), done.\n"
        "Receiving objects: 100% (218/218), 184.21 KiB | 3.20 MiB/s, done.\n"
        "Resolving deltas: 100% (96/96), done."
    )
    + callout(
        "tip",
        "Already have the folder?",
        "Then skip the clone. Just run <code>cd ~/taskflow-devops</code> and carry on. Do not clone "
        "a second copy over the top of your work.",
    ),
)

slide(
    "step",
    "setup",
    "Install everything with one script",
    note(
        "This is the step that saves the hour. The script checks what is already there and installs "
        "only what is missing: Terraform, the AWS CLI, Ansible, kubectl, minikube, Trivy, Gitleaks, "
        "Docker on Linux, and the Python packages. It also creates <code>.env</code> from the example. "
        "It prints a running status line, so you can always see what it is doing and how far along it is."
    )
    + cmd("./scripts/setup.sh")
    + out(
        "TaskFlow setup\n"
        "==============\n"
        "System : Ubuntu 24.04.1 LTS (x86_64)\n"
        "Folder : /home/you/taskflow-devops\n"
        "Plan   : 8 steps, about 10 minutes on a fresh machine. Ctrl-C is safe; run it again to resume.\n"
        "\n"
        "The script needs sudo for the package installs. You will be asked once.\n"
        "[sudo] password for you:\n"
        "\n"
        "[1/8] Base packages  (0% done, 0m 00s elapsed)\n"
        "  ok    git, curl, unzip, jq, python3 and friends\n"
        "  1/8 done  (12% complete, 0m 11s elapsed)\n"
        "\n"
        "[2/8] Ansible  (12% done, 0m 11s elapsed)\n"
        "  ok    ansible-playbook [core 2.10.8]\n"
        "  2/8 done  (25% complete, 1m 02s elapsed)\n"
        "\n"
        "[3/8] Terraform  (25% done, 1m 02s elapsed)\n"
        "...\n"
        "\n"
        "Progress: 8/8 steps  ·  100%  ·  9m 41s elapsed\n"
        "------------------------------------------------------------------\n"
        "Setup finished. Everything needed is in place. (09:41)\n"
        "\n"
        "Your public IP (needed for terraform.tfvars):\n"
        "  49.36.10.20\n"
        "\n"
        "Next:\n"
        "  1. ./scripts/preflight.sh        check everything in ten seconds\n"
        "  2. aws configure                 paste your IAM user's access key\n"
        "  3. aws sts get-caller-identity   make sure it is not root"
    )
    + callout(
        "tip",
        "What the spinner is telling you",
        "While apt or a download runs, one line updates in place: "
        "<code>| [25%] installing with apt: ansible (42s)</code>. The percentage is how many of "
        "the eight steps are finished; the seconds are time spent on the current command. A fresh "
        "Ubuntu 22.04 machine takes about 10 minutes. Ctrl-C is safe: run it again and it resumes.",
    )
    + callout(
        "tip",
        "Docker is the only piece that differs by system",
        "On Ubuntu and WSL the script installs Docker Engine and starts it, then asks you to open a "
        "new terminal so the docker group applies. On macOS it uses Homebrew and Colima, or Docker "
        "Desktop if you already have it. Everything else is identical. Add "
        "<code>--skip-docker</code> if you manage Docker yourself.",
    )
)

slide(
    "step",
    "setup",
    "Run the pre-flight check",
    note(
        "Ten seconds, one screen. Every line should say <code>[ OK ]</code> before you start the "
        "first part of the build. If the installer added you to the <code>docker</code> group, close "
        "this terminal, open a new one, and run it again &mdash; group changes only apply to a new "
        "login."
    )
    + cmd("./scripts/preflight.sh")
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
        "run <code>./scripts/setup.sh</code> again. It is safe to repeat, and it only installs the "
        "missing piece. Do not start building with a red line on this screen.",
    ),
)

slide(
    "step",
    "setup",
    "Prove Docker is alive",
    note(
        "The script has installed Docker and started it. This command is the proof. If it fails, "
        "run <code>./scripts/setup.sh</code> once more and read the two lines it prints about Docker."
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
        "Ubuntu or WSL: <code>sudo service docker start</code>. If setup just added you to the "
        "docker group, open a new terminal first. Docker Desktop: start it, and on Windows turn on "
        "Settings &rarr; Resources &rarr; WSL Integration. macOS with Colima: <code>colima start</code>.",
    ),
)

slide(
    "step",
    "setup",
    "Confirm the AWS account and region",
    note(
        "Two parts of this build spend real money in your own account. Confirm <em>which</em> "
        "account and <em>which</em> region you are about to use before you create anything."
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
        "stop. The root user can delete the whole account. Run <code>aws configure</code> again "
        "with the IAM user's access key before you go any further.",
    ),
)

slide(
    "step",
    "setup",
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

slide(
    "checkpoint",
    "setup",
    "Checkpoint: you are ready to build",
    checks(
        [
            "Your terminal opens, and <code>docker run --rm hello-world</code> finishes with the whale message.",
            "You are inside <code>~/taskflow-devops</code>.",
            "<code>./scripts/preflight.sh</code> is green from top to bottom.",
            "<code>aws sts get-caller-identity</code> shows your IAM user, not <code>root</code>.",
            "You can sign in to GitHub and Docker Hub.",
        ]
    )
    + callout(
        "good",
        "That is the slow part finished.",
        "From here on, every command changes the project or the cloud, and every part ends with "
        "something you can screenshot.",
    ),
)

# ---------------------------------------------------------------------------
# Part: plan
# ---------------------------------------------------------------------------
slide(
    "section",
    "plan",
    "Plan before you build",
    "<p class=\"lede\">Terraform lets you describe cloud resources in text files and preview every "
    "change before it happens. In this part you read a small project, run <code>init</code> and "
    "<code>plan</code>, and explain what would be created without creating anything.</p>"
    + chips(["About 20 minutes", "No AWS cost", "You finish with a plan you can explain"])
    + callout(
        "tip",
        "The habit worth keeping",
        "Read a plan the way you read a pull request: every line should be something you can "
        "justify to someone else.",
    ),
)

slide(
    "step",
    "plan",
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
    "plan",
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
    "plan",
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
    "plan",
    "Create your own terraform.tfvars",
    cmd(
        "cd ~/taskflow-devops/terraform\n"
        "cp terraform.tfvars.example terraform.tfvars\n"
        "nano terraform.tfvars"
    )
    + note(
        "Change two lines: <code>allowed_ssh_cidr</code> and, if <code>aws configure get region</code> "
        "is not <code>us-east-1</code>, <code>aws_region</code> as well. Save with <kbd>Ctrl+O</kbd>, "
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
        "# Keep this false for now: only the bucket and security group are created.\n"
        "enable_ec2 = false",
        label="The file should look like this",
    )
    + callout(
        "tip",
        "This file is git-ignored.",
        "<code>terraform.tfvars</code> holds your personal values and never goes into Git. The "
        "<code>.example</code> file is the one you commit.",
    )
    + callout(
        "tip",
        "Names never clash, even in a shared account.",
        "Keep <code>project_name = \"taskflow\"</code> and <code>environment = \"dev\"</code> as "
        "they are. Terraform generates a fresh 8-character suffix for each deployment and adds it "
        "to every name AWS requires to be unique: the bucket "
        "<code>taskflow-dev-artifacts-&lt;suffix&gt;</code>, the security group "
        "<code>taskflow-dev-sg-&lt;suffix&gt;</code>, the IAM role and profile, and the EC2 Name tag. "
        "Two students in one AWS account never collide, and <code>destroy</code> removes only your "
        "own resources. Never hardcode the suffix in this file.",
    ),
)

slide(
    "step",
    "plan",
    "Initialise the provider",
    cmd("terraform init")
    + out(
        "Initializing the backend...\n"
        "\n"
        "Initializing provider plugins...\n"
        "- Finding hashicorp/aws versions matching \"~> 5.0\"...\n"
        "- Installing hashicorp/aws v5.100.0...\n"
        "- Installing hashicorp/random v3.9.1...\n"
        "\n"
        "Terraform has created a lock file .terraform.lock.hcl to record the provider\n"
        "selections it made above.\n"
        "\n"
        "Terraform has been successfully initialized!"
    )
    + note(
        "<code>init</code> downloads the provider plugins into <code>.terraform/</code> and writes "
        "a lock file. Run it once per project, and again whenever you change providers. The patch "
        'versions can be newer than the ones above &mdash; the "~&gt; 5.0" constraint allows '
        "that. Terraform will suggest committing <code>.terraform.lock.hcl</code>; this project "
        "ignores it so every student resolves the current provider."
    ),
)

slide(
    "step",
    "plan",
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
        "No AWS account yet? Plan anyway.",
        "The provider block sets three <code>skip_</code> flags, so Terraform never calls AWS "
        "during <code>plan</code>. It still wants some credentials before it configures the "
        "provider: if you have not run <code>aws configure</code>, put the two example values in "
        "front of the command (see the manual). With no credentials at all you get "
        "<code>No valid credential sources found</code>. Nothing is created until "
        "<code>apply</code>.",
    )
    + note(
        "Read the plan like a reviewer: every <code>+</code> is something that will be created. "
        "Six resources, no changes, no deletions."
    ),
)

slide(
    "checkpoint",
    "plan",
    "Checkpoint: you can explain the plan",
    checks(
        [
            "You can point at the provider, the six resources and the seven outputs in <code>outputs.tf</code> (three have values now, the EC2 ones are <code>null</code>).",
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
# Part: cloud
# ---------------------------------------------------------------------------
slide(
    "section",
    "cloud",
    "Create real resources, then give them back",
    "<p class=\"lede\">Now you create the bucket and the security group for real. You will inspect "
    "them from the command line, take the screenshots you need, then destroy everything and check "
    "that nothing was left behind.</p>"
    + chips(["About 40 minutes", "A few cents", "You finish with a clean account"])
    + callout(
        "danger",
        "Before you type apply",
        "Check three things: <code>aws sts get-caller-identity</code> shows your IAM user, the $5 "
        "budget alert exists, and <code>enable_ec2 = false</code> in <code>terraform.tfvars</code>. "
        "Also confirm <code>aws configure get region</code> matches <code>aws_region</code> in "
        "that file, or the <code>aws</code> checks later will look in the wrong region.",
    ),
)

slide(
    "step",
    "cloud",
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
    )
    + callout(
        "tip",
        "Where did <code>xxxxxxxx</code> come from?",
        "That is your random suffix. The same 8 characters appear in the security group name "
        "<code>taskflow-dev-sg-&lt;suffix&gt;</code> and in the EC2 Name tag, so every student in a "
        "shared AWS account gets a different set of resources. Read the real value from "
        "<code>terraform output -raw bucket_name</code>; never type a name from this slide.",
    ),
)

slide(
    "step",
    "cloud",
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
    "cloud",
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
    "cloud",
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
    "cloud",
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
    "cloud",
    "Checkpoint: the account is clean again",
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
# Part: configure
# ---------------------------------------------------------------------------
slide(
    "section",
    "configure",
    "Configure the server with Ansible",
    "<p class=\"lede\">Terraform made the machine. Ansible decides what lives on it. You will run "
    "a small playbook that installs nginx and writes a page from a template, then run it a second "
    "time and watch it change nothing.</p>"
    + chips(["About 30 minutes", "Runs on your machine", "You finish with changed=0"])
    + callout(
        "tip",
        "Why the second run matters",
        "<strong>Idempotent</strong> means the same playbook can run once or twenty times and leave "
        "the machine in the same state. That property is what makes configuration management safe.",
    ),
)

slide(
    "step",
    "configure",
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
    "configure",
    "First run: Ansible changes the machine",
    cmd("ansible-playbook -i inventory.local.ini \\\n  playbook-webserver.yml --ask-become-pass")
    + note(
        "Enter your Ubuntu password when prompted. If Ansible refuses to start and mentions "
        "<code>locale encoding</code>, run <code>export LANG=C.UTF-8 LC_ALL=C.UTF-8</code> in that "
        "terminal first, then run the playbook again. If it fails at <em>Ensure nginx is enabled and "
        "running</em> because port 80 is in use, another web server (often <code>apache2</code> on a "
        "college image) owns it: <code>sudo systemctl disable --now apache2</code>, then repeat."
    )
    + callout(
        "warn",
        "On macOS?",
        "The playbook uses <code>apt</code> and <code>service</code>, which only exist on Linux. Run it "
        "against a Linux host instead: the EC2 instance from the deploy part, a Multipass VM "
        "(<code>brew install multipass</code>, <code>multipass launch --name lab</code>), or an Ubuntu "
        "container. <code>ansible-playbook --syntax-check playbook-webserver.yml</code> still works "
        "locally.",
    )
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
    "configure",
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
    "configure",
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
    "configure",
    "Checkpoint: the second run changes nothing",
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
# Part: container
# ---------------------------------------------------------------------------
slide(
    "section",
    "container",
    "Package TaskFlow in a container",
    "<p class=\"lede\">You will read the Dockerfile, build <code>taskflow:1.0.0</code>, start it, "
    "test every endpoint, and check that the process is not running as root.</p>"
    + chips(["About 40 minutes", "Port 8000", "You finish with a healthy, non-root container"])
    + callout(
        "tip",
        "Build it once, run it everywhere",
        "The image you make here is the same one that goes to Docker Hub, CI, Kubernetes and EC2. "
        "Nothing about the application changes on the way.",
    ),
)

slide(
    "step",
    "container",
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
    "container",
    "Read the Dockerfile: three ideas in ten lines",
    cmd("cat app/Dockerfile")
    + out(
        "FROM python:3.12-slim AS builder\n"
        "WORKDIR /build\n"
        "COPY app/requirements.txt .\n"
        "ENV PIP_DEFAULT_TIMEOUT=60 PIP_RETRIES=10\n"
        "RUN pip wheel --no-cache-dir --wheel-dir /wheels -r requirements.txt\n"
        "\n"
        "FROM python:3.12-slim AS runtime\n"
        "RUN apt-get update && apt-get upgrade -y && rm -rf /var/lib/apt/lists/*\n"
        "RUN groupadd --gid 10001 taskflow && useradd --uid 10001 --gid 10001 --create-home taskflow\n"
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
            ["<code>--uid 10001</code>", "A number, not a name: Kubernetes cannot verify that a named user is not root"],
            ["<code>HEALTHCHECK</code>", "Docker and Kubernetes can tell whether the app is usable"],
            ["<code>apt-get upgrade -y</code>", "Patches OS packages, so Trivy finds fewer CVEs"],
            ["<code>PIP_RETRIES</code>", "A slow link cannot fail the build on one dropped PyPI connection"],
        ],
    ),
)

slide(
    "step",
    "container",
    "Build the image",
    cmd("docker build -f app/Dockerfile -t taskflow:1.0.0 .")
    + out(
        '#0 building with "default" instance using docker driver\n'
        "#1 [internal] load build definition from Dockerfile\n"
        "#1 DONE 0.1s\n"
        "#6 [internal] load metadata for docker.io/library/python:3.12-slim\n"
        "#6 DONE 0.6s\n"
        "  ...  one #N block per Dockerfile step  ...\n"
        "#18 exporting to image\n"
        "#18 naming to docker.io/library/taskflow:1.0.0 0.0s done\n"
        "#18 unpacking to docker.io/library/taskflow:1.0.0 1.7s done\n"
        "#18 DONE 6.3s"
    )
    + note(
        "That is <strong>BuildKit</strong>: every step has a <code>#N</code> id and prints "
        "<code>DONE</code> when it finishes, and the last block names the image. The old legacy "
        "builder prints <code>Sending build context to Docker daemon</code> and "
        "<code>Step 7/12 : RUN ...</code> instead; if you see that, the buildx plugin is missing. On "
        "a fast link the build takes about <strong>2 minutes</strong>; on slow campus Wi-Fi the "
        "layer downloads are what take 10&ndash;20 minutes."
    )
    + cmd("docker image ls taskflow")
    + out(
        "IMAGE            ID             DISK USAGE   CONTENT SIZE   EXTRA\n"
        "taskflow:1.0.0   8178baf370ad        301MB         78.3MB"
    )
    + note(
        "Docker 29 prints one <code>IMAGE</code> column (<code>repo:tag</code>) and the size on "
        "disk. Docker 27 and older print <code>REPOSITORY  TAG  IMAGE ID  CREATED  SIZE</code>; "
        "both mean the same image."
    ),
)

slide(
    "step",
    "container",
    "Run the container and watch it become healthy",
    cmd("docker run -d --name taskflow -p 8000:8000 taskflow:1.0.0\ndocker ps --filter name=taskflow")
    + out(
        "7c109a3ffdd1\n"
        "\n"
        "CONTAINER ID   IMAGE            COMMAND                  CREATED          STATUS                    PORTS                                         NAMES\n"
        "7c109a3ffdd1   taskflow:1.0.0   \"gunicorn --bind 0.0…\"   14 seconds ago   Up 13 seconds (healthy)   0.0.0.0:8000->8000/tcp, [::]:8000->8000/tcp   taskflow"
    )
    + note(
        "At first the status says <code>(health: starting)</code>. After a few seconds it becomes "
        "<code>(healthy)</code>. Run <code>docker ps</code> again if you were quick."
    ),
)

slide(
    "step",
    "container",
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
    "container",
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
    "container",
    "Read the logs, then stop and remove the container",
    cmd("docker logs taskflow\ndocker stop taskflow\ndocker rm taskflow")
    + out(
        "[2026-12-14 05:30:49 +0000] [1] [INFO] Starting gunicorn 23.0.0\n"
        "[2026-12-14 05:30:49 +0000] [1] [INFO] Listening at: http://0.0.0.0:8000 (1)\n"
        "[2026-12-14 05:30:49 +0000] [6] [INFO] Booting worker with pid: 6\n"
        "[2026-12-14 05:30:49 +0000] [7] [INFO] Booting worker with pid: 7\n"
        "172.17.0.1 - - [14/Dec/2026:05:31:00 +0000] \"GET /health HTTP/1.1\" 200 34 \"-\" \"curl/8.5.0\"\n"
        "172.17.0.1 - - [14/Dec/2026:05:31:00 +0000] \"POST /api/tasks HTTP/1.1\" 201 87 \"-\" \"curl/8.5.0\"\n"
        "\n"
        "taskflow\n"
        "taskflow"
    ),
)

slide(
    "checkpoint",
    "container",
    "Checkpoint: a healthy, non-root container",
    checks(
        [
            "Image <code>taskflow:1.0.0</code> exists.",
            "The container becomes <code>healthy</code>.",
            "<code>/health</code>, <code>/ready</code> and <code>POST /api/tasks</code> work.",
            "<code>whoami</code> inside the container is <code>taskflow</code>, not <code>root</code>.",
        ]
    )
    + callout(
        "warn",
        "Pre-lab cut line: this is where you stop",
        "If your lecturer asked you to prepare before the workshop, everything up to here is the "
        "preparation: setup, Terraform and the built image. <strong>Do not start Practical 16 at "
        "home</strong> - pushing to Docker Hub and everything after it happens in class. If you "
        "skipped Practical 13 because AWS keys are only handed out in the lab, that is expected: "
        "it runs in class. Optional, so the Practical 19 scan starts instantly: "
        "<code>trivy image --download-db-only</code> fetches the ~150 MB vulnerability database "
        "without scanning anything.",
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
# Part: publish
# ---------------------------------------------------------------------------
slide(
    "section",
    "publish",
    "Publish the image",
    "<p class=\"lede\">The image only exists on your laptop so far. You will tag it, push it to "
    "Docker Hub, delete the local copy and pull it back, so you know the registry has a complete "
    "one.</p>"
    + chips(["About 25 minutes", "Docker Hub account", "You finish with a public image"]),
)

slide(
    "step",
    "publish",
    "Create the repository in Docker Hub",
    note(
        "First sign in at <strong>hub.docker.com</strong> with your Docker Hub account (click "
        "<strong>Sign in</strong>, or create the free account). Then: <strong>Create repository</strong> "
        "&rarr; name <code>taskflow</code> &rarr; visibility <strong>Public</strong> &rarr; "
        "<strong>Create</strong>. On a shared computer, sign out when you finish."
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
    "publish",
    "Log in and tag the image",
    cmd(
        "docker login\n"
        "docker tag taskflow:1.0.0 YOUR_DOCKERHUB_USER/taskflow:1.0.0\n"
        "docker image ls | grep taskflow"
    )
    + out(
        "Username: YOUR_DOCKERHUB_USER\n"
        "Password:\n"
        "Login Succeeded\n"
        "\n"
        "IMAGE                           ID             DISK USAGE   CONTENT SIZE   EXTRA\n"
        "YOUR_DOCKERHUB_USER/taskflow:1.0.0   8178baf370ad        301MB         78.3MB\n"
        "taskflow:1.0.0                  8178baf370ad        301MB         78.3MB"
    )
    + callout(
        "warn",
        "Docker Hub login: use a Personal Access Token, not your password.",
        "At <code>Username:</code> type your Docker Hub username. At <code>Password:</code> paste a "
        "Personal Access Token (input is hidden): hub.docker.com &rarr; avatar &rarr; "
        "<strong>Account settings</strong> &rarr; <strong>Personal access tokens</strong> &rarr; "
        "<strong>Generate new token</strong> &rarr; description <code>taskflow-lab</code>, access "
        "<strong>Read &amp; Write</strong>, expiry 7 or 30 days. Docker saves the login in "
        "<code>~/.docker/config.json</code>; on a shared computer run <code>docker logout</code> at "
        "the end. Never put the token in a file or the repo.",
    )
    + note(
        "Two names, <strong>one</strong> image ID. A tag is just a label pointing at the same image."
    ),
)

slide(
    "step",
    "publish",
    "Push it",
    cmd("docker push YOUR_DOCKERHUB_USER/taskflow:1.0.0")
    + out(
        "The push refers to repository [docker.io/YOUR_DOCKERHUB_USER/taskflow]\n"
        "6dfc8f3e86e8: Pushed\n"
        "0329d15c3e27: Pushed\n"
        "e3e428093f5e: Pushed\n"
        "30f3668fa759: Pushed\n"
        "40748add9f4f: Pushed\n"
        "1.0.0: digest: sha256:d64a8d89dd7333ddd4fc66d171edeb6a6982acc18f9a8d041f4f2a2ed0cd579a size: 856\n"
        "\n"
        "real\t0m37.868s"
    )
    + note(
        "Five <code>Pushed</code> lines: one per layer, not one per file. The <code>digest</code> "
        "line is the image's fingerprint; every machine that pulls it gets exactly those bytes. "
        "On a normal home connection the push takes 30&ndash;60 seconds, because only the layers "
        "the registry has never seen are uploaded."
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
    "publish",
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
        "When you deploy to EC2 later in the build, it pulls exactly this image.",
    ),
)

slide(
    "checkpoint",
    "publish",
    "Checkpoint: the image lives in the registry",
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
# Part: stack
# ---------------------------------------------------------------------------
slide(
    "section",
    "stack",
    "Run the whole stack with Compose",
    "<p class=\"lede\">This is the first time the whole application runs: the web process and a "
    "real PostgreSQL database, started with one command. Then you restart the web container and "
    "check the task is still there.</p>"
    + chips(["About 35 minutes", "Local only", "You finish with a working app and database"]),
)

slide(
    "step",
    "stack",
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
    "stack",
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
    "stack",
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
    "stack",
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
    "stack",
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
    "stack",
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
    "stack",
    "Checkpoint: the app and the database work together",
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
        "That is the first half of the build.",
        "Screenshot the TaskFlow page with at least one task, plus <code>docker compose ps</code> "
        "with both containers healthy. Everything after this point is automation and delivery.",
    ),
)

# ---------------------------------------------------------------------------
# Part: pipeline
# ---------------------------------------------------------------------------
slide(
    "section",
    "pipeline",
    "Make the tests run on every push",
    "<p class=\"lede\">You will push the project to GitHub and let a fresh machine run the lint, "
    "the tests and a Docker build. Then you break one test on purpose, watch the run go red, and "
    "fix it.</p>"
    + chips(["About 50 minutes", "GitHub account", "You finish with a red run and a green run"])
    + callout(
        "tip",
        "Why a green tick is worth something",
        "CI runs on a machine that has never seen your laptop. If the tests pass there, you have "
        "evidence the code works for someone else too.",
    ),
)

slide(
    "step",
    "pipeline",
    "Create the GitHub repository",
    note(
        "First sign in at <strong>github.com/login</strong> with your own GitHub account (or create "
        "the free account). Then in the browser: <strong>github.com/new</strong> &rarr; make sure "
        "<strong>Owner</strong> is <strong>your own username</strong> (never <code>madhavkacha</code>) "
        "&rarr; name <code>taskflow-devops</code> &rarr; Public or Private &rarr; <strong>do not</strong> add a "
        "README, <code>.gitignore</code> or licence &rarr; <strong>Create repository</strong>. The page "
        "then shows your new empty repository at "
        "<code>https://github.com/&lt;your-username&gt;/taskflow-devops</code> &mdash; keep it open and "
        "copy your username from that address for the next step. On a shared computer, sign out when "
        "you finish."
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
    "pipeline",
    "Connect and push your local repository",
    cmd(
        "cd ~/taskflow-devops\n"
        "\n"
        "# 1. Your Git identity — your own name and email, not the lecturer's\n"
        'git config --global user.name "Your Name"\n'
        'git config --global user.email "you@example.com"\n'
        "\n"
        "# 2. Point origin at YOUR repository. Replace YOUR_GITHUB_USER with your real GitHub username!\n"
        "git remote set-url origin https://github.com/YOUR_GITHUB_USER/taskflow-devops.git\n"
        "git remote -v\n"
        "\n"
        "# 3. Guard: prints \"remote looks ready\" only when the placeholder and madhavkacha are gone\n"
        "git remote get-url origin | grep -qE 'YOUR_GITHUB_USER|madhavkacha' \\\n"
        "  && echo 'STOP: replace YOUR_GITHUB_USER with your GitHub username' \\\n"
        "  || echo 'remote looks ready — confirm the username is yours'\n"
        "\n"
        "# 4. Push\n"
        "git branch -M main\n"
        "git push -u origin main"
    )
    + out(
        "origin  https://github.com/<your-username>/taskflow-devops.git (fetch)\n"
        "origin  https://github.com/<your-username>/taskflow-devops.git (push)\n"
        "remote looks ready — confirm the username is yours\n"
        "\n"
        "Enumerating objects: 96, done.\n"
        "Counting objects: 100% (96/96), done.\n"
        "Delta compression using up to 8 threads\n"
        "Compressing objects: 100% (78/78), done.\n"
        "Writing objects: 100% (96/96), 82.41 KiB | 4.12 MiB/s, done.\n"
        "To https://github.com/<your-username>/taskflow-devops.git\n"
        " * [new branch]      main -> main\n"
        "branch 'main' set up to track 'origin/main'."
    )
    + callout(
        "warn",
        "If git remote -v shows YOUR_GITHUB_USER or madhavkacha, stop.",
        "Either the literal placeholder or <code>madhavkacha/taskflow-devops</code> in the URL means the push "
        "will fail or target the wrong repository. Create your own empty repository (Owner = your username, "
        "name <code>taskflow-devops</code>, no README, <code>.gitignore</code> or licence), then re-run "
        "<code>git remote set-url origin https://github.com/YOUR_GITHUB_USER/taskflow-devops.git</code> with "
        "<code>YOUR_GITHUB_USER</code> replaced by your real username. <code>git remote -v</code> must show "
        "your real username on both lines — never the placeholder and never <code>madhavkacha</code>.",
    )
    + callout(
        "warn",
        "GitHub login during the first push.",
        "GitHub never accepts your account password in the terminal. If a browser window titled "
        "<strong>Select an account</strong> opens, pick your own account and click Continue. If the "
        "terminal asks <code>Username for 'https://github.com':</code>, type your GitHub username; "
        "at <code>Password:</code> paste a <strong>Personal Access Token</strong> (GitHub &rarr; "
        "Settings &rarr; Developer settings &rarr; Personal access tokens &rarr; Tokens (classic) "
        "&rarr; Generate new token; scope <code>repo</code>, expiry 7 days). Never put the token in "
        "a file or the repo. On a shared computer, if the window offers the lecturer's account or a "
        "stored credential, add and sign in with <strong>your own</strong> account; if a saved "
        "<code>git:https://github.com</code> credential keeps signing in as someone else, remove it "
        "(Windows Credential Manager, macOS Keychain, or "
        "<code>printf 'protocol=https\\nhost=github.com\\n\\n' | git credential reject</code>) and push again. "
        "The <code>git config</code> lines set your author identity for the commits in the next steps, so "
        "use your own name and email, not the lecturer's; <code>set-url</code> replaces the lecturer's "
        "<code>origin</code> with yours &mdash; <code>git remote -v</code> must show your repository for fetch and push.",
    )
    + callout(
        "tip",
        "Never pick x-access-token.",
        "Git Credential Manager stores credentials on the machine. If a <em>Select an account</em> "
        "window lists <code>x-access-token</code> or the lecturer's account, do not choose it: that is a "
        "credential saved by someone else, not your login. Pick your own account or <strong>Add a new account</strong>; "
        "if Git signs in silently as someone else, remove the saved <code>git:https://github.com</code> credential first.",
    ),
)

slide(
    "step",
    "pipeline",
    "If push says Repository not found",
    note(
        "<code>remote: Repository not found.</code> / <code>fatal: repository "
        "&#39;https://github.com/.../taskflow-devops.git/&#39; not found</code> means GitHub cannot see a "
        "repository at the URL in <code>origin</code> for the account Git signed in as. Check in order:"
    )
    + table(
        ["Check", "Fix"],
        [
            [
                "Placeholder still in the URL",
                "<code>git remote -v</code> shows <code>YOUR_GITHUB_USER</code> literally. Re-run <code>git remote "
                "set-url origin https://github.com/&lt;your-username&gt;/taskflow-devops.git</code> with your real "
                "username (no angle brackets). Most common cause.",
            ],
            [
                "Repository missing or different name",
                "Open <code>https://github.com/&lt;your-username&gt;/taskflow-devops</code> in the browser. A 404 "
                "means create it at <code>github.com/new</code> (Owner = you, name <code>taskflow-devops</code> "
                "exactly, no README, <code>.gitignore</code> or licence). If it exists under another name, rename "
                "it or change the URL to match.",
            ],
            [
                "Signed in as someone else",
                "Private repositories answer &ldquo;not found&rdquo; to the wrong account. Check which username is "
                "saved: feed <code>protocol=https</code>, <code>host=github.com</code> and a blank line to "
                "<code>git credential fill</code> and read <code>username=</code>. If it is not you, reject the "
                "saved credential and sign in as yourself.",
            ],
            [
                "Token lacks access",
                "A classic token needs <code>repo</code> scope; a fine-grained token must be created under your "
                "own account and granted access to this repository.",
            ],
            [
                "Username typo",
                "Copy the exact username from <code>github.com/settings/profile</code> and re-run "
                "<code>set-url</code>.",
            ],
        ],
    )
    + callout(
        "warn",
        "The saved account can betray you",
        "On a shared lab machine Git may still be signed in as the lecturer or a classmate. Remove the saved "
        "<code>git:https://github.com</code> credential (Windows Credential Manager, macOS Keychain, or feed "
        "<code>protocol=https</code> and <code>host=github.com</code> to <code>git credential reject</code>) and "
        "push again as yourself. Never choose <code>x-access-token</code> or someone else&#39;s account in a "
        "Select an account window.",
    ),
)

slide(
    "step",
    "pipeline",
    "If push is rejected (fetch first)",
    note(
        "<code>! [rejected] main -&gt; main (fetch first)</code> / <code>Updates were rejected because the "
        "remote contains work that you do not have locally</code> means the target repository already has "
        "commits your local branch lacks. Git stops the push so those commits are not overwritten."
    )
    + callout(
        "danger",
        "First check which repository you are pushing to.",
        "If the rejected line says <code>To https://github.com/madhavkacha/taskflow-devops.git</code> or the "
        "login prompt showed <code>madhavkacha</code>, you are pushing to the lecturer&#39;s repository with the "
        "wrong account &mdash; stop. Create your own empty <code>taskflow-devops</code> repository, run "
        "<code>git remote set-url origin https://github.com/YOUR_GITHUB_USER/taskflow-devops.git</code> with "
        "your own username, confirm with <code>git remote -v</code>, and push as yourself.",
    )
    + table(
        ["Situation on your own repository", "What to run"],
        [
            [
                "No local commits or edits to keep",
                "<code>git pull --ff-only origin main</code><br>then <code>git push -u origin main</code>",
            ],
            [
                "You have local commits to keep",
                "<code>git pull --rebase origin main</code><br>resolve any conflict (<code>git status</code>, edit, "
                "<code>git add &lt;file&gt;</code>, <code>git rebase --continue</code>), then "
                "<code>git push -u origin main</code>",
            ],
            [
                "You are unsure what is local",
                "<code>git fetch origin</code><br><code>git log --oneline --decorate -5 HEAD origin/main</code>",
            ],
        ],
    )
    + callout(
        "warn",
        "Never force-push to silence it.",
        "<code>git push --force</code> would erase the commits you do not have locally. The lecturer&#39;s "
        "<code>madhavkacha/taskflow-devops</code> repository receives updates from the lecturer; a stale clone must "
        "pull, never overwrite. On your own repository, <code>--force-with-lease</code> is only safe after you "
        "have fetched and know exactly which commit you are replacing.",
    ),
)

slide(
    "step",
    "pipeline",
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
    "pipeline",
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
    "pipeline",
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
    "pipeline",
    "Checkpoint: red, then green",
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
# Part: secure
# ---------------------------------------------------------------------------
slide(
    "section",
    "secure",
    "Look for secrets and known vulnerabilities",
    "<p class=\"lede\">Two scanners, two different questions. Trivy asks whether the image "
    "contains known vulnerable packages. Gitleaks asks whether a password or key was ever written "
    "into the repository.</p>"
    + chips(["About 30 minutes", "No cloud cost", "You finish with two scan reports"])
    + callout(
        "tip",
        "Do it on every push",
        "Security checks are useful when they run early and automatically, not once a year before "
        "an audit.",
    ),
)

slide(
    "step",
    "secure",
    "Scan the image with Trivy",
    cmd("cd ~/taskflow-devops\ntrivy image --severity HIGH,CRITICAL --ignore-unfixed taskflow:1.0.0")
    + out(
        '2026-12-14T18:40:42+05:30  INFO  [vuln] Vulnerability scanning is enabled\n'
        '2026-12-14T18:40:49+05:30  INFO  Detected OS  family="debian" version="13.8"\n'
        '2026-12-14T18:40:49+05:30  INFO  [debian] Detecting vulnerabilities...  os_version="13" pkg_num=87\n'
        "\n"
        "Report Summary\n"
        "\n"
        "┌──────────────────────────────────────────────────┬────────────┬─────────────────┐\n"
        "│                      Target                      │    Type    │ Vulnerabilities │\n"
        "├──────────────────────────────────────────────────┼────────────┼─────────────────┤\n"
        "│ taskflow:1.0.0 (debian 13.8)                     │   debian   │        0        │\n"
        "├──────────────────────────────────────────────────┼────────────┼─────────────────┤\n"
        "│ ...flask-3.1.2.dist-info/METADATA                │ python-pkg │        0        │\n"
        "│ ...gunicorn-23.0.0.dist-info/METADATA            │ python-pkg │        0        │\n"
        "└──────────────────────────────────────────────────┴────────────┴─────────────────┘"
    )
    + note(
        "Zero in every row means no HIGH or CRITICAL vulnerability with a fix available. Trivy "
        "prints a <strong>Report Summary</strong> table; when nothing is found there is no CVE "
        "table underneath it. The first run also downloads a ~150 MB vulnerability database, so "
        "give it a minute."
    )
    + note(
        "The Dockerfile already runs <code>apt-get upgrade -y</code>, so the expected result is "
        "<strong>0 HIGH, 0 CRITICAL</strong>. If you see findings, rebuild after "
        "<code>docker pull python:3.12-slim</code>."
    ),
)

slide(
    "step",
    "secure",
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
    "secure",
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
        "    ○\n"
        "    │╲\n"
        "    │ ○\n"
        "    ○ ░\n"
        "    ░    gitleaks\n"
        "\n"
        "Finding:     AWS_SECRET_ACCESS_KEY = 'kR8vN2xQ5wT9yL3mB7cF1jH6pD4sG0aE2uI5oK8'\n"
        "Secret:      kR8vN2xQ5wT9yL3mB7cF1jH6pD4sG0aE2uI5oK8\n"
        "RuleID:      generic-api-key\n"
        "Entropy:     5.13\n"
        "File:        app.env\n"
        "Line:        2\n"
        "Fingerprint: app.env:generic-api-key:2\n"
        "\n"
        "10:35AM INF scanned ~110 bytes (110 bytes) in 598ms\n"
        "10:35AM WRN leaks found: 1"
    )
    + callout(
        "good",
        "Exit code 1 is correct here.",
        "The scanner reports the <em>secret</em> line, not the key ID: the long random value is what "
        "carries entropy. One finding, rule <code>generic-api-key</code>, and a non-zero exit code "
        "&mdash; that is how CI stops a commit.",
    ),
)

slide(
    "step",
    "secure",
    "Delete the fake key and scan the real repository",
    cmd(
        "cd /tmp && rm -rf leak-demo\n"
        "cd ~/taskflow-devops\n"
        "gitleaks detect --source . --no-git -v"
    )
    + out(
        "    ○\n"
        "    │╲\n"
        "    │ ○\n"
        "    ○ ░\n"
        "    ░    gitleaks\n"
        "\n"
        "10:36AM INF scanned ~116408 bytes (116.41 KB) in 1.11s\n"
        "10:36AM INF no leaks found"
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
    "secure",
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
    "secure",
    "Checkpoint: the scans are recorded",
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
# Part: cluster
# ---------------------------------------------------------------------------
slide(
    "section",
    "cluster",
    "Run the same container on Kubernetes",
    "<p class=\"lede\">Same image, different runtime. You will start a small cluster, load the "
    "image into it, apply the manifests, and watch Kubernetes keep two copies of the app alive "
    "even when you delete one.</p>"
    + chips(["About 60 minutes", "4 GB free RAM", "You finish with two Pods and a Service"])
    + callout(
        "tip",
        "Describe what you want, not what to do",
        "You write <code>replicas: 2</code> and the cluster works until two Pods are running. A "
        "Deployment replaces dead Pods; a Service gives them one stable address.",
    ),
)

slide(
    "step",
    "cluster",
    "Start the cluster",
    cmd("minikube start --driver=docker --cpus=2 --memory=3500\nkubectl get nodes")
    + out(
        "😄  minikube v1.39.0 on Ubuntu 24.04\n"
        "✨  Using the docker driver based on user configuration\n"
        "🐳  Preparing Kubernetes v1.37.0 on Docker 29.1.3 ...\n"
        "🔗  Configuring CNI (Container Networking Interface) ...\n"
        "🔎  Verifying Kubernetes components...\n"
        '🏄  Done! kubectl is now configured to use "minikube" cluster and "default" namespace by default\n'
        "\n"
        "NAME       STATUS   ROLES           AGE   VERSION\n"
        "minikube   Ready    control-plane   55s   v1.37.0"
    )
    + callout(
        "warn",
        "minikube start hangs or the node never becomes Ready?",
        "The node is a container and needs about 4 GB. On a laptop with exactly 4 GB you will see "
        "<code>The requested memory allocation of 3500MiB does not leave room for system overhead "
        "(total system memory: 3916MiB)</code> &mdash; the cluster still starts, so you can ignore "
        "it, or start with <code>--memory=3000</code>. Docker Desktop: raise the memory in Settings "
        "&rarr; Resources. Colima: <code>colima stop</code> then "
        "<code>colima start --memory 6</code>. Then <code>minikube delete</code> and start again.",
    ),
)

slide(
    "step",
    "cluster",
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
    "cluster",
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
    "cluster",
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
    "cluster",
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
    "cluster",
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
    "cluster",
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
    "cluster",
    "Checkpoint: two Pods and one Service",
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
# Part: deploy
# ---------------------------------------------------------------------------
slide(
    "section",
    "deploy",
    "Put it on the internet, then switch it off",
    "<p class=\"lede\">Last part. You will point Terraform at the image you published, let "
    "cloud-init start it on a real EC2 instance, open the URL, and then destroy the instance "
    "before you close the laptop.</p>"
    + chips(["About 50 minutes", "About one cent", "You finish with a live URL and an empty account"])
    + callout(
        "danger",
        "Do not skip the destroy",
        "A t3.micro left running costs money and marks. The last slide of this part is "
        "<code>terraform destroy</code>, not <code>apply</code>.",
    ),
)

slide(
    "step",
    "deploy",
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
    "deploy",
    "Point Terraform at your image",
    note(
        "Open <code>terraform/terraform.tfvars</code> and change three lines. "
        "Leave <code>ami_id</code> empty: Terraform looks up the latest Ubuntu 22.04 AMI for your "
        "region automatically."
    )
    + out(
        "enable_ec2 = true\n"
        'app_image  = "YOUR_DOCKERHUB_USER/taskflow:1.0.0"   # the image you pushed earlier\n'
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
    "deploy",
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
    "deploy",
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
    "deploy",
    "The app is not ready yet: wait for it",
    note(
        "<code>apply</code> returns as soon as AWS creates the instance. cloud-init still has to "
        "install Docker, pull your image and start the container. That usually takes 1&ndash;4 "
        "minutes."
    )
    + cmd(
        'cd ~/taskflow-devops\n'
        './scripts/wait-for-app.sh "$(cd terraform && terraform output -raw app_url)" 600'
    )
    + out(
        "Waiting up to 600s for http://13.232.145.189/health\n"
        ".....\n"
        "PASS: http://13.232.145.189 is live\n"
        '{"status":"ok","version":"1.0.0"}'
    )
    + callout(
        "warn",
        "Do not refresh the browser for five minutes.",
        "An empty page right after <code>apply</code> is normal. Each dot is a five-second poll. On "
        "a fast connection the instance answers after about <strong>five</strong> dots (30 seconds); "
        "on a slow one it can take twenty. If it reaches 600 seconds the script exits non-zero: "
        "<code>ssh</code> into the instance and read <code>sudo tail -50 /var/log/cloud-init-output.log</code>.",
    ),
)

slide(
    "step",
    "deploy",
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
    "deploy",
    "Optional: look inside the instance over SSH",
    note(
        "Only if you set <code>key_name</code> to a key pair you own. Key pair names must be unique "
        "per AWS account, so create one in <strong>EC2 &rarr; Key Pairs</strong> with a unique name "
        "such as <code>taskflow-key-7f3a2c</code> &mdash; not plain <code>taskflow-key</code> &mdash; "
        "save the <code>.pem</code>, then <code>chmod 400</code> it."
    )
    + cmd(
        "# replace with the .pem file you downloaded from EC2\n"
        'ssh -i ~/.ssh/taskflow-key-7f3a2c.pem ubuntu@$(cd terraform && \\\n' 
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
    "deploy",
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
        "EC2 &rarr; Key Pairs &rarr; your key (for example <code>taskflow-key-7f3a2c</code>) "
        "&rarr; Delete. A key pair is free, but leaving one "
        "behind is how \u201cleftover resources\u201d habits start.",
    ),
)

slide(
    "checkpoint",
    "deploy",
    "Checkpoint: a live URL and an empty account",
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
    "finish",
    "The last twenty minutes",
    "<p>When you are called up, show five things. Open them all before your turn.</p>"
    + table(
        ["#", "Show", "Evidence"],
        [
            ["1", "<code>terraform plan</code> says 6 to add, then <code>destroy</code> says 6 destroyed", "Terminal screenshot"],
            ["2", "The second Ansible run says <code>changed=0</code>", "Terminal screenshot"],
            ["3", "Both containers healthy, and the task visible in <code>psql</code>", "Browser + terminal"],
            ["4", "A red CI run and a green CI run", "GitHub Actions screenshots"],
            ["5", "TaskFlow on the EC2 public URL, then no running instances", "Browser + terminal"],
        ],
    )
    + callout(
        "tip",
        "Run through it once, out loud.",
        "Open every tab and terminal you need, in the order you will use them. A calm demo takes "
        "four minutes; hunting for the right window takes fifteen.",
    ),
)

slide(
    "step",
    "finish",
    "What to hand in",
    table(
        ["Item", "What it is", "Where"],
        [
            ["Build journal", "Your answers, tables and one short reflection per part", "PDF or Word"],
            ["Evidence pack", "Screenshots named <code>01-plan.png</code> through <code>10-deploy.png</code>", "Folder or PDF"],
            ["Repository", "Your GitHub URL, with the Actions tab green", "Link in the journal"],
            ["Image", "Your Docker Hub URL", "Link in the journal"],
            ["Reflection", "Half a page: what broke, what you fixed, what you would change", "Journal"],
        ],
    )
    + callout(
        "warn",
        "Before you close the laptop:",
        "run <code>docker compose down -v</code>, <code>minikube stop</code>, and confirm "
        "<code>terraform destroy</code> is complete. A running instance costs marks and money.",
    ),
)

slide(
    "section",
    "finish",
    "That is the whole build.",
    '<p class="lede">One small application, ten parts, and a clean exit. You described the '
    "infrastructure in code, configured a server, packaged the app, published it, ran it with a "
    "database, automated the tests, scanned it, ran it on Kubernetes, and opened it from a public "
    "URL. Then you removed everything you created.</p>"
    '<div class="biglist">'
    "<div><b>For the viva:</b> pick any part and explain what problem it solved and what you would do differently.</div>"
    "<div><b>For revision:</b> the lab manual has the same build with extra explanation and a troubleshooting table.</div>"
    "<div><b>Next:</b> a real domain with HTTPS, a managed database, a load balancer, autoscaling, and a proper secret manager.</div>"
    "</div>"
    '<div class="cover-meta"><span>Ten parts &middot; one project</span>'
    '<span><a href="index.html">Back to the start</a></span></div>',
)


def main() -> None:
    # One numbering everywhere: the top bar's "16 / 93" and the kicker's
    # "Step 16 of 93" are the same count, and "#s16" opens slide 16.
    total_steps = len(SLIDES)
    parts: list[str] = []
    for idx, s in enumerate(SLIDES):
        kind = s["kind"]
        p = s["p"]
        label = stage_label(p)
        cls = "slide " + kind
        attrs = (
            f'data-stage="{html.escape(p)}" '
            f'data-stage-label="{html.escape(label, quote=True)}" '
            f'data-title="{html.escape(s["title"], quote=True)}"'
        )
        kicker = ""
        stage_mark = ""
        if kind == "step":
            kicker = (
                '<div class="kicker">'
                f'<span class="chapter">{label}</span>'
                f'<span class="stepno">Step {idx + 1} of {total_steps}</span>'
                "</div>"
            )
        elif kind == "section":
            kicker = f'<div class="kicker"><span class="chapter">{label}</span></div>'
            if p in STAGE_NO:
                stage_mark = f'<div class="stage-no" aria-hidden="true">{STAGE_NO[p]:02d}</div>'
            elif p == "setup":
                stage_mark = '<div class="stage-no" aria-hidden="true">00</div>'
        elif kind == "cover":
            kicker = '<div class="kicker"><span class="chapter">A build log</span></div>'
        parts.append(
            f'<section class="{cls}" {attrs}>\n{stage_mark}\n{kicker}\n<h2>{s["title"]}</h2>\n{s["body"]}\n</section>'
        )

    template = (ROOT / "_steps_template.html").read_text(encoding="utf-8")
    assert "<!-- SLIDES -->" in template
    page = template.replace("<!-- SLIDES -->", "\n".join(parts))
    out_path = ROOT / "student-step-by-step.html"
    out_path.write_text(page, encoding="utf-8")
    print(f"built {out_path.name:28} {out_path.stat().st_size / 1024:7.1f} KB  ({len(SLIDES)} slides)")


if __name__ == "__main__":
    main()
