import logging
from functools import wraps


logger = logging.getLogger("DEBUGGER")


def debug(func):
    debug_mes = "name:   {}\nargs:   {}\nkwargs: {}\nreturn: {}"

    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        logger.debug(debug_mes.format(func.__name__, args, kwargs, result))
        return result

    return wrapper
