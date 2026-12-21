import logging
from utils.config import Settings

def setup_logging() -> logging.Logger:
    directory = Settings().path("logs")
    directory.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("enterprise_ui")
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
        for handler in (logging.FileHandler(directory / "execution.log", encoding="utf-8"), logging.StreamHandler()):
            handler.setFormatter(formatter)
            logger.addHandler(handler)
    return logger
