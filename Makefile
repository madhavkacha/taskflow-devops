# Convenience targets for WSL/Linux/macOS. Windows users can run the raw commands.
.PHONY: help setup test lint build run up down logs smoke validate plan scan docs

help:
	@echo "make setup     - install every tool the lab needs, in one go"
	@echo "make test      - run pytest + ruff"
	@echo "make build     - build the Docker image"
	@echo "make run       - run the container on :8000 (SQLite)"
	@echo "make up        - docker compose up (app + Postgres)"
	@echo "make down      - stop compose and remove volumes"
	@echo "make smoke     - smoke test http://localhost:8000"
	@echo "make validate  - terraform fmt/validate + kubectl dry-run"
	@echo "make plan      - terraform init + plan"
	@echo "make scan      - trivy + gitleaks"
	@echo "make docs      - rebuild the HTML guides"

setup:
	./scripts/setup.sh

test:
	cd app && pytest -q && ruff check .

lint:
	cd app && ruff check .

build:
	docker build -f app/Dockerfile -t taskflow:1.0.0 .

run:
	docker run --rm -p 8000:8000 --name taskflow taskflow:1.0.0

up:
	docker compose up -d --build

down:
	docker compose down -v

logs:
	docker compose logs -f web

smoke:
	./scripts/smoke-test.sh http://localhost:8000

validate:
	cd terraform && terraform fmt -check -recursive && terraform init -backend=false && terraform validate

plan:
	cd terraform && terraform init && terraform plan

scan:
	trivy image --severity HIGH,CRITICAL taskflow:1.0.0
	gitleaks detect --no-banner --redact

docs:
	python docs/build_docs.py
	python docs/build_steps.py
