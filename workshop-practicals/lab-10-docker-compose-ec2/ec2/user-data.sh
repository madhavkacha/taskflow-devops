#!/bin/bash
# Practical 10 - Docker Compose web + PostgreSQL stack and container deployment on EC2 (starter)
#
# Every <CHANGES NEEDED> value is yours to supply; the rest is the tested structure.
# Instructions: docs/workshop-student-guide.html#lab-10-tasks
# Starter folder: workshop-practicals/lab-10-docker-compose-ec2/

set -euxo pipefail
export DEBIAN_FRONTEND=noninteractive

apt-get update -y
apt-get install -y "<CHANGES NEEDED>"        # T6: the Docker package
systemctl enable --now "<CHANGES NEEDED>"    # T6: enable and start the Docker service

docker run -d \
  --name taskflow-ec2-web \
  --restart unless-stopped \
  -p "<CHANGES NEEDED>" \
  "<CHANGES NEEDED>"                          # T6: host:container port and image

cat > /tmp/index.html <<'HTML'
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>TaskFlow on EC2</title>
</head>
<body>
  <h1>TaskFlow container running on EC2</h1>
  <p>Served by a web container running inside Docker on an EC2 instance.</p>
</body>
</html>
HTML

docker cp /tmp/index.html taskflow-ec2-web:"<CHANGES NEEDED>"   # T6: the nginx web root
