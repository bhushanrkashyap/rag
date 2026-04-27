import logging
import sys
from src.config.settings import settings


def setup_logging(name: str, log_level: str = None) -> logging.Logger:
    if log_level is None:
        log_level = settings.LOG_LEVEL
    logger = logging.getLogger(name)
    logger.setLevel(log_level)
    if logger.handlers:
        return logger
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(log_level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    return logger


logger = setup_logging(__name__)
