import os
import platform
import sqlite3

import pytest

from utils.history import HistoryRepository


def _isolated_repository(tmp_path, monkeypatch):
    db_path = tmp_path / "artifacts" / "history.sqlite3"

    def fake_path(self, key):  # noqa: ANN001 - matches Settings.path signature
        assert key == "database"
        return db_path

    monkeypatch.setattr("utils.history.Settings.path", fake_path)
    return HistoryRepository(), db_path


def test_init_creates_database_file_and_table(tmp_path, monkeypatch):
    _repo, db_path = _isolated_repository(tmp_path, monkeypatch)
    assert db_path.exists()
    with sqlite3.connect(db_path) as connection:
        tables = connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='executions'"
        ).fetchall()
    assert tables == [("executions",)]


def test_record_persists_a_row(tmp_path, monkeypatch):
    repo, db_path = _isolated_repository(tmp_path, monkeypatch)
    repo.record("Valid login", "PASSED", 1.234, "")
    with sqlite3.connect(db_path) as connection:
        rows = connection.execute(
            "SELECT test_case, status, duration_seconds, error_message FROM executions"
        ).fetchall()
    assert rows == [("Valid login", "PASSED", 1.234, "")]


def test_record_multiple_rows_accumulate(tmp_path, monkeypatch):
    repo, db_path = _isolated_repository(tmp_path, monkeypatch)
    repo.record("Scenario A", "PASSED", 0.5, "")
    repo.record("Scenario B", "FAILED", 2.1, "AssertionError: boom")
    with sqlite3.connect(db_path) as connection:
        count = connection.execute("SELECT COUNT(*) FROM executions").fetchone()[0]
    assert count == 2


def test_record_does_not_leak_file_descriptors(tmp_path, monkeypatch):
    # Regression test for the original bug: "with sqlite3.connect(...) as c"
    # commits/rolls back the transaction on exit but never calls c.close(),
    # so every record() call leaked one open file descriptor. Against the
    # old code this test fails (fd count grows by roughly one per call);
    # against the fixed code (contextlib.closing) it stays flat.
    if platform.system() != "Linux":
        pytest.skip("/proc/self/fd introspection is Linux-only")
    repo, _ = _isolated_repository(tmp_path, monkeypatch)

    def open_fd_count():
        return len(os.listdir("/proc/self/fd"))

    before = open_fd_count()
    for i in range(50):
        repo.record(f"Scenario {i}", "PASSED", 0.01, "")
    after = open_fd_count()
    assert after - before <= 2
