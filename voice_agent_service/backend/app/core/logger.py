from pathlib import Path
import sys

from loguru import logger

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

logger.remove()

logger.add(
    sys.stdout,
    level="INFO",
    enqueue=True,
    backtrace=True,
    diagnose=True,
)

logger.add(
    LOG_DIR / "server.log",
    rotation="10 MB",
    retention="7 days",
    compression="zip",
    level="DEBUG",
)

app_logger = logger
