"""SQLite storage for timestamped raw odds snapshots."""

from __future__ import annotations

import json
import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

DB_PATH = Path(os.getenv("NBA_ENGINE_DB", "data/nba_pricing.db"))


def connect(path: str | Path = DB_PATH) -> sqlite3.Connection:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(target)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS odds_snapshots (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            collected_at TEXT NOT NULL,
            payload_json TEXT NOT NULL,
            quota_json TEXT NOT NULL
        )
    """)
    connection.commit()
    return connection


def save_snapshot(payload: list[dict], quota: dict, path: str | Path = DB_PATH) -> int:
    collected_at = datetime.now(timezone.utc).isoformat()
    with connect(path) as connection:
        cursor = connection.execute(
            "INSERT INTO odds_snapshots (collected_at, payload_json, quota_json) VALUES (?, ?, ?)",
            (collected_at, json.dumps(payload), json.dumps(quota)),
        )
        return int(cursor.lastrowid)


def latest_snapshots(limit: int = 20, path: str | Path = DB_PATH) -> list[dict]:
    with connect(path) as connection:
        rows = connection.execute(
            "SELECT id, collected_at, payload_json, quota_json FROM odds_snapshots ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return [
        {"id": row[0], "collected_at": row[1],
         "payload": json.loads(row[2]), "quota": json.loads(row[3])}
        for row in rows
    ]
