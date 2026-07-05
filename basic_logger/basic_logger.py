import logging

logger = logging.getLogger(".")
logging.basicConfig(
    format="%(levelname)s %(asctime)s %(message)s",
    level=logging.DEBUG
)

def test():
    logger.debug("basic logger: 1234")