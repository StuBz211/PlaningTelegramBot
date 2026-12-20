import os
import logging

TOKEN = os.environ.get('TOKEN')
DB_URL = os.environ.get('DB_URL')

REMINDER_INTERVAL = int(os.environ.get('REMINDER_INTERVAL', default=5))


def setup_logging():
    common_handler = logging.StreamHandler()
    common_formatter = logging.Formatter("%(levelname)s | %(name)s: %(message)s")
    common_handler.setFormatter(common_formatter)

    # aiogram
    logger_aiogram = logging.getLogger("aiogram")
    logger_aiogram.setLevel(logging.INFO)
    logger_aiogram.addHandler(common_handler)
    # logger_aiogram.propagate = False

    # apscheduler
    logger_apscheduler = logging.getLogger("apscheduler")
    logger_apscheduler.setLevel(logging.INFO)
    logger_apscheduler.addHandler(common_handler)
    # logger_apscheduler.propagate = False

    logging.getLogger("apscheduler.executors.default").disabled = True
