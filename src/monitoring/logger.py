import logging

from logging.handlers import RotatingFileHandler
from pathlib import Path


# Project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Create logs directory
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "application.log"


def get_logger(name="automation"):

    logger = logging.getLogger(name)

    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers
    if not logger.handlers:

        # File logging with rotation
        file_handler = RotatingFileHandler(
            LOG_FILE,
            maxBytes=1024 * 1024,
            backupCount=3
        )

        # Console logging
        console_handler = logging.StreamHandler()

        # Log format
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )

        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    logger.propagate = False

    return logger


def main():

    logger = get_logger()

    logger.info("Application started")

    logger.warning("This is a warning message")

    logger.error("This is an error message")

    logger.info("Application completed")


if __name__ == "__main__":

    main()