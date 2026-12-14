#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# TaskFlow setup: install every tool the lab needs, in one go.
#
# Run it from the project root, inside Ubuntu, WSL2 or macOS:
#
#     ./scripts/setup.sh
#
# It is safe to run more than once. Anything already installed is skipped.
# On Ubuntu and WSL2 it installs Docker Engine itself and starts it. On macOS
# it uses Homebrew, and installs Colima when no Docker is running.
#
# Useful options:
#     ./scripts/setup.sh --check       report what is installed, change nothing
#     ./scripts/setup.sh --skip-k8s    don't install kubectl and minikube
#     ./scripts/setup.sh --skip-docker don't touch the Docker installation
#     ./scripts/setup.sh --no-preflight  skip the final pre-flight check
#
# Tested on Ubuntu 22.04/24.04, WSL2 and macOS 13+.
# ---------------------------------------------------------------------------
set -uo pipefail

# ---------- pretty output -------------------------------------------------
if [ -t 1 ]; then
  GREEN=$'\033[0;32m'; RED=$'\033[0;31m'; YELLOW=$'\033[1;33m'
  BLUE=$'\033[0;34m'; BOLD=$'\033[1m'; NC=$'\033[0m'
else
  GREEN=""; RED=""; YELLOW=""; BLUE=""; BOLD=""; NC=""
fi

say()  { printf '%s\n' "$*"; }
section() { printf '\n%s%s%s\n' "$BOLD" "$*" "$NC"; }
ok()   { printf '  %sok%s    %s\n' "$GREEN" "$NC" "$*"; }
skip() { printf '  %s--%s    %s\n' "$BLUE" "$NC" "$*"; }
warn() { printf '  %swarn%s  %s\n' "$YELLOW" "$NC" "$*"; }
bad()  { printf '  %smiss%s  %s\n' "$RED" "$NC" "$*"; FAILED=$((FAILED + 1)); }

have() { command -v "$1" >/dev/null 2>&1; }
version_of() { "$@" 2>/dev/null | head -n 1 | cut -c1-70; }

# ---------- options -------------------------------------------------------
CHECK_ONLY=0
SKIP_K8S=0
SKIP_DOCKER=0
RUN_PREFLIGHT=1
for arg in "$@"; do
  case "$arg" in
    --check|--dry-run) CHECK_ONLY=1 ;;
    --skip-k8s)        SKIP_K8S=1 ;;
    --skip-docker)     SKIP_DOCKER=1 ;;
    --no-preflight)    RUN_PREFLIGHT=0 ;;
    -h|--help)
      sed -n '3,20p' "$0" | sed 's/^# \{0,1\}//'
      exit 0 ;;
    *) say "Unknown option: $arg (try --help)"; exit 2 ;;
  esac
done

FAILED=0
STARTED_AT=$(date +%s)

# ---------- environment ---------------------------------------------------
if [ ! -f "compose.yaml" ] || [ ! -d "app" ]; then
  say "${RED}Run this from the project root:${NC} cd ~/taskflow-devops && ./scripts/setup.sh"
  exit 2
fi

OS_NAME="$(uname -s)"
IS_MAC=0
IS_WSL=0
case "$OS_NAME" in
  Darwin)
    IS_MAC=1
    DISTRO="macOS $(sw_vers -productVersion 2>/dev/null || echo '')"
    ;;
  Linux)
    DISTRO="$(. /etc/os-release 2>/dev/null && echo "${PRETTY_NAME:-Linux}")"
    grep -qi microsoft /proc/version 2>/dev/null && IS_WSL=1
    ;;
  *)
    say "${RED}Unsupported system: $OS_NAME${NC}"
    say "This script runs on Ubuntu, WSL2 and macOS. On Windows, install WSL2 first:"
    say "    wsl --install -d Ubuntu-22.04"
    exit 2
    ;;
esac
# Docker Desktop on the Windows side. When it is installed, the right fix for a
# missing docker command inside WSL is to switch on integration, not to install
# a second engine inside the distro.
DESKTOP_EXE="/mnt/c/Program Files/Docker/Docker/Docker Desktop.exe"
HAS_DOCKER_DESKTOP=0
[ "$IS_WSL" = 1 ] && [ -f "$DESKTOP_EXE" ] && HAS_DOCKER_DESKTOP=1

