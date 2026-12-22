
from src.core.logger import AppLogger
from src.core.exceptions import DataValidationError

logger = AppLogger.setup_logger()


class InventoryValidator:

    @staticmethod
    def validate_stock(quantity):

        if quantity < 0:
            raise DataValidationError(
                "Inventory quantity cannot be negative"
            )

        logger.info("Inventory quantity validated: %s", quantity)

        return quantity


def main():

    logger.info("SupplyChain360-AI application started")

    try:
        InventoryValidator.validate_stock(100)
        InventoryValidator.validate_stock(-50)

    except DataValidationError as e:
        logger.error("Validation failed: %s", e)

    finally:
        logger.info("Inventory validation process completed")


if __name__ == "__main__":
    main()
