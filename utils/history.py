import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from utils.config import Settings
class HistoryRepository:
    def __init__(self):
        self.path = Settings().path("database")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(self.path)) as connection:
            with connection:
                connection.execute("""CREATE TABLE IF NOT EXISTS executions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    test_case TEXT NOT NULL,
                    executed_at TEXT NOT NULL,
                    status TEXT NOT NULL,
                    duration_seconds REAL NOT NULL,
                    error_message TEXT)""")
    def record(self, name: str, status: str, duration: float, error: str):
        with closing(sqlite3.connect(self.path)) as connection:
            with connection:
                connection.execute("INSERT INTO executions (test_case, executed_at, status, duration_seconds, error_message) VALUES (?, ?, ?, ?, ?)",
                    (name, datetime.now(timezone.utc).isoformat(), status, duration, error))
