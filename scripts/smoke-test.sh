#!/usr/bin/env bash
# End-to-end smoke test for a running TaskFlow instance.
#
# Usage:
#   ./scripts/smoke-test.sh http://localhost:8000
set -euo pipefail

BASE="${1:-http://localhost:8000}"

pass() { printf 'PASS  %s\n' "$1"; }
fail() { printf 'FAIL  %s\n' "$1" >&2; exit 1; }

echo "Smoke testing $BASE"

health="$(curl -fsS "$BASE/health")" || fail "GET /health"
echo "$health" | grep -q '"status": *"ok"' || fail "GET /health payload: $health"
pass "GET /health -> $health"

ready="$(curl -fsS "$BASE/ready")" || fail "GET /ready"
echo "$ready" | grep -q '"status": *"ready"' || fail "GET /ready payload: $ready"
pass "GET /ready -> $ready"

created="$(curl -fsS -X POST "$BASE/api/tasks" \
  -H 'Content-Type: application/json' \
  -d '{"title":"smoke test task"}')" || fail "POST /api/tasks"
echo "$created" | grep -q 'smoke test task' || fail "POST /api/tasks payload: $created"
pass "POST /api/tasks -> $created"

tasks="$(curl -fsS "$BASE/api/tasks")" || fail "GET /api/tasks"
echo "$tasks" | grep -q 'smoke test task' || fail "created task missing from list"
pass "GET /api/tasks contains the new task"

metrics="$(curl -fsS "$BASE/metrics")" || fail "GET /metrics"
echo "$metrics" | grep -q 'taskflow_tasks_created_total' || fail "metrics missing counters"
pass "GET /metrics exposes counters"

echo "All checks passed for $BASE"
