from aiogram import Bot
import aiogram.exceptions
import dateparser
from datetime import datetime
from zoneinfo import ZoneInfo

from app.tools import debug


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
        left_line = ' '.join(split_text_list[i:])
        if left_line:
            yield left_line
        right_line = ' '.join(split_text_list[:i])
        if right_line:
            yield right_line


def validate_date_line(text: str):
    # в строке только число
    if all(t.isdigit() for t in text.split()):
        return None
    # в строке только буквы
    if text.isalpha() and 'завтра' not in text:
        return None
    return text


@debug
def parse_user_datetime(txt: str, user_tz: str = "UTC"):
    if not user_tz:
        user_tz = "UTC"

    settings = {
        'TIMEZONE': user_tz,
        'RETURN_AS_TIMEZONE_AWARE': True,
        'TO_TIMEZONE': 'UTC',
        'PREFER_DATES_FROM': 'future',
    }
    for msg in string_spliter_gen(txt):
        msg = validate_date_line(msg)
        if not msg:
            continue
        dt_utc = dateparser.parse(msg, languages=['ru', 'en'], settings=settings)
        if dt_utc:
            return dt_utc
    return None


@debug
def convert_dt_to_tz(utc_dt: datetime, user_tz: str = "UTC") -> datetime:
    if not user_tz:
        user_tz = "UTC"

    user_tz = ZoneInfo(user_tz)
    local_tz = utc_dt.astimezone(user_tz)
    return local_tz


def format_date(date: datetime) -> str:
    return date.strftime("%d.%m.%y %H:%M")


class AnswerData:

    def __init__(self, message: str = None, sticker: str = None) -> None:
        self.message = message
        self.sticker = sticker

    def __repr__(self) -> str:
        return f"AnswerData(answer='{self.message}', sticker='{self.sticker}'"