ARCH_RAW="$(uname -m)"
case "$ARCH_RAW" in
  x86_64)          ARCH_AMD64="amd64"; ARCH_X64="x64";  ARCH_GO="amd64" ;;
  aarch64|arm64)   ARCH_AMD64="arm64"; ARCH_X64="arm64"; ARCH_GO="arm64" ;;
  *) say "${RED}Unsupported CPU architecture: $ARCH_RAW${NC}"; exit 2 ;;
esac

say ""
say "${BOLD}TaskFlow setup${NC}"
say "=============="
say "System : $DISTRO ($ARCH_RAW)$( [ "$IS_WSL" = 1 ] && echo ' - WSL2')"
say "Folder : $(pwd)"
[ "$CHECK_ONLY" = 1 ] && say "Mode   : check only - nothing will be installed"

# Ansible refuses to run without a UTF-8 locale. A bare SSH session, and a
# plain LANG=en_IN desktop, both count as ISO-8859-1 even though the charset
# lookup says otherwise, so inspect the locale names themselves.
if ! locale 2>/dev/null | grep -qi 'utf-\?8'; then
  if [ "$(uname -s)" = "Darwin" ]; then
    export LANG=en_US.UTF-8
  else
    export LANG=C.UTF-8
  fi
  export LC_ALL="$LANG"
fi

SUDO=""
NEED_RELOGIN=0
if [ "$CHECK_ONLY" = 0 ] && [ "$IS_MAC" = 0 ]; then
  if [ "$(id -u)" -ne 0 ]; then
    if ! have sudo; then
      say "${RED}sudo is required to install packages.${NC}"
      exit 2
    fi
    say ""
    say "The script needs sudo for the package installs. You will be asked once."
    sudo -v || { say "${RED}sudo was refused.${NC}"; exit 2; }
    SUDO="sudo"
  else
    SUDO=""
  fi
fi

DEBIAN_FRONTEND=noninteractive
export DEBIAN_FRONTEND

# ---------- helpers -------------------------------------------------------
apt_update() {
  [ "$APT_UPDATED" = 1 ] && return 0
  $SUDO apt-get update -qq || warn "apt-get update had errors; carrying on"
  APT_UPDATED=1
}
APT_UPDATED=0

apt_install() {
  apt_update
  $SUDO apt-get install -y -qq "$@" >/dev/null || {
    warn "Could not install: $*"
    return 1
  }
}

# Every download retries: lab Wi-Fi drops connections, and a half-downloaded
# kubectl is worse than a slow one. --speed-limit aborts a stalled transfer.
CURL="curl -fsSL --retry 5 --retry-delay 2 --retry-all-errors --connect-timeout 20 --speed-limit 1024 --speed-time 90"

# Download a binary (or an archive) into /usr/local/bin.
install_from_url() {
  local url="$1" dest="$2" tmp
  tmp="$(mktemp)"
  if ! $CURL "$url" -o "$tmp"; then
    rm -f "$tmp"
    return 1
  fi
  chmod +x "$tmp"
  $SUDO install -m 0755 "$tmp" "$dest" || { rm -f "$tmp"; return 1; }
  rm -f "$tmp"
}

install_from_tar() {
  local url="$1" member="$2" tmpdir archive
  tmpdir="$(mktemp -d)"
  archive="$(mktemp)"
  if ! $CURL "$url" -o "$archive"; then
    rm -rf "$tmpdir" "$archive"
    return 1
  fi
  if ! tar -xzf "$archive" -C "$tmpdir" "$member"; then
    rm -rf "$tmpdir" "$archive"
    return 1
  fi
  rm -f "$archive"
  $SUDO install -m 0755 "$tmpdir/$member" "/usr/local/bin/$member" || {
    rm -rf "$tmpdir"
    return 1
  }
  rm -rf "$tmpdir"
}

