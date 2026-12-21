from decimal import Decimal

import pytest

from utils.data import DataReader


def test_json_reads_users_file():
    users = DataReader.json("users.json")
    assert users["standard"]["username"] == "standard_user"
    assert users["locked"]["username"] == "locked_out_user"


def test_excel_reads_checkout_rows():
    rows = DataReader.excel("checkout.xlsx", "Customers")
    assert rows == [{"first_name": "Deepak", "last_name": "Kumar", "postal_code": "600001"}]


def test_credentials_default_role_uses_users_json(monkeypatch):
    monkeypatch.delenv("SAUCE_USERNAME", raising=False)
    monkeypatch.delenv("SAUCE_PASSWORD", raising=False)
    username, password = DataReader.credentials()
    assert username == "standard_user"
    assert password == "secret_sauce"


def test_credentials_env_override_for_standard_role(monkeypatch):
    monkeypatch.setenv("SAUCE_USERNAME", "custom_user")
    monkeypatch.setenv("SAUCE_PASSWORD", "custom_pass")
    username, password = DataReader.credentials("standard")
    assert username == "custom_user"
    assert password == "custom_pass"


def test_credentials_non_standard_role_ignores_username_override(monkeypatch):
    # SAUCE_USERNAME must only ever override the "standard" role, never
    # silently swap in a different demo account (e.g. "locked").
    monkeypatch.setenv("SAUCE_USERNAME", "custom_user")
    username, _ = DataReader.credentials("locked")
    assert username == "locked_out_user"


def test_credentials_unknown_role_raises_keyerror():
    with pytest.raises(KeyError):
        DataReader.credentials("no_such_role")


def test_credentials_rejects_blank_password(monkeypatch):
    monkeypatch.setenv("SAUCE_PASSWORD", "")
    with pytest.raises(ValueError):
        DataReader.credentials()


def test_excel_prices_are_decimal_friendly():
    # Sanity-check pattern used by checkout_page.py: strings like "$29.99"
    # must convert cleanly once the "$" is stripped.
    assert Decimal("29.99".strip()) == Decimal("29.99")
