import logging
from logging import StreamHandler


class MyFilter(logging.Filter):
    def filter(self, record):
        return "hello" in record.getMessage().lower()

def test():
    logger = logging.getLogger("main")
    logger.setLevel(logging.DEBUG)

    my_filter = MyFilter()
    formatter = logging.Formatter("%(levelname)s %(asctime)s %(message)s")

    handler = StreamHandler()
    handler.addFilter(my_filter)
    handler.setFormatter(formatter)

    logger.addHandler(handler)

    logger.debug("1234")
    logger.debug("hello 1234")
