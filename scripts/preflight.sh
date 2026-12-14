#!/usr/bin/env bash
# Pre-flight check for the TaskFlow DevOps lab.
# Run from the project root:  ./scripts/preflight.sh
set -u

GREEN='\033[0;32m'; RED='\033[0;31m'; YELLOW='\033[1;33m'; NC='\033[0m'
missing=0

ok()   { printf "${GREEN}[ OK ]${NC}  %-18s %s\n" "$1" "$2"; }
bad()  { printf "${RED}[MISS]${NC}  %-18s %s\n" "$1" "$2"; missing=$((missing+1)); }
warn() { printf "${YELLOW}[WARN]${NC}  %-18s %s\n" "$1" "$2"; }

check() {
  local name="$1" cmd="$2" hint="$3" vercmd="${4:-$2 --version}" version=""
  if command -v "$cmd" >/dev/null 2>&1; then
    version="$(eval "$vercmd" 2>/dev/null | head -n 1 | cut -c1-60)"
    ok "$name" "$version"
  else
    bad "$name" "$hint"
  fi
}

# Docker is installed differently on each system, so the hints change too.
case "$(uname -s)" in
  Darwin)
    DOCKER_HINT="Install Docker Desktop, or: brew install colima docker && colima start"
    DAEMON_HINT="Open Docker Desktop, or run: colima start"
    COMPOSE_HINT="brew install docker-compose (then link it into ~/.docker/cli-plugins)"
    ;;
  *)
    DOCKER_HINT="Run ./scripts/setup.sh, which installs Docker Engine"
    DAEMON_HINT="Start it: sudo service docker start (or open Docker Desktop)"
    COMPOSE_HINT="Install the Compose plugin (setup.sh can add it)"
    ;;
esac

echo "TaskFlow pre-flight"
echo "-------------------"

# Ansible needs a UTF-8 locale; en_IN and bare SSH sessions are ISO-8859-1.
if ! locale 2>/dev/null | grep -qi 'utf-\?8'; then
  warn "locale" "not UTF-8; Ansible needs it. Run: export LANG=C.UTF-8 LC_ALL=C.UTF-8"
fi

check "git"        git        "Install git (sudo apt install -y git, or brew install git)"
check "python3"    python3    "Install Python 3.10+ (apt or brew)"
check "docker"     docker     "$DOCKER_HINT"
check "terraform"  terraform  "See the setup section of the lab manual"
check "aws"        aws        "Install AWS CLI v2"
check "ansible"    ansible-playbook "Run ./scripts/setup.sh (installs Ansible)"
check "kubectl"    kubectl    "Run ./scripts/setup.sh (installs kubectl)" "kubectl version --client"
check "minikube"   minikube   "Run ./scripts/setup.sh (installs minikube)" "minikube version"
check "trivy"      trivy      "Run ./scripts/setup.sh (installs Trivy)"
check "gitleaks"   gitleaks   "Run ./scripts/setup.sh (installs Gitleaks)"
check "curl"       curl       "Install curl (apt or brew)"

echo
if command -v docker >/dev/null 2>&1; then
  if docker info >/dev/null 2>&1; then
    ok "docker daemon" "running"
    if docker compose version >/dev/null 2>&1; then
      ok "docker compose" "$(docker compose version --short 2>/dev/null)"
    else
      bad "docker compose" "$COMPOSE_HINT"
    fi
  else
    bad "docker daemon" "$DAEMON_HINT"
  fi
fi

# Practical 14 installs nginx on port 80. A college image often runs apache2
# there already, and the playbook fails at the "service" task with a bind error.
port80=0
if command -v ss >/dev/null 2>&1; then
  ss -ltn 2>/dev/null | awk '$4 ~ /:80$/ {found=1} END {exit !found}' && port80=1
elif command -v lsof >/dev/null 2>&1; then
  lsof -nP -iTCP:80 -sTCP:LISTEN >/dev/null 2>&1 && port80=1
fi
if [ "$port80" = 1 ]; then
  warn "port 80" "in use; Practical 14 needs it for nginx (usually apache2: sudo systemctl disable --now apache2)"
fi

if command -v python3 >/dev/null 2>&1; then
  python_major_minor="$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')"
  case "$python_major_minor" in
    3.1[0-9]) ok "python version" "$python_major_minor" ;;
    *) warn "python version" "$python_major_minor (3.10+ recommended)" ;;
  esac
fi

echo
if [ "$missing" -eq 0 ]; then
  printf "${GREEN}All required tools are installed. You are ready.${NC}\n"
  exit 0
else
  printf "${RED}%s tool(s) missing. Fix the [MISS] lines above, then run this script again.${NC}\n" "$missing"
  exit 1
fi
