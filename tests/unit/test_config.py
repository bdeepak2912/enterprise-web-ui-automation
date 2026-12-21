from pathlib import Path

import pytest

from utils.config import ROOT, Settings


def test_root_points_at_project_root():
    assert (ROOT / "config.ini").exists()
    assert (ROOT / "behave.ini").exists()


def test_get_reads_existing_values():
    settings = Settings()
    assert settings.get("application", "base_url") == "https://www.saucedemo.com/"
    assert settings.get("browser", "name") == "chromium"
    assert settings.get("browser", "headless") == "true"
    assert settings.get("browser", "timeout_ms") == "15000"


def test_get_missing_section_raises():
    settings = Settings()
    with pytest.raises(Exception):
        settings.get("does_not_exist", "nope")


def test_path_resolves_relative_to_project_root():
    settings = Settings()
    resolved = settings.path("screenshots")
    assert resolved == ROOT / "artifacts" / "screenshots"
    assert isinstance(resolved, Path)
    assert resolved.is_absolute()


def test_missing_config_file_raises(tmp_path, monkeypatch):
    # Settings reads ROOT / "config.ini"; point ROOT at an empty directory
    # to exercise the "config.ini missing" guard.
    monkeypatch.setattr("utils.config.ROOT", tmp_path)
    with pytest.raises(FileNotFoundError):
        Settings()
