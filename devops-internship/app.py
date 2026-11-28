"""Tiny Flask app used across all four DevOps internship weeks.

Endpoints
  GET /          -> basic info
  GET /health    -> liveness check (used in Docker + CI tests)
  GET /visits    -> visit counter
                    - stored in Postgres when DATABASE_URL is set (Week 4)
                    - kept in memory otherwise (Weeks 1-3)
"""
import os

from flask import Flask, jsonify

app = Flask(__name__)

DATABASE_URL = os.environ.get("DATABASE_URL")
_memory_counter = 0


def _get_conn():
    # Imported lazily so the app and tests work without Postgres/psycopg2.
    import psycopg2

    return psycopg2.connect(DATABASE_URL)


def _db_increment():
    conn = _get_conn()
    try:
        with conn, conn.cursor() as cur:
            cur.execute(
                "CREATE TABLE IF NOT EXISTS visits (id INT PRIMARY KEY, count INT NOT NULL)"
            )
            cur.execute(
                "INSERT INTO visits (id, count) VALUES (1, 1) "
                "ON CONFLICT (id) DO UPDATE SET count = visits.count + 1 "
                "RETURNING count"
            )
            return cur.fetchone()[0]
    finally:
        conn.close()


def increment_visits():
    """Return (count, backend_name)."""
    global _memory_counter
    if DATABASE_URL:
        return _db_increment(), "postgres"
    _memory_counter += 1
    return _memory_counter, "memory"


@app.route("/")
def index():
    return jsonify(app="devops-internship", endpoints=["/health", "/visits"])


@app.route("/health")
def health():
    return jsonify(status="ok")


@app.route("/visits")
def visits():
    try:
        count, backend = increment_visits()
    except Exception as exc:  # DB down, bad credentials, etc.
        return jsonify(status="error", detail=str(exc)), 503
    return jsonify(visits=count, backend=backend)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