# Start Docker Engine on Linux and WSL2. Works with systemd, with the init
# script shipped by the distro package, and (last resort) with dockerd.
start_docker_daemon() {
  if have systemctl && systemctl is-system-running >/dev/null 2>&1; then
    $SUDO systemctl enable --now docker >/dev/null 2>&1 && return 0
  fi
  if have service; then
    $SUDO service docker start >/dev/null 2>&1 && return 0
  fi
  if have dockerd; then
    $SUDO sh -c 'nohup dockerd > /var/log/dockerd.log 2>&1 &' >/dev/null 2>&1
    sleep 3
    return 0
  fi
  return 1
}

# Install one Homebrew formula only when its command is missing.
brew_ensure() {
  local cmd="$1" pkg="$2" label="$3"
  if have "$cmd"; then
    skip "$label already installed"
    return 0
  fi
  if [ "$CHECK_ONLY" = 1 ]; then
    bad "$label is not installed"
    return 1
  fi
  if brew install "$pkg" >/dev/null 2>&1; then
    ok "$label installed with Homebrew"
  else
    bad "$label could not be installed with Homebrew"
    return 1
  fi
}

# macOS path. Homebrew replaces the apt sections; Docker comes from Docker
# Desktop if it is already there, otherwise from Colima.
macos_setup() {
  if ! have brew; then
    bad "Homebrew is not installed"
    say ""
    say "Install it once, then run this script again:"
    say '  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"'
    return 1
  fi

  section "[1/8] Base packages"
  brew_ensure git git "git"
  brew_ensure curl curl "curl"
  brew_ensure jq jq "jq"
  brew_ensure python3 python "python3"

  section "[2/8] Ansible"
  brew_ensure ansible-playbook ansible "ansible"

  section "[3/8] Terraform"
  brew_ensure terraform terraform "terraform"

  section "[4/8] AWS CLI v2"
  brew_ensure aws awscli "AWS CLI v2"

  section "[5/8] kubectl and minikube"
  if [ "$SKIP_K8S" = 1 ]; then
    skip "skipped with --skip-k8s"
  else
    brew_ensure kubectl kubectl "kubectl"
    brew_ensure minikube minikube "minikube"
  fi

  section "[6/8] Trivy and Gitleaks"
  brew_ensure trivy trivy "trivy"
  brew_ensure gitleaks gitleaks "gitleaks"

  section "[7/8] Docker"
  if [ "$SKIP_DOCKER" = 1 ]; then
    skip "skipped with --skip-docker"
  elif have docker && docker info >/dev/null 2>&1; then
    skip "Docker is installed and the daemon is running"
    if docker compose version >/dev/null 2>&1; then
      skip "docker compose $(docker compose version --short 2>/dev/null)"
    else
      bad "the Docker Compose plugin is missing"
    fi
  elif [ "$CHECK_ONLY" = 1 ]; then
    if have docker; then
      bad "Docker is installed but the daemon is not running (start Docker Desktop or Colima)"
    else
      bad "Docker is not installed"
    fi
  elif have docker; then
    warn "Docker is installed but the daemon is not running."
    warn "Open Docker Desktop, or run:  colima start"
  elif [ -d "/Applications/Docker.app" ]; then
    warn "Docker Desktop is installed but not on PATH yet. Open it once, then run this script again."
  else
    if brew install colima docker docker-compose docker-buildx >/dev/null 2>&1; then
      ok "colima, docker, docker-compose and docker-buildx installed"
      mkdir -p "$HOME/.docker/cli-plugins"
      ln -sfn "$(brew --prefix)/opt/docker-compose/bin/docker-compose" \
        "$HOME/.docker/cli-plugins/docker-compose" 2>/dev/null || true
      ln -sfn "$(brew --prefix)/opt/docker-buildx/bin/docker-buildx" \
        "$HOME/.docker/cli-plugins/docker-buildx" 2>/dev/null || true
      if colima status >/dev/null 2>&1; then
        skip "colima is already running"
      else
        warn "Starting colima (the first run downloads a small VM, give it a minute)"
        if colima start --cpu 2 --memory 4 >/dev/null 2>&1; then
          ok "colima started"
        else
          bad "colima could not start; run 'colima start' by hand and try again"
        fi
      fi
      docker info >/dev/null 2>&1 && ok "Docker daemon is running" \
        || warn "Docker is not ready yet; run ./scripts/preflight.sh in a minute"
    else
      bad "Docker could not be installed with Homebrew"
    fi
  fi
}

