"""TaskFlow - a tiny 12-factor task manager.

The same application is used in Practicals 12-21:

  12-13  Terraform describes the AWS infrastructure
  14     Ansible configures a web server
  15-17  Docker and Docker Compose package and run it
  18-19  GitHub Actions builds, tests and scans it
  20     Kubernetes runs it on minikube
  21     Docker runs it on an EC2 instance

Configuration is read from environment variables only (12-Factor App, factor III).
"""

from __future__ import annotations

import os
import threading
import time
from datetime import datetime, timezone
from urllib.parse import quote_plus

from flask import Flask, jsonify, render_template, request, Response
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text

db = SQLAlchemy()


def _database_uri() -> str:
    """Build the database URL from environment variables.

    Priority:
      1. DATABASE_URL  (full URL, used by Compose and CI)
      2. DB_HOST/DB_USER/DB_PASSWORD/DB_NAME (used by Kubernetes)
      3. SQLite file   (local development fallback)
    """
    uri = os.getenv("DATABASE_URL", "").strip()
    if uri:
        # Accept Heroku/Render style URLs and point them at the psycopg driver.
        if uri.startswith("postgres://"):
            uri = uri.replace("postgres://", "postgresql+psycopg://", 1)
        elif uri.startswith("postgresql://"):
            uri = uri.replace("postgresql://", "postgresql+psycopg://", 1)
        return uri

    host = os.getenv("DB_HOST", "").strip()
    if host:
        user = os.getenv("DB_USER", "taskflow")
        password = quote_plus(os.getenv("DB_PASSWORD", ""))
        port = os.getenv("DB_PORT", "5432")
        name = os.getenv("DB_NAME", "taskflow")
        return f"postgresql+psycopg://{user}:{password}@{host}:{port}/{name}"

    return "sqlite:///taskflow.db"


class Task(db.Model):
    __tablename__ = "tasks"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    done = db.Column(db.Boolean, nullable=False, default=False)
    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "done": self.done,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }


def create_app(test_config: dict | None = None) -> Flask:
    app = Flask(__name__)

    # Tiny per-process metrics (no extra dependency, good enough for a demo).
    started_at = time.time()
    metrics_lock = threading.Lock()
    counters = {"requests_total": 0, "tasks_created_total": 0}

    app.config.update(
        SQLALCHEMY_DATABASE_URI=_database_uri(),
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        SECRET_KEY=os.getenv("SECRET_KEY", "dev-only-change-me"),
        APP_VERSION=os.getenv("APP_VERSION", "1.0.0"),
    )
    if test_config:
        app.config.update(test_config)

    db.init_app(app)

    with app.app_context():
        # Small demo project: create tables on boot. Real projects use migrations.
        db.create_all()

    @app.before_request
    def _before() -> None:
        with metrics_lock:
            counters["requests_total"] += 1

    @app.get("/")
    def index() -> str:
        return render_template("index.html", version=app.config["APP_VERSION"])

    @app.get("/health")
    def health() -> Response:
        """Liveness: is the process alive? Used by Docker, Kubernetes and CI."""
        return jsonify(status="ok", version=app.config["APP_VERSION"])

    @app.get("/ready")
    def ready() -> Response:
        """Readiness: can we actually talk to the database?"""
        try:
            db.session.execute(text("SELECT 1"))
            return jsonify(status="ready", database="ok")
        except Exception as exc:  # noqa: BLE001 - demo project, report any DB error
            return jsonify(status="not-ready", database=str(exc)), 503

    @app.get("/api/tasks")
    def list_tasks() -> Response:
        tasks = Task.query.order_by(Task.id.desc()).all()
        return jsonify(tasks=[task.to_dict() for task in tasks])

    @app.post("/api/tasks")
    def create_task() -> Response:
        payload = request.get_json(silent=True) or {}
        title = payload.get("title")
        if not isinstance(title, str) or not title.strip():
            return jsonify(error="title is required"), 400
        title = title.strip()
        if len(title) > 200:
            return jsonify(error="title must be 200 characters or fewer"), 400

        task = Task(title=title)
        db.session.add(task)
        db.session.commit()

        with metrics_lock:
            counters["tasks_created_total"] += 1

        return jsonify(task.to_dict()), 201

    @app.patch("/api/tasks/<int:task_id>")
    def update_task(task_id: int) -> Response:
        task = db.session.get(Task, task_id)
        if task is None:
            return jsonify(error="task not found"), 404

        payload = request.get_json(silent=True) or {}
        if "done" not in payload or not isinstance(payload["done"], bool):
            return jsonify(error="done (boolean) is required"), 400

        task.done = payload["done"]
        db.session.commit()
        return jsonify(task.to_dict())

    @app.delete("/api/tasks/<int:task_id>")
    def delete_task(task_id: int) -> Response:
        task = db.session.get(Task, task_id)
        if task is None:
            return jsonify(error="task not found"), 404
        db.session.delete(task)
        db.session.commit()
        return Response(status=204)

    @app.get("/metrics")
    def metrics() -> Response:
        """Plain-text metrics that Prometheus can scrape (Practical 11 link)."""
        with metrics_lock:
            requests_total = counters["requests_total"]
            created_total = counters["tasks_created_total"]
        body = (
            "# HELP taskflow_requests_total Total HTTP requests handled.\n"
            "# TYPE taskflow_requests_total counter\n"
            f"taskflow_requests_total {requests_total}\n"
            "# HELP taskflow_tasks_created_total Tasks created since start.\n"
            "# TYPE taskflow_tasks_created_total counter\n"
            f"taskflow_tasks_created_total {created_total}\n"
            "# HELP taskflow_uptime_seconds Seconds since the process started.\n"
            "# TYPE taskflow_uptime_seconds gauge\n"
            f"taskflow_uptime_seconds {time.time() - started_at:.1f}\n"
            "# HELP taskflow_info Build information.\n"
            "# TYPE taskflow_info gauge\n"
            f'taskflow_info{{version="{app.config["APP_VERSION"]}"}} 1\n'
        )
        return Response(body, mimetype="text/plain; version=0.0.4")

    @app.errorhandler(404)
    def not_found(error):  # noqa: ANN001, ARG001
        if request.path.startswith("/api/"):
            return jsonify(error="not found"), 404
        return jsonify(error="not found", path=request.path), 404

    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=int(os.getenv("PORT", "8000")))
