# syntax=docker/dockerfile:1

# ---------- Stage 1: build wheels (keeps compilers out of the final image) ----------
FROM python:3.12-slim AS builder

WORKDIR /build
COPY app/requirements.txt .
# Slow lab and campus networks reset PyPI connections; pip gives up after 15 s
# by default, which fails the whole build. Retry instead.
ENV PIP_DEFAULT_TIMEOUT=60 \
    PIP_RETRIES=10
RUN pip wheel --no-cache-dir --wheel-dir /wheels -r requirements.txt

# ---------- Stage 2: runtime image ----------
FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    APP_VERSION=1.0.0

# Apply Debian security updates that are newer than the base image layer.
# This is what removes the HIGH CVEs Trivy reports in Practical 19.
RUN apt-get update \
 && apt-get upgrade -y \
 && rm -rf /var/lib/apt/lists/*

# Create an unprivileged user; never run application code as root.
# The IDs are fixed numbers, not auto-assigned ones: Kubernetes refuses to start
# a container with `runAsNonRoot: true` when the image user is a *name*, because
# it cannot prove a name is not UID 0. A numeric UID removes the guessing.
RUN groupadd --gid 10001 taskflow \
 && useradd --uid 10001 --gid 10001 --create-home --shell /usr/sbin/nologin taskflow

WORKDIR /app

COPY --from=builder /wheels /wheels
RUN pip install --no-index --find-links=/wheels /wheels/*.whl && rm -rf /wheels

COPY app/ .

# SQLite fallback needs a writable place; Postgres deployments ignore it.
RUN mkdir -p /app/instance /data && chown -R taskflow:taskflow /app/instance /data

USER taskflow
EXPOSE 8000

# Docker itself can now tell whether the container is healthy.
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 \
  CMD python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=2).status == 200 else 1)"

# create_app() is a factory, so gunicorn creates one app per worker.
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "--access-logfile", "-", "app:create_app()"]
