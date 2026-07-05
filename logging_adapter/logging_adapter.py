import logging

class ContextAdapter(logging.LoggerAdapter):
    def process(self, msg, kwargs):
        return msg + ' ' + self.extra.get('some_context', 'UNKNOWN CONTEXT'), kwargs

def test():
    logger = logging.getLogger("main")
    logger.setLevel(logging.DEBUG)

    handler = logging.StreamHandler()

    logger.addHandler(handler)

    context_data = {
        'some_context': 'some context data'
    }
    context_logger = ContextAdapter(logger, context_data)

    context_logger.debug("1234")