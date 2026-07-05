import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

LOGS_DIRECTORY = "./rotating_file_logger/logs"
LOGS_FILENAME = "app.log"

MAX_LOG_SIZE = 100 # 100 bytes, only for test purposes
MAX_FILES_QUANTITY = 5

logs_path = Path(LOGS_DIRECTORY).absolute()
logs_path.mkdir(parents=True, exist_ok=True)

logs_fullpath = logs_path / LOGS_FILENAME

logger = logging.getLogger("main")
logger.setLevel(logging.DEBUG)

rotating_file_formatter = logging.Formatter("%(levelname)s %(asctime)s %(message)s")

rotating_file_handler = RotatingFileHandler(
    filename=logs_fullpath,
    maxBytes=MAX_LOG_SIZE,
    encoding="utf-8",
    backupCount=MAX_FILES_QUANTITY
)

logger.addHandler(rotating_file_handler)

def test():
    for i in range(1000):
        logger.debug(f"debug message {i}")