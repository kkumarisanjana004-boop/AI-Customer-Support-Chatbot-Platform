"""SQLite-backed ticket store for escalated conversations."""
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Tuple


class TicketStore:
    def __init__(self, db_path: Path):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        with self._conn() as connection:
            connection.execute(
                """CREATE TABLE IF NOT EXISTS tickets (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    created_at TEXT NOT NULL,
                    message TEXT NOT NULL,
                    reason TEXT NOT NULL,
                    sentiment REAL,
                    status TEXT NOT NULL DEFAULT 'open'
                )"""
            )

    def _conn(self):
        return sqlite3.connect(self.db_path, timeout=10)

    def create(self, message: str, reason: str, sentiment: float) -> int:
        with self._conn() as connection:
            cursor = connection.execute(
                "INSERT INTO tickets (created_at, message, reason, sentiment) VALUES (?,?,?,?)",
                (datetime.now(timezone.utc).isoformat(timespec="seconds"), message, reason, sentiment),
            )
            return int(cursor.lastrowid)

    def list_open(self) -> List[Tuple]:
        with self._conn() as connection:
            return connection.execute(
                "SELECT id, created_at, reason, message, sentiment, status "
                "FROM tickets WHERE status='open' ORDER BY id DESC"
            ).fetchall()
