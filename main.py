
from pydantic import ValidationError

from src.core.logger import AppLogger
from src.core.settings import get_settings


def main():

    try:
        settings = get_settings()

    except ValidationError:
        print("Application configuration is invalid.")
        return 1

    logger = AppLogger.setup_logger()

    logger.info("Application name: %s", settings.app_name)
    logger.info("Application version: %s", settings.app_version)
    logger.info("Environment: %s", settings.app_env)
    logger.info("Debug mode: %s", settings.debug)
    logger.info("Logging level: %s", settings.log_level)

    logger.info("Chunk size: %s", settings.chunk_size)
    logger.info("Chunk overlap: %s", settings.chunk_overlap)
    logger.info("Top K: %s", settings.top_k)

    logger.debug("Debug logging is enabled")

    logger.info("Application configuration loaded successfully")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
