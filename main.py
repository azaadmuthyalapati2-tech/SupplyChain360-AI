
from src.core.logger import AppLogger

logger = AppLogger.setup_logger()


def main():

    logger.debug("Debugging application")

    logger.info("SupplyChain360-AI application started")

    logger.info("Initializing inventory module")

    logger.warning("Sample warning: Low inventory detected")

    logger.error("Sample error: Database connection failed")

    logger.critical("Sample critical: System failure detected")

    logger.info("Logging module testing completed")


if __name__ == "__main__":
    main()
