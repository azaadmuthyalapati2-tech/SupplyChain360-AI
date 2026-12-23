
import logging
from pathlib import Path
from logging.handlers import RotatingFileHandler

from src.core.settings import get_settings


class AppLogger:

    @staticmethod
    def setup_logger(name="SupplyChain360"):

        settings = get_settings()

        logger = logging.getLogger(name)
        logger.setLevel(settings.log_level)

        if logger.handlers:
            return logger

        log_dir = Path(__file__).resolve().parents[2] / "logs"
        log_dir.mkdir(parents=True, exist_ok=True)

        log_file = log_dir / "app.log"

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        file_handler = RotatingFileHandler(
            log_file,
            maxBytes=5 * 1024 * 1024,
            backupCount=3,
            encoding="utf-8"
        )

        file_handler.setFormatter(formatter)

        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

        logger.propagate = False

        return logger
