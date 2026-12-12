#!/usr/bin/env bash
# Practical 21: deploy a TaskFlow container to an EC2 instance by hand.
#
# Usage:
#   ./scripts/deploy-to-ec2.sh <public-ip> <path-to-key.pem> [image]
#
# Example:
#   ./scripts/deploy-to-ec2.sh 54.12.34.56 ~/.ssh/taskflow.pem yourname/taskflow:1.0.0
set -euo pipefail

HOST="${1:?Usage: $0 <public-ip> <key.pem> [image]}"
KEY="${2:?Usage: $0 <public-ip> <key.pem> [image]}"
IMAGE="${3:-YOUR_DOCKERHUB_USER/taskflow:1.0.0}"
SSH_USER="${SSH_USER:-ubuntu}"

SSH=(ssh -i "$KEY" -o StrictHostKeyChecking=accept-new -o ConnectTimeout=10 "$SSH_USER@$HOST")

echo "==> Checking SSH access to $SSH_USER@$HOST"
"${SSH[@]}" 'echo connected as $(whoami) on $(hostname)'

echo "==> Installing Docker if needed"
"${SSH[@]}" 'command -v docker >/dev/null 2>&1 || (sudo apt-get update -y && sudo apt-get install -y docker.io)'

echo "==> Pulling $IMAGE"
"${SSH[@]}" "sudo docker pull '$IMAGE'"

echo "==> Replacing the taskflow container"
"${SSH[@]}" "sudo docker rm -f taskflow >/dev/null 2>&1 || true"
"${SSH[@]}" "sudo docker run -d --name taskflow --restart unless-stopped -p 80:8000 \
  -e APP_VERSION=1.0.0 \
  -e DATABASE_URL=sqlite:////data/taskflow.db \
  -v taskflow-data:/data \
  '$IMAGE'"

echo "==> Waiting for the app to become healthy"
for attempt in $(seq 1 30); do
  if curl -fsS "http://$HOST/health" >/dev/null 2>&1; then
    echo "PASS: http://$HOST/ is live (attempt $attempt)"
    curl -fsS "http://$HOST/health"
    echo
    exit 0
  fi
  sleep 2
done

echo "FAIL: app did not answer on http://$HOST/health" >&2
"${SSH[@]}" 'sudo docker logs --tail 50 taskflow' >&2 || true
exit 1
