import configparser
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
class Settings:
    def __init__(self):
        self._config = configparser.ConfigParser()
        if not self._config.read(ROOT / "config.ini"):
            raise FileNotFoundError("config.ini missing")
    def get(self, section: str, key: str) -> str:
        return self._config.get(section, key)
    def path(self, key: str) -> Path:
        return ROOT / self.get("paths", key)
