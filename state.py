"""Remembers every proposal and decision in state.db, so re-runs are safe."""
import json
import os
import sqlite3
from datetime import datetime, timezone

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "state.db")


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def connect(path=PATH):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute("""CREATE TABLE IF NOT EXISTS proposals (
        key TEXT PRIMARY KEY, status TEXT NOT NULL, data TEXT NOT NULL,
        created_at TEXT NOT NULL, decided_at TEXT, reason TEXT,
        new_id TEXT, result TEXT, attempted_at TEXT)""")
    db.execute("""CREATE TABLE IF NOT EXISTS writes (
        id INTEGER PRIMARY KEY, at TEXT NOT NULL, key TEXT NOT NULL, action TEXT NOT NULL,
        account_id TEXT, before TEXT, after TEXT NOT NULL, result TEXT NOT NULL)""")
    return db


def load(db):
    """Every current proposal, with its saved status merged in."""
    rows = db.execute("SELECT * FROM proposals WHERE status != 'outdated'").fetchall()
    return [{**json.loads(row["data"]), **{k: row[k] for k in row.keys() if k != "data"}} for row in rows]


def decide(db, key, status, reason=""):
    """pending -> approved or rejected, and back to pending (undo) until something is written."""
    before = ("approved", "rejected") if status == "pending" else ("pending",)
    with db:
        return db.execute(f"""UPDATE proposals SET status = ?, reason = ?, decided_at = ?, result = NULL
            WHERE key = ? AND new_id IS NULL AND status IN ({",".join("?" * len(before))})""",
            (status, reason or None, None if status == "pending" else now(), key, *before)).rowcount == 1


def save(db, proposals):
    """Add new proposals. Decided ones are never touched.

    A pending proposal the latest run no longer supports becomes 'outdated',
    and returns to 'pending' if a later run supports it again.
    """
    counts = {"new": 0, "still pending": 0, "already decided": 0, "outdated": 0}
    with db:
        for p in proposals:
            row = db.execute("SELECT status FROM proposals WHERE key = ?", (p["key"],)).fetchone()
            if row is None:
                db.execute("INSERT INTO proposals (key, status, data, created_at) VALUES (?, 'pending', ?, ?)",
                           (p["key"], json.dumps(p), now()))
                counts["new"] += 1
            elif row["status"] in ("pending", "outdated"):
                db.execute("UPDATE proposals SET status = 'pending', data = ? WHERE key = ?", (json.dumps(p), p["key"]))
                counts["still pending"] += 1
            else:
                counts["already decided"] += 1
        current = {p["key"] for p in proposals}
        for row in db.execute("SELECT key FROM proposals WHERE status = 'pending'").fetchall():
            if row["key"] not in current:
                db.execute("UPDATE proposals SET status = 'outdated' WHERE key = ?", (row["key"],))
                counts["outdated"] += 1
    return counts
