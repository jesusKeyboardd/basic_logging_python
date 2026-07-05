import logging


def __init_main_logger():
    logger = logging.getLogger("main")
    logger.setLevel(logging.WARNING)

    console_formatter = logging.Formatter("%(asctime)s main log: %(levelname)s %(message)s")

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(console_formatter)

    logger.addHandler(console_handler)

    return logger

def __init_child_logger():
    logger = logging.getLogger("main.child")
    logger.setLevel(logging.DEBUG)

    if logger.hasHandlers():
        logger.handlers = []

    console_formatter = logging.Formatter("%(asctime)s child log: %(levelname)s %(message)s")

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(console_formatter)

    logger.addHandler(console_handler)

    logger.propagate = False

    return logger

main_logger = __init_main_logger()
child_logger = __init_child_logger()

def test():
    main_logger.debug("debug message")
    main_logger.warning("warning message")

    child_logger.debug("debug message")
    child_logger.warning("warning message")