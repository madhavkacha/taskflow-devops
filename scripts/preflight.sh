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
  local name="$1" cmd="$2" hint="$3" version=""
  if command -v "$cmd" >/dev/null 2>&1; then
    version="$("$cmd" --version 2>/dev/null | head -n 1 | cut -c1-60)"
    ok "$name" "$version"
  else
    bad "$name" "$hint"
  fi
}

echo "TaskFlow pre-flight"
echo "-------------------"
check "git"        git        "sudo apt install -y git"
check "python3"    python3    "sudo apt install -y python3 python3-venv python3-pip"
check "docker"     docker     "Install Docker Desktop and enable WSL integration"
check "terraform"  terraform  "See the setup section of the lab manual"
check "aws"        aws        "Install AWS CLI v2"
check "ansible"    ansible-playbook "sudo apt install -y ansible"
check "kubectl"    kubectl    "Install kubectl"
check "minikube"   minikube   "Install minikube"
check "trivy"      trivy      "Install Trivy (or use the Docker image)"
check "gitleaks"   gitleaks   "Install Gitleaks (or use the Docker image)"
check "curl"       curl       "sudo apt install -y curl"

echo
if command -v docker >/dev/null 2>&1; then
  if docker info >/dev/null 2>&1; then
    ok "docker daemon" "running"
    if docker compose version >/dev/null 2>&1; then
      ok "docker compose" "$(docker compose version --short 2>/dev/null)"
    else
      bad "docker compose" "Install the Compose plugin (bundled with Docker Desktop)"
    fi
  else
    bad "docker daemon" "Start Docker Desktop and enable WSL integration"
  fi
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
