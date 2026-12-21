import json
import os
from openpyxl import load_workbook
from utils.config import ROOT
class DataReader:
    @staticmethod
    def json(name: str) -> dict:
        with (ROOT / "test_data" / name).open(encoding="utf-8") as stream:
            return json.load(stream)
    @staticmethod
    def excel(name: str, sheet: str) -> list[dict]:
        workbook = load_workbook(ROOT / "test_data" / name, read_only=True, data_only=True)
        try:
            rows = workbook[sheet].values
            headers = next(rows)
            return [dict(zip(headers, row)) for row in rows]
        finally:
            workbook.close()
    @staticmethod
    def credentials(role: str = "standard") -> tuple[str, str]:
        users = DataReader.json("users.json")
        username = os.getenv("SAUCE_USERNAME", users[role]["username"]) if role == "standard" else users[role]["username"]
        password = os.getenv("SAUCE_PASSWORD", "secret_sauce")
        if not username or not password:
            raise ValueError("Demo credentials not configured")
        return username, password
