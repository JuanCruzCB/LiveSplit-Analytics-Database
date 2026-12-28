import sys

from loguru import logger

from config.paths import OUTPUT_DIR


def setup_logging() -> None:
    """
    Sets up logging configuration for the application.
    """
    log_format = "[{time:YYYY-MM-DD HH:mm:ss.SSS}] [{level}] [{name}:{line}] {message}"

    logger.remove()

    _ = logger.add(
        OUTPUT_DIR / "history.log",
        level="INFO",
        format=log_format,
        encoding="UTF-8",
    )

    _ = logger.add(
        sys.stdout,
        level="INFO",
        format=log_format,
    )