# Summary, shared by the Linux and macOS paths.
finish() {
  local elapsed
  elapsed=$(( $(date +%s) - STARTED_AT ))
  say ""
  say "------------------------------------------------------------------"
  if [ "$FAILED" -eq 0 ]; then
    say "${GREEN}${BOLD}Setup finished.${NC} Everything needed is in place. ($(printf '%02d:%02d' $((elapsed / 60)) $((elapsed % 60))))"
  else
    say "${YELLOW}${BOLD}Setup finished with $FAILED item(s) to look at.${NC}"
    say "Fix the lines marked 'miss' above, then run this script again."
  fi
  if [ "$NEED_RELOGIN" = 1 ]; then
    say ""
    say "${YELLOW}One more thing:${NC} close this terminal and open a new one, so"
    say "'docker' works without sudo (the script added you to the docker group)."
  fi
  say ""
  say "Your public IP (needed for terraform.tfvars):"
  say "  ${BOLD}$(curl -fsS https://checkip.amazonaws.com 2>/dev/null || echo 'check your connection, then run: curl -s https://checkip.amazonaws.com')${NC}"
  say ""
  say "Next:"
  say "  1. ./scripts/preflight.sh        check everything in ten seconds"
  say "  2. aws configure                 paste your IAM user's access key"
  say "  3. aws sts get-caller-identity   make sure it is not root"
  say ""
  say "Then open docs/student-step-by-step.html and start the build."

  if [ "$RUN_PREFLIGHT" = 1 ] && [ "$CHECK_ONLY" = 0 ] && [ "$NEED_RELOGIN" = 0 ]; then
    if [ -x "scripts/preflight.sh" ]; then
      section "Pre-flight check"
      ./scripts/preflight.sh || true
    fi
  elif [ "$RUN_PREFLIGHT" = 1 ] && [ "$NEED_RELOGIN" = 1 ]; then
    say ""
    say "Open a new terminal, then run:  ./scripts/preflight.sh"
  fi
}

# ---------- start ---------------------------------------------------------
if [ "$IS_MAC" = 1 ]; then
  macos_setup
else

section "[1/8] Base packages"
BASE=(git curl wget unzip jq ca-certificates gnupg lsb-release apt-transport-https python3 python3-pip python3-venv)
if [ "$CHECK_ONLY" = 1 ]; then
  for tool in git curl unzip jq python3 pip3; do
    have "$tool" && ok "$tool" || bad "$tool is not installed"
  done
else
  apt_install "${BASE[@]}" && ok "git, curl, unzip, jq, python3 and friends"
fi

section "[2/8] Ansible"
if have ansible-playbook; then
  skip "ansible-playbook $(version_of ansible-playbook --version)"
elif [ "$CHECK_ONLY" = 1 ]; then
  bad "ansible-playbook is not installed"
else
  apt_install ansible && ok "$(version_of ansible-playbook --version)"
fi

section "[3/8] Terraform"
if have terraform; then
  skip "terraform $(version_of terraform version)"
elif [ "$CHECK_ONLY" = 1 ]; then
  bad "terraform is not installed"
else
  if ! apt_install gnupg software-properties-common; then
    bad "could not install the Terraform prerequisites"
  else
    $CURL https://apt.releases.hashicorp.com/gpg \
      | $SUDO gpg --dearmor --yes -o /usr/share/keyrings/hashicorp-archive-keyring.gpg 2>/dev/null
    echo "deb [signed-by=/usr/share/keyrings/hashicorp-archive-keyring.gpg] https://apt.releases.hashicorp.com $(lsb_release -cs) main" \
      | $SUDO tee /etc/apt/sources.list.d/hashicorp.list >/dev/null
    APT_UPDATED=0
    if apt_install terraform; then
      ok "terraform $(version_of terraform version)"
    else
      bad "terraform could not be installed from the HashiCorp repository"
    fi
  fi
fi

section "[4/8] AWS CLI v2"
if have aws; then
  skip "$(version_of aws --version)"
elif [ "$CHECK_ONLY" = 1 ]; then
  bad "aws is not installed"
