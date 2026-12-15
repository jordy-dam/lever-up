"""Lever-up sync-server voor de Pi.

Bewaart elke stand van de app als nieuwe rij in SQLite, zodat niets verloren gaat
door overschrijven en een AI (MCP) later de hele geschiedenis kan lezen.
Alleen standaardbibliotheek. Bereikbaar via `tailscale serve`, alleen binnen de tailnet.

  GET  /api/health  -> {"ok": true, "updatedAt": <laatste stand of 0>}
  GET  /api/state   -> laatste stand (JSON van de app) of 204 als er nog niets is
  PUT  /api/state   -> nieuwe stand; 409 met de huidige stand als die nieuwer is

Schrijven vraagt de header X-Lever-Up en een toegestane Origin: een browser moet
dan eerst een CORS-preflight doen, dus andere sites kunnen niets wegschrijven.
"""
import json
import os
import sqlite3
import threading
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

DB_PATH = os.environ.get("DB_PATH", "/data/lever-up.db")
PORT = int(os.environ.get("PORT", "8787"))
ORIGINS = set(
    o.strip()
    for o in os.environ.get(
        "ALLOW_ORIGINS",
        "https://jordy-dam.github.io,http://localhost:5183,http://127.0.0.1:5183",
    ).split(",")
    if o.strip()
)
APP_URL = os.environ.get("APP_URL", "https://jordy-dam.github.io/lever-up/lever-up.html")
MAX_BODY = 2 * 1024 * 1024
HEADER = "X-Lever-Up"

_lock = threading.Lock()


def connect(path):
    db = sqlite3.connect(path, check_same_thread=False)
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("PRAGMA synchronous=FULL")
    db.execute(
        "CREATE TABLE IF NOT EXISTS states ("
        " id INTEGER PRIMARY KEY AUTOINCREMENT,"
        " updated_at INTEGER NOT NULL,"
        " received_at TEXT NOT NULL,"
        " json TEXT NOT NULL)"
    )
    db.execute("CREATE INDEX IF NOT EXISTS states_updated ON states(updated_at)")
    db.commit()
    return db


def latest(db):
    row = db.execute(
        "SELECT updated_at, json FROM states ORDER BY updated_at DESC, id DESC LIMIT 1"
    ).fetchone()
    return (row[0], row[1]) if row else (0, None)


def make_handler(db):
    class Handler(BaseHTTPRequestHandler):
        server_version = "lever-up"

        def log_message(self, fmt, *args):  # korte log, geen inhoud
            print("%s %s" % (self.command, self.path), flush=True)

        def _cors(self):
            origin = self.headers.get("Origin")
            if origin in ORIGINS:
                self.send_header("Access-Control-Allow-Origin", origin)
                self.send_header("Vary", "Origin")
                self.send_header("Access-Control-Allow-Methods", "GET, PUT, OPTIONS")
                self.send_header("Access-Control-Allow-Headers", "Content-Type, " + HEADER)
                self.send_header("Access-Control-Max-Age", "600")
                # Chrome: een openbare site mag een privé-adres (tailnet) aanroepen
                self.send_header("Access-Control-Allow-Private-Network", "true")

        def _send(self, code, obj=None, raw=None):
            body = raw.encode() if raw is not None else (json.dumps(obj).encode() if obj is not None else b"")
            self.send_response(code)
            self._cors()
            self.send_header("Cache-Control", "no-store")
            if body:
                self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            if body:
                self.wfile.write(body)

        def _allowed(self):
            origin = self.headers.get("Origin")
            return self.headers.get(HEADER) == "1" and (origin is None or origin in ORIGINS)

        def do_OPTIONS(self):
            self._send(204 if self.headers.get("Origin") in ORIGINS else 403)

        def do_GET(self):
            if self.path == "/api/health":
                return self._send(200, {"ok": True, "updatedAt": latest(db)[0]})
            if self.path == "/api/state":
                if not self._allowed():
                    return self._send(403, {"error": "forbidden"})
                ts, js = latest(db)
                return self._send(200, raw=js) if js else self._send(204)
            if not self.path.startswith("/api/"):
                # wie het Pi-adres in de browser opent, wil de app: die staat op GitHub Pages
                self.send_response(302)
                self.send_header("Location", APP_URL)
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
            self._send(404, {"error": "not found"})

        def do_PUT(self):
            if self.path != "/api/state":
                return self._send(404, {"error": "not found"})
            if not self._allowed():
                return self._send(403, {"error": "forbidden"})
            n = int(self.headers.get("Content-Length") or 0)
            if n <= 0 or n > MAX_BODY:
                return self._send(413 if n > MAX_BODY else 400, {"error": "size"})
            try:
                state = json.loads(self.rfile.read(n))
                ts = int(state["updatedAt"])
                if not isinstance(state.get("plan"), dict):
                    raise ValueError("plan")
            except (ValueError, KeyError, TypeError):
                return self._send(400, {"error": "invalid state"})
            with _lock:
                cur_ts, cur_js = latest(db)
                if ts < cur_ts:
                    # oudere stand mag een nieuwere nooit vervangen
                    return self._send(409, raw=cur_js)
                if ts == cur_ts:
                    return self._send(200, {"ok": True, "updatedAt": ts, "stored": False})
                db.execute(
                    "INSERT INTO states(updated_at, received_at, json) VALUES (?,?,?)",
                    (ts, datetime.now(timezone.utc).isoformat(timespec="seconds"), json.dumps(state, separators=(",", ":"))),
                )
                db.commit()
            self._send(200, {"ok": True, "updatedAt": ts, "stored": True})

    return Handler


def serve(path=DB_PATH, port=PORT, host="127.0.0.1"):
    db = connect(path)
    httpd = ThreadingHTTPServer((host, port), make_handler(db))
    return httpd


if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    httpd = serve(host=host)
    print("lever-up sync op %s:%d, db %s" % (host, PORT, DB_PATH), flush=True)
    httpd.serve_forever()
