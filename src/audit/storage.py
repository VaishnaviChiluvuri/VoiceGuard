import sqlite3
import json
from pathlib import Path
from datetime import datetime, timezone

# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Database location
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DB_PATH = DATA_DIR / "voiceguard.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS audit_reports (
                call_id TEXT PRIMARY KEY,
                agent_id TEXT NOT NULL,
                status TEXT NOT NULL,
                risk_score INTEGER NOT NULL,
                risk_level TEXT NOT NULL,
                total_violations INTEGER NOT NULL,
                report_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)


def save_audit_report(report):
    initialize_database()

    created_at = datetime.now(timezone.utc).isoformat()

    with get_connection() as connection:
        connection.execute("""
            INSERT INTO audit_reports (
                call_id,
                agent_id,
                status,
                risk_score,
                risk_level,
                total_violations,
                report_json,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(call_id) DO UPDATE SET
                agent_id = excluded.agent_id,
                status = excluded.status,
                risk_score = excluded.risk_score,
                risk_level = excluded.risk_level,
                total_violations = excluded.total_violations,
                report_json = excluded.report_json,
                created_at = excluded.created_at
        """, (
            report["call_id"],
            report["agent_id"],
            report["status"],
            report["risk_score"],
            report["risk_level"],
            report["total_violations"],
            json.dumps(report),
            created_at
        ))


def get_audit_report(call_id):
    initialize_database()

    with get_connection() as connection:
        row = connection.execute(
            "SELECT * FROM audit_reports WHERE call_id = ?",
            (call_id,)
        ).fetchone()

    if row is None:
        return None

    result = dict(row)
    result["report"] = json.loads(result.pop("report_json"))

    return result


def get_all_audits(limit=100):
    initialize_database()

    with get_connection() as connection:
        rows = connection.execute("""
            SELECT call_id, agent_id, status, risk_score,
                   risk_level, total_violations, created_at
            FROM audit_reports
            ORDER BY created_at DESC
            LIMIT ?
        """, (limit,)).fetchall()

    return [dict(row) for row in rows]