else
  tmpdir="$(mktemp -d)"
  if $CURL "https://awscli.amazonaws.com/awscli-exe-linux-${ARCH_RAW}.zip" -o "$tmpdir/awscliv2.zip" \
     && unzip -q -o "$tmpdir/awscliv2.zip" -d "$tmpdir" \
     && $SUDO "$tmpdir/aws/install" --update >/dev/null; then
    ok "$(version_of aws --version)"
  else
    bad "AWS CLI v2 could not be installed"
  fi
  rm -rf "$tmpdir"
fi

section "[5/8] kubectl and minikube"
if [ "$SKIP_K8S" = 1 ]; then
  skip "skipped with --skip-k8s"
else
  if have kubectl; then
    skip "kubectl $(version_of kubectl version --client 2>/dev/null || echo installed)"
  elif [ "$CHECK_ONLY" = 1 ]; then
    bad "kubectl is not installed"
  else
    K8S_VERSION="$(curl -fsSL https://dl.k8s.io/release/stable.txt || true)"
    if [ -n "$K8S_VERSION" ] && install_from_url \
        "https://dl.k8s.io/release/${K8S_VERSION}/bin/linux/${ARCH_GO}/kubectl" /usr/local/bin/kubectl; then
      ok "kubectl $K8S_VERSION"
    else
      bad "kubectl could not be installed"
    fi
  fi

  if have minikube; then
    skip "minikube $(version_of minikube version | sed 's/^minikube version: //')"
  elif [ "$CHECK_ONLY" = 1 ]; then
    bad "minikube is not installed"
  else
    if install_from_url \
        "https://storage.googleapis.com/minikube/releases/latest/minikube-linux-${ARCH_AMD64}" \
        /usr/local/bin/minikube; then
      ok "minikube $(version_of minikube version | sed 's/^minikube version: //')"
    else
      bad "minikube could not be installed"
    fi
  fi
fi

section "[6/8] Trivy and Gitleaks"
if have trivy; then
  skip "trivy $(version_of trivy --version)"
elif [ "$CHECK_ONLY" = 1 ]; then
  bad "trivy is not installed"
else
  if apt_install wget apt-transport-https gnupg lsb-release; then
    $CURL https://aquasecurity.github.io/trivy-repo/deb/public.key \
      | $SUDO gpg --dearmor --yes -o /usr/share/keyrings/trivy.gpg 2>/dev/null
    echo "deb [signed-by=/usr/share/keyrings/trivy.gpg] https://aquasecurity.github.io/trivy-repo/deb $(lsb_release -sc) main" \
      | $SUDO tee /etc/apt/sources.list.d/trivy.list >/dev/null
    APT_UPDATED=0
    if apt_install trivy; then
      ok "trivy $(version_of trivy --version)"
    else
      # The apt repository does not carry every Ubuntu release. Fall back to
      # the release binary, which works the same way.
      TRIVY_VERSION="${TRIVY_VERSION:-0.66.0}"
      case "$ARCH_AMD64" in
        amd64) TRIVY_ARCH="64bit" ;;
        *)     TRIVY_ARCH="ARM64" ;;
      esac
      if install_from_tar \
          "https://github.com/aquasecurity/trivy/releases/download/v${TRIVY_VERSION}/trivy_${TRIVY_VERSION}_Linux-${TRIVY_ARCH}.tar.gz" \
          trivy; then
        ok "trivy $(version_of trivy --version)"
      else
        bad "trivy could not be installed (the Docker fallback still works)"
      fi
    fi
  fi
fi

GITLEAKS_VERSION="${GITLEAKS_VERSION:-8.30.1}"
if have gitleaks; then
  skip "gitleaks $(version_of gitleaks version)"
elif [ "$CHECK_ONLY" = 1 ]; then
  bad "gitleaks is not installed"
else
  if install_from_tar \
      "https://github.com/gitleaks/gitleaks/releases/download/v${GITLEAKS_VERSION}/gitleaks_${GITLEAKS_VERSION}_linux_${ARCH_X64}.tar.gz" \
      gitleaks; then
    ok "gitleaks $(version_of gitleaks version)"
  else
    bad "gitleaks ${GITLEAKS_VERSION} could not be downloaded (change GITLEAKS_VERSION?)"
  fi
