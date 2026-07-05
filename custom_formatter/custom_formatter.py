import logging
from logging import StreamHandler

class MyFormatter(logging.Formatter):
    def format(self, record):
        return "Custom Formatter effect " + super().format(record)

def test():
    logger = logging.getLogger("main")
    logger.setLevel(logging.DEBUG)

    formatter = MyFormatter("%(levelname)s %(asctime)s %(message)s")
    handler = StreamHandler()
    handler.setFormatter(formatter)

    logger.addHandler(handler)

    logger.debug("12315")