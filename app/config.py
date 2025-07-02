import os
import logging
from datetime import datetime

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

    # debugger
    logger_debug = logging.getLogger("DEBUGGER")
    logger_debug.setLevel(logging.DEBUG)
    debug_handler = logging.StreamHandler()
    debug_formatter = logging.Formatter(f"{'*' * 20}[%(name)s]{'*' * 20}\n\n%(message)s\n\n{'*' * 50}")
    debug_handler.setFormatter(debug_formatter)
    logger_debug.addHandler(debug_handler)

    # mute
    logging.getLogger("apscheduler.executors.default").disabled = True


def format_date(date: datetime) -> str:
    return date.strftime("%d.%m.%y %H:%M")


class BotAnswers(str):
    START = """
Привет! Я — твой помощник для управления заметками и задачами.

Отправляй сообщения в таком формате:

Для задач: <название> <время> (время указывай в любом удобном формате)

Для заметок: <название> (без времени)

Описание всегда пишется на следующей строке.

Если в сообщении есть время — это задача, без времени — заметка. Формат важен для правильной работы бота. Начнём?

/help - для дополнительной информации и примеров сообщений
    """
    HELP = """
Команды бота:

/timezone — для смены часового пояса
/examples — больше примеров корректных сообщений

Примеры сообщений:

Задачи:

Встреча 15:00
Обсудить проект с командой

Отправить отчет завтра в 10:00
Подготовить и отправить финансовый отчет

Заметки:

Идея для статьи
Написать про новые технологии в IT

Покупки
Купить кофе и молоко

Формат важен для корректной работы бота: если есть время — это задача, если нет — заметка. Описание всегда на следующей строке.
    """
    EXAMPLES = """
Примеры сообщений:
    """
