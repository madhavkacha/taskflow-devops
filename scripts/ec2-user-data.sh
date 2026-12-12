#!/bin/bash
# Cloud-init user-data for the optional EC2 instance (Practical 21 / stretch goal).
# Terraform replaces __IMAGE__ with var.app_image before passing this to EC2.
set -euxo pipefail

export DEBIAN_FRONTEND=noninteractive

apt-get update -y
apt-get install -y docker.io curl
systemctl enable --now docker

# Let the default Ubuntu user run docker without sudo.
usermod -aG docker ubuntu || true

docker pull "__IMAGE__"

docker run -d \
  --name taskflow \
  --restart unless-stopped \
  -p 80:8000 \
  -e APP_VERSION=1.0.0 \
  -e DATABASE_URL=sqlite:////data/taskflow.db \
  -v taskflow-data:/data \
  "__IMAGE__"

# Wait until the app answers, then record the result in the cloud-init log.
for attempt in $(seq 1 30); do
  if curl -fsS http://127.0.0.1/health; then
    echo "TaskFlow is healthy after $attempt attempt(s)"
    exit 0
  fi
  sleep 2
done

echo "TaskFlow did not become healthy in time" >&2
docker logs taskflow >&2 || true
exit 1
