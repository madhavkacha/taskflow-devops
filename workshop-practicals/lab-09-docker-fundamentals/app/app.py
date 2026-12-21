#!/usr/bin/env python3
"""TaskFlow demo web application used in Docker Practical 09."""

import html
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

APP_ENV = os.environ.get("APP_ENV", "lab")
APP_VERSION = os.environ.get("APP_VERSION", "1.0")
PORT = int(os.environ.get("PORT", "8000"))


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, content_type, body):
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/healthz":
            self._send(
                200,
                "application/json",
                json.dumps({"status": "ok", "version": APP_VERSION}),
            )
            return
        if self.path == "/":
            self._send(
                200,
                "text/html; charset=utf-8",
                "<!doctype html>\n"
                '<html lang="en">\n'
                "<head>\n"
                '  <meta charset="utf-8">\n'
                '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
                "  <title>TaskFlow container</title>\n"
                "</head>\n"
                "<body>\n"
                "  <h1>TaskFlow app running in Docker</h1>\n"
                f"  <p>Environment: {html.escape(APP_ENV)}</p>\n"
                f"  <p>Version: {html.escape(APP_VERSION)}</p>\n"
                "</body>\n"
                "</html>\n",
            )
            return
        self._send(
            404,
            "application/json",
            json.dumps({"error": "not found", "path": self.path}),
        )

    def log_message(self, fmt, *args):
        print(f"{self.client_address[0]} - {fmt % args}", flush=True)


if __name__ == "__main__":
    print(f"TaskFlow app {APP_VERSION} listening on 0.0.0.0:{PORT}", flush=True)
    HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
