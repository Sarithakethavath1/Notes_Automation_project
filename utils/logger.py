import logging
import os


def setup_logger():

    if not os.path.exists("logs"):

        os.makedirs("logs")

    logger = logging.getLogger()

    logger.setLevel(logging.INFO)

    if logger.hasHandlers():

        logger.handlers.clear()

    file_handler = logging.FileHandler(
        "logs/test.log"
    )

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler.setFormatter(
        formatter
    )

    logger.addHandler(
        file_handler
    )

    return logger