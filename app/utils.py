from aiogram import Bot
import aiogram.exceptions

import dateparser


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
        yield ' '.join(split_text_list[i:])


def extract_date(txt: str):
    settings = {'PREFER_DATES_FROM': 'future'}
    for msg in string_spliter_gen(txt):
        dt = dateparser.parse(msg, languages=['ru', 'en'], settings=settings)
        if dt:
            return dt
    return None
