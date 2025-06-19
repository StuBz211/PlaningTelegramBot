from aiogram import Bot
import aiogram.exceptions
import logging
import dateparser
from functools import wraps
from datetime import datetime, timedelta

debug_logger = logging.getLogger("DEBUGGER")


def debug(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        debug_logger.info(f"{'*' * 50}"
                          f"{'\n' * 3}"
                          f"{func.__name__}\n"
                          f"{func.__dict__}args:\n"
                          f"{args}kwargs:\n"
                          f"{kwargs}return:\n"
                          f"{result}"
                          f"{'\n' * 3}"
                          f"{'*' * 67}")

    return wrapper


async def message_cleaner(bot: Bot, chat_id: int, message_id: int, count=100, hard=False) -> None:
    for i in range(count):
        try:
            await Bot.delete_message(bot, chat_id, message_id - (i + 1))
        except aiogram.exceptions.TelegramBadRequest as ex:
            print(ex)
            if not hard:
                break


def string_spliter_gen(txt: str):
    split_text_list = txt.split()
    count = len(split_text_list)
    for i in range(count):
        yield ' '.join(split_text_list[i:])  # FIXME: При записи "12:15 Задача" парсинг времени не происходит


def extract_date(txt: str):
    for msg in string_spliter_gen(txt):
        dt = dateparser.parse(msg, languages=['ru', 'en'])
        if dt:
            return dt
    return None


@debug
def parse_user_datetime(txt: str, user_tz: str):
    if user_tz is None:
        user_tz = "UTC"
    settings = {
        'TIMEZONE': user_tz,
        'RETURN_AS_TIMEZONE_AWARE': True,
        'TO_TIMEZONE': 'UTC',
        'PREFER_DATES_FROM': 'future',
    }
    for msg in string_spliter_gen(txt):
        dt_utc = dateparser.parse(msg, languages=['ru', 'en'], settings=settings)
        if dt_utc:
            return dt_utc
    return None


def utc_to_local_tz(utc_dt: datetime, user_tz: str) -> datetime:
    if user_tz is None:
        offset = 0
    else:
        offset = int(user_tz.split("+")[1])
    local_tz = utc_dt + timedelta(hours=offset)
    return local_tz
