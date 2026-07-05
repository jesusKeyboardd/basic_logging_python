import logging
from pathlib import Path

LOGS_DIRECTORY = "./pathlib_file_logger/logs/"
LOGS_FILENAME = "main.log"

logs_path = Path(LOGS_DIRECTORY).absolute()
logs_path.mkdir(parents=True, exist_ok=True)

logs_fullpath = logs_path / LOGS_FILENAME

logger = logging.getLogger('main')
logger.setLevel(logging.DEBUG)

file_formatter = logging.Formatter("%(levelname)s %(asctime)s %(message)s")

file_handler = logging.FileHandler(filename=logs_fullpath, mode="w", encoding="utf-8")
file_handler.setFormatter(file_formatter)

logger.addHandler(file_handler)

def test():
    logger.debug("debug message")