fi

section "[7/8] Docker"
if [ "$SKIP_DOCKER" = 1 ]; then
  skip "skipped with --skip-docker"
elif have docker && docker info >/dev/null 2>&1; then
  skip "Docker is installed and the daemon is running"
  if docker compose version >/dev/null 2>&1; then
    skip "docker compose $(docker compose version --short 2>/dev/null)"
  else
    bad "the Docker Compose plugin is missing"
  fi
elif [ "$CHECK_ONLY" = 1 ]; then
  if have docker; then
    bad "Docker is installed but the daemon is not running (start Docker Desktop or 'sudo service docker start')"
  elif [ "$HAS_DOCKER_DESKTOP" = 1 ]; then
    bad "Docker Desktop is installed but WSL integration is off (Settings > Resources > WSL Integration)"
  else
    bad "Docker is not installed"
  fi
elif have docker; then
  # The CLI exists but the daemon is down. Either an engine install is
  # present and just stopped, or Docker Desktop has not been started.
  if command -v dockerd >/dev/null 2>&1 && start_docker_daemon; then
    ok "Docker daemon started"
  elif [ "$IS_WSL" = 1 ]; then
    warn "Docker CLI found, but the daemon is not running."
    warn "Docker Desktop: open it, then enable Settings > Resources > WSL Integration."
    warn "Docker Engine inside WSL:  sudo service docker start"
  else
    warn "Docker is installed but the daemon is not running."
    warn "Start it with:  sudo systemctl start docker   (or open Docker Desktop)"
  fi
elif [ "$HAS_DOCKER_DESKTOP" = 1 ]; then
  # Docker Desktop exists on Windows; the missing piece is the integration.
  warn "Docker Desktop is installed on Windows, but this WSL distro cannot see it."
  warn "Open Docker Desktop > Settings > Resources > WSL Integration, switch this"
  warn "distribution on, click Apply & restart, then run this script again."
  warn "Prefer no Docker Desktop?  sudo apt install -y docker.io && sudo service docker start"
elif apt_install docker.io; then
  ok "docker $(version_of docker --version)"
  apt_install docker-compose-v2 || apt_install docker-compose-plugin || \
    warn "Compose plugin missing; install docker-compose-plugin from Docker's repository"
  # Ubuntu's docker.io ships without the BuildKit plugin, so "docker build"
  # falls back to the deprecated legacy builder and prints different output.
  apt_install docker-buildx || warn "docker buildx missing; docker build will use the legacy builder"
  if [ "$(id -u)" -ne 0 ] && ! id -nG "$USER" 2>/dev/null | grep -qw docker; then
    $SUDO usermod -aG docker "$USER" && NEED_RELOGIN=1
  fi
  if start_docker_daemon; then
    ok "Docker daemon started"
  else
    warn "Docker Engine is installed but not started; run: sudo service docker start"
  fi
else
  bad "Docker could not be installed (run: sudo apt install -y docker.io)"
fi

fi

section "[8/8] Project environment"
if [ "$CHECK_ONLY" = 1 ]; then
  [ -x ".venv/bin/python" ] && ok "Python virtual environment (.venv)" \
    || bad "Python virtual environment (.venv) is missing"
else
  if [ ! -x ".venv/bin/python" ]; then
    python3 -m venv .venv && ok "created .venv" || bad "could not create .venv"
  else
    skip ".venv already exists"
  fi
  if [ -x ".venv/bin/pip" ]; then
    .venv/bin/pip install --quiet --upgrade pip >/dev/null 2>&1 || true
    if .venv/bin/pip install --quiet \
        -r app/requirements.txt -r app/requirements-dev.txt markdown >/dev/null 2>&1; then
      ok "Python packages for the app, tests and documentation"
    else
      warn "Some Python packages could not be installed (offline?). The lab can still run."
    fi
  fi
  if [ ! -f ".env" ] && [ -f ".env.example" ]; then
    cp .env.example .env && ok "created .env from .env.example (local values only)"
  fi
  chmod +x scripts/*.sh 2>/dev/null || true
fi

# ---------- summary -------------------------------------------------------
finish

exit 0
