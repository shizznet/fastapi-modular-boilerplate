import sys

from loguru import logger

from core.config import settings


def setup_logging():
    """Configure Loguru handlers and formatting."""
    logger.remove()
    logger.add(
        sys.stdout,
        level=settings.LOG_LEVEL,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
        "<level>{level:<8}</level> | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
        "<level>{message}</level>",
        colorize=True,
    )
    if settings.LOG_TO_FILE:
        logger.add(
            settings.LOG_FILE_PATH,
            rotation=settings.LOG_ROTATION,
            retention=settings.LOG_RETENTION,
            enqueue=True,
            level=settings.LOG_LEVEL,
        )
    logger.info(f"[Logger] Initialized at level {settings.LOG_LEVEL}")
    return logger


def get_logger(name=None):
    """Optionally returns a contextualized logger for a module."""
    if name:
        return logger.bind(module=name)
    return logger
