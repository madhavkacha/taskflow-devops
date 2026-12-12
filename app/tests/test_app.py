"""API tests for TaskFlow.

Run from the app/ directory:

    pytest -q
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import create_app, db  # noqa: E402


@pytest.fixture()
def app(tmp_path):
    application = create_app(
        {
            "TESTING": True,
            "SQLALCHEMY_DATABASE_URI": f"sqlite:///{tmp_path / 'test.db'}",
            "APP_VERSION": "test",
        }
    )
    yield application
    with application.app_context():
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok", "version": "test"}


def test_ready(client):
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ready"


def test_create_and_list_tasks(client):
    created = client.post("/api/tasks", json={"title": "Learn Terraform"})
    assert created.status_code == 201
    body = created.get_json()
    assert body["title"] == "Learn Terraform"
    assert body["done"] is False

    listed = client.get("/api/tasks")
    assert listed.status_code == 200
    assert [task["title"] for task in listed.get_json()["tasks"]] == ["Learn Terraform"]


def test_create_task_validation(client):
    assert client.post("/api/tasks", json={}).status_code == 400
    assert client.post("/api/tasks", json={"title": "   "}).status_code == 400
    assert client.post("/api/tasks", json={"title": "x" * 201}).status_code == 400


def test_toggle_and_delete_task(client):
    task_id = client.post("/api/tasks", json={"title": "Ship it"}).get_json()["id"]

    updated = client.patch(f"/api/tasks/{task_id}", json={"done": True})
    assert updated.status_code == 200
    assert updated.get_json()["done"] is True

    assert client.patch(f"/api/tasks/{task_id}", json={}).status_code == 400
    assert client.patch("/api/tasks/9999", json={"done": True}).status_code == 404
    assert client.delete(f"/api/tasks/{task_id}").status_code == 204
    assert client.get("/api/tasks").get_json()["tasks"] == []


def test_unknown_api_route_returns_json_404(client):
    response = client.get("/api/nope")
    assert response.status_code == 404
    assert response.get_json()["error"] == "not found"


def test_metrics_exposes_counters(client):
    client.get("/health")
    client.post("/api/tasks", json={"title": "Measure me"})
    body = client.get("/metrics").get_data(as_text=True)
    assert "taskflow_requests_total" in body
    assert "taskflow_tasks_created_total 1" in body
    assert 'taskflow_info{version="test"} 1' in body
