#!/usr/bin/env bash
# Wait for the TaskFlow container on EC2 to answer /health.
#
# cloud-init needs 2-4 minutes on a fresh instance: apt update, Docker install,
# image pull, container start. terraform apply returns before that finishes,
# so poll the URL instead of refreshing the browser.
#
# Usage:
#   ./scripts/wait-for-app.sh "$(terraform output -raw app_url)"
#   ./scripts/wait-for-app.sh http://54.12.34.56 600   # custom timeout
set -euo pipefail

URL="${1:?Usage: $0 <app-url> [timeout-seconds]}"
TIMEOUT="${2:-300}"
HEALTH="${URL%/}/health"

echo "Waiting up to ${TIMEOUT}s for $HEALTH"
deadline=$((SECONDS + TIMEOUT))

while [ "$SECONDS" -lt "$deadline" ]; do
  if curl -fsS --max-time 5 "$HEALTH" >/dev/null 2>&1; then
    echo
    echo "PASS: $URL is live"
    curl -fsS "$HEALTH"
    echo
    exit 0
  fi
  printf '.'
  sleep 5
done

echo
echo "FAIL: no response from $HEALTH after ${TIMEOUT}s" >&2
echo "Next steps:" >&2
echo "  1. EC2 console -> instance -> Actions -> Monitor and troubleshoot -> Get system log" >&2
echo "  2. Or SSH in: sudo tail -50 /var/log/cloud-init-output.log; sudo docker ps -a; sudo docker logs taskflow" >&2
echo "  3. Check the security group allows port 80 from 0.0.0.0/0" >&2
exit 1
