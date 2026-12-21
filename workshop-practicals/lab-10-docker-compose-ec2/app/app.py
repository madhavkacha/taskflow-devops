#!/usr/bin/env python3
"""TaskFlow web application for the Docker Compose Practical 10."""

import html
import os
import time

import psycopg
from flask import Flask, jsonify

app = Flask(__name__)

DB_HOST = os.environ.get("DB_HOST", "db")
DB_PORT = int(os.environ.get("DB_PORT", "5432"))
DB_NAME = os.environ.get("DB_NAME", "taskflow")
DB_USER = os.environ.get("DB_USER", "taskflow")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "")
APP_ENV = os.environ.get("APP_ENV", "compose-lab")


def connect():
    return psycopg.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        connect_timeout=3,
    )


def init_db():
    last_error = None
    for _ in range(20):
        try:
            with connect() as conn:
                conn.execute(
                    "CREATE TABLE IF NOT EXISTS visits ("
                    "id SERIAL PRIMARY KEY, "
                    "visited_at TIMESTAMPTZ NOT NULL DEFAULT NOW())"
                )
            return
        except psycopg.OperationalError as exc:
            last_error = exc
            time.sleep(2)
    raise RuntimeError(f"database not reachable: {last_error}")


@app.get("/")
def index():
    with connect() as conn:
        conn.execute("INSERT INTO visits DEFAULT VALUES")
        count = conn.execute("SELECT COUNT(*) FROM visits").fetchone()[0]
    return (
        "<!doctype html>\n"
        '<html lang="en">\n'
        "<head>\n"
        '  <meta charset="utf-8">\n'
        '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
        "  <title>TaskFlow Compose stack</title>\n"
        "</head>\n"
        "<body>\n"
        "  <h1>TaskFlow web + PostgreSQL Compose stack</h1>\n"
        f"  <p>Environment: {html.escape(APP_ENV)}</p>\n"
        f"  <p>Visits recorded: {count}</p>\n"
        "</body>\n"
        "</html>\n"
    )


@app.get("/healthz")
def healthz():
    try:
        with connect() as conn:
            conn.execute("SELECT 1")
        return jsonify(status="ok", database="reachable"), 200
    except Exception as exc:  # pragma: no cover - failure path
        return jsonify(status="error", detail=str(exc)), 503


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8000